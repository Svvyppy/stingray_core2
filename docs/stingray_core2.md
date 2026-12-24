# Stingray Core 2 — архитектура и руководство разработчика

**ROS 2 Jazzy · C++20 · Проект архитектуры от 24.12.2026**

Цель первого этапа — запустить два разных описания АНПА с одним набором контроллеров на виртуальном оборудовании. Новый аппарат с поддерживаемой электроникой должен подключаться через конфигурацию без изменения C++.

[Границы Core](https://github.com/Svvyppy/stingray_core2/blob/develop/docs/architecture.md) определяют ответственность подсистем. Структура пакетов, параметры запуска и имена интерфейсов ниже предложены для реализации. Команды запуска описывают ожидаемое поведение после добавления соответствующих пакетов.

## 1. Как проходит команда

Stingray выбирает источник команд, планирует движение и выполняет миссии. Core отвечает за оценку состояния, стабилизацию, распределение тяги и обмен со STM32.

```mermaid
flowchart TD
    A["Stingray · задание движения"] --> C
    S["IMU, DVL, глубиномер"] --> E["Оценка состояния"]
    E --> C
    subgraph M["Контур ros2_control"]
        C["САУ"] -->|"Силы и моменты"| B["БФС ДРК"]
        B -->|"Тяга каждого движителя"| H["Аппаратный плагин"]
    end
    H --> T["Поток обмена со STM32"]
    T -->|"Телеметрия"| H
    H --> D["Публикация состояния и диагностика"]
```

За один период Controller Manager вызывает три операции.

1. **read()** получает последний согласованный снимок телеметрии и обновляет state interfaces.
2. **update()** выполняет активные контроллеры. САУ компенсирует возмущения, включая плавучесть. БФС ДРК распределяет требуемые силы и моменты с учётом геометрии, ограничений и отказов.
3. **write()** передаёт свежий набор команд потоку обмена. Ожидание ответа UART в этот цикл не входит.

При 100 Гц на весь цикл отводится 10 мс. Это начальная настройка стенда. На целевом компьютере нужно измерять длительность цикла, пропуски периодов и возраст данных по отдельности. Повторное чтение старого пакета не обновляет время измерения.

## 2. Где писать новый код

Пакет — единица сборки и распространения. В одном пакете могут находиться несколько нод, библиотека, плагин или только конфигурация. Нода участвует в графе ROS. Исполняемый файл может запустить одну или несколько нод. Плагин загружает процесс-хозяин через pluginlib.

| Пакет | Что в нём хранить | Кто использует результат |
|---|---|---|
| `stingray_description` | Общие макросы Xacro, геометрию, крепления датчиков, каналы плат и описание аппаратных интерфейсов | robot_state_publisher, Controller Manager, БФС |
| `stingray_bringup` | Launch-файлы, выбор модели, режим оборудования, параметры алгоритмов и remapping | Оператор запускает систему одной командой |
| `stingray_transport` | C++ библиотеку транспорта, кодек протокола, таймауты и обработку частичных пакетов | Аппаратный плагин и тесты с эмулятором платы |
| `stingray_hardware` | Преобразование данных платы в state interfaces и команд в кадры, управление подключением | Resource Manager |
| `stingray_thruster_allocator` | Математику распределения тяги, проверку геометрии и плагин БФС ДРК | САУ задаёт силы и моменты, плагин захватывает интерфейсы движителей |
| `stingray_motion_controller` | Регуляторы движения, ориентации и глубины, компенсацию плавучести, проверку свежести задания | БФС получает требуемое воздействие |
| `stingray_state_estimator` | Объединение измерений с учётом времени, систем координат и погрешностей | САУ получает оценку через `odometry/filtered` |
| `stingray_interfaces` | Общие типы msg, srv и action, когда стандартных сообщений недостаточно | Потребители и производители данных |
| `stingray_diagnostics` | Сводное состояние оборудования, задержки, отказы и насыщение | Оператор и журнал испытаний |

**Как выбрать форму компонента**

- Чистая математика, парсер или кодек — библиотека C++ с модульными тестами.
- Компонент предоставляет ресурсы оборудования — аппаратный плагин. Для одной платы с несколькими каналами подходит `SystemInterface`.
- Алгоритм должен выполняться в каждом такте управления и владеть командами — `ControllerInterface`. Если вышестоящий контроллер записывает в его входные интерфейсы, используем `ChainableControllerInterface`.
- Компонент обрабатывает сообщения в собственном темпе — обычная нода. Примеры включают оценку состояния и преобразование давления в глубину.
- Нужно только опубликовать state interfaces — сначала проверяем возможности готового broadcaster.

Новые пакеты создаём по мере появления функциональности. На первом этапе достаточно description и bringup.

## 3. Как добавить аппарат

### Файлы и источники данных

Пути в таблице указаны относительно корня соответствующего пакета. Для примера используется условный двухканальный стенд `bench2`.

| Пакет | Путь | Содержимое |
|---|---|---|
| description | `urdf/common/thruster.xacro` | Макрос одного движителя |
| description | `urdf/hardware/thrusters.ros2_control.xacro` | Выбор плагина и объявление интерфейсов |
| description | `robots/bench2/robot.urdf.xacro` | Состав модели, корневой link, подключение макросов |
| description | `robots/bench2/geometry.yaml` | Положение, ориентация и физические пределы тяги |
| description | `robots/bench2/hardware.yaml` | Сопоставление имён движителей с каналами электроники |
| bringup | `launch/core.launch.py` | Общая точка запуска |
| bringup | `config/bench2/controllers.yaml` | Частота цикла, типы и параметры контроллеров |
| bringup | `config/bench2/motion_controller.yaml` | Коэффициенты САУ и режимы регулирования |

Пример геометрии. Все числа условные. Положение задано в метрах относительно начала base_link, углы RPY в радианах, тяга в ньютонах. В примере положительная тяга направлена вдоль локальной оси X.

```yaml
thrusters:
  left:
    position: [0.0, 0.2, 0.0]
    rpy: [0.0, 0.0, 0.0]
    min_thrust: -30.0
    max_thrust: 40.0
  right:
    position: [0.0, -0.2, 0.0]
    rpy: [0.0, 0.0, 0.0]
    min_thrust: -30.0
    max_thrust: 40.0
```

Пример привязки к плате в hardware.yaml.

```yaml
thruster_board:
  channels:
    left: 0
    right: 1
```

Имена связывают геометрию, URDF, контроллер и каналы платы. Порядок перечисления ключей YAML не определяет канал. При инициализации проверяем уникальность каналов, совпадение имён и корректность пределов. Для массивов команд порядок задаётся явно списком joints.

### Как использовать одну геометрию дважды

Xacro загружает geometry.yaml через `xacro.load_yaml` и передаёт координаты макросам. Для каждого движителя создаём физический joint в URDF и одноимённую запись в секции ros2_control. Для неподвижного датчика задаём fixed joint. В режиме mock для наблюдения за командой добавляем одноимённый state interface.

```xml
<ros2_control name="BenchSystem" type="system">
  <hardware>
    <plugin>mock_components/GenericSystem</plugin>
  </hardware>
  <joint name="left">
    <command_interface name="thrust"/>
    <state_interface name="thrust">
      <param name="initial_value">0.0</param>
    </state_interface>
  </joint>
  <joint name="right">
    <command_interface name="thrust"/>
    <state_interface name="thrust">
      <param name="initial_value">0.0</param>
    </state_interface>
  </joint>
</ros2_control>
```

Это фрагмент внутри robot. GenericSystem отражает команды в состоянии. Такой стенд проверяет путь команды. Динамику аппарата и реальную тягу он не моделирует.

БФС получает путь к тому же geometry.yaml через параметр. Для каждого движителя поворачиваем единичный вектор локальной X в систему корпуса и получаем направление **dᵢ**. Радиус-вектор **rᵢ** отсчитываем от точки, относительно которой САУ задаёт моменты. Столбец матрицы распределения содержит **dᵢ** и **rᵢ × dᵢ**. Для N движителей размер матрицы — 6 × N.

**Проверка знаков на стенде.** При геометрии выше Fx = f_left + f_right, Mz = 0,2 × (f_right − f_left). Команды [10, 10] дают 20 Н и 0 Н·м. Команды [10, −10] дают 0 Н и −4 Н·м. Эти два случая стоит перенести в GoogleTest. Стенд управляет только Fx и Mz. Перед активацией проверяем ранг матрицы по запрошенным осям и отдельно учитываем пределы тяги.

### Порядок добавления модели

1. Создать каталоги `robots/<robot>` и `config/<robot>`. Скопировать ближайший по составу профиль и проверить каждый канал по схеме подключения.
2. Заполнить геометрию и описать датчики. Использовать единицы СИ. Зафиксировать направления осей, знаки тяги и точку расчёта моментов.
3. Подключить общие макросы. Объявить аргумент Xacro `hardware` со значением по умолчанию `mock`. Неизвестный режим должен прерывать запуск.
4. Добавить параметры контроллеров. Список движителей сверить с геометрией. Для новой модели с другим драйвером отдельно реализовать и зарегистрировать плагин.
5. Установить каталоги через CMake перед `ament_package()`. Для description использовать `install(DIRECTORY urdf robots DESTINATION share/${PROJECT_NAME})`, для bringup — аналогичную команду с `launch config`.
6. В launch выбрать оба каталога по одному аргументу robot. При статическом списке choices добавить имя модели. Передать результат Xacro в robot_state_publisher, запустить ros2_control_node с controllers.yaml и загрузить контроллеры через spawner.
7. Проверить описания всех моделей в CI. Любая ошибка имени, канала или геометрии должна обнаруживаться до выдачи команд.

## 4. Первый запуск без оборудования

Пример `controllers.yaml` для bench2.

```yaml
controller_manager:
  ros__parameters:
    update_rate: 100
    joint_state_broadcaster:
      type: joint_state_broadcaster/JointStateBroadcaster
    thruster_controller:
      type: forward_command_controller/ForwardCommandController

thruster_controller:
  ros__parameters:
    joints: [left, right]
    interface_name: thrust
```

В Jazzy передаём параметры самого контроллера через `spawner thruster_controller --param-file <путь-к-controllers.yaml>`. Менеджер получает URDF через топик robot_description. Для пользовательского поля thrust смотрим dynamic_joint_states.

В первом терминале из корня рабочей области после реализации launch-файла выполнить

```bash
colcon build --symlink-install --packages-up-to stingray_bringup
source install/setup.bash
ros2 launch stingray_bringup core.launch.py robot:=bench2 hardware:=mock
```

Во втором терминале проверить, что загружен именно виртуальный стенд. Команду ниже использовать только на нём.

```bash
source install/setup.bash
ros2 control list_hardware_components
ros2 control list_controllers
ros2 control list_hardware_interfaces
ros2 topic pub --once /thruster_controller/commands std_msgs/msg/Float64MultiArray '{data: [10.0, -10.0]}'
ros2 topic echo --once /dynamic_joint_states
ros2 control set_controller_state thruster_controller inactive
ros2 control list_hardware_interfaces
```

Ожидаем два активных контроллера до отключения. Интерфейсы left/thrust и right/thrust заняты. В состоянии видны 10 и −10 соответственно. После деактивации командные интерфейсы свободны. Освобождение интерфейса само по себе не подтверждает обнуление реального привода.

**Вторая модель.** Для bench4 добавить ещё два движителя в профиль, задать им уникальные каналы и включить в список joints. Запустить `robot:=bench4` вместо bench2. Ожидаем четыре командных интерфейса и массив из четырёх элементов. Общий launch и алгоритм управления остаются прежними.

**Два аппарата одновременно.** Аргумент robot выбирает модель, namespace различает экземпляры. Для auv1 и auv2 нужны отдельные Controller Manager, относительные имена топиков, подходящие ключи YAML и уникальные frame_id в общем дереве TF. Namespace не меняет строки внутри сообщений. Пример проверки — `ros2 control list_controllers -c /auv1/controller_manager`.

## 5. Как написать следующую ноду на C++

Учебный пример преобразует абсолютное давление в глубину. Выделять отдельный пакет для каждого преобразования необязательно. Если эта функция нужна только оценивателю, её можно разместить в его библиотеке.

### Сначала определить контракт

| Свойство | Решение для примера |
|---|---|
| Пакет / исполняемый файл / имя ноды | `stingray_depth` / `depth_converter_node` / `depth_converter` |
| Вход | `pressure/data`, sensor_msgs/msg/FluidPressure, Па |
| Выход | `depth/data`, std_msgs/msg/Float64, м, положительное направление вниз |
| Параметры запуска | water_density в кг/м³, surface_pressure в Па |
| Частота и QoS | Один результат на входное сообщение, SensorDataQoS |
| Некорректные данные | Ошибка запуска при неверных параметрах, пропуск нечисловых измерений |

Для интеграции с оценивателем потребуется сохранить исходную временную метку и дисперсию. Float64 выбран только для проверки вычисления. Давление на поверхности нужно измерить перед погружением.

### Создать пакет

```bash
mkdir -p src/navigation
(cd src/navigation && ros2 pkg create stingray_depth --build-type ament_cmake --dependencies rclcpp sensor_msgs std_msgs)
```

В файле `src/navigation/stingray_depth/src/depth_converter_node.cpp` разместить код

```cpp
#include <cmath>
#include <memory>
#include <stdexcept>
#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/fluid_pressure.hpp>
#include <std_msgs/msg/float64.hpp>

class DepthConverter final : public rclcpp::Node
{
    using Pressure = sensor_msgs::msg::FluidPressure;
    using Depth = std_msgs::msg::Float64;

public:
    DepthConverter() : Node("depth_converter")
    {
        rho_ = declare_parameter<double>("water_density", 1000.0);
        p0_ = declare_parameter<double>("surface_pressure", 101325.0);
        if (!std::isfinite(rho_) || rho_ <= 0.0 ||
            !std::isfinite(p0_) || p0_ <= 0.0) {
            throw std::invalid_argument("Invalid water density or surface pressure");
        }
        pub_ = create_publisher<Depth>("depth/data", rclcpp::SensorDataQoS());
        sub_ = create_subscription<Pressure>(
            "pressure/data", rclcpp::SensorDataQoS(),
            [this](Pressure::ConstSharedPtr msg) {
                const double p = msg->fluid_pressure;
                if (!std::isfinite(p) || p <= 0.0) {
                    return;
                }
                Depth result;
                result.data = (p - p0_) / (rho_ * 9.80665);
                pub_->publish(result);
            });
    }

private:
    double rho_, p0_;
    rclcpp::Publisher<Depth>::SharedPtr pub_;
    rclcpp::Subscription<Pressure>::SharedPtr sub_;
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<DepthConverter>());
    rclcpp::shutdown();
    return 0;
}
```

Конструктор читает параметры один раз. Для динамической перенастройки нужен обработчик обновлений. Подписка и издатель хранятся в полях класса, чтобы оставаться живыми после выхода из конструктора. Executor внутри spin вызывает обработчик при получении сообщения. Захват `[this]` даёт доступ к параметрам и издателю. Отдельный таймер здесь не нужен.

### Собрать и проверить

В сгенерированном CMakeLists.txt сохранить find_package для трёх зависимостей. Перед ament_package() добавить

```cmake
add_executable(depth_converter_node src/depth_converter_node.cpp)
target_compile_features(depth_converter_node PRIVATE cxx_std_20)
ament_target_dependencies(depth_converter_node rclcpp sensor_msgs std_msgs)
install(TARGETS depth_converter_node DESTINATION lib/${PROJECT_NAME})
```

package.xml описывает зависимости для colcon и rosdep. CMake собирает и устанавливает конкретную цель. Для каждой новой зависимости проверяем оба файла.

```bash
colcon build --symlink-install --packages-select stingray_depth
source install/setup.bash
ros2 run stingray_depth depth_converter_node
```

В другом терминале после подключения окружения запустить подписчика, затем из третьего терминала отправить измерение.

```bash
# Терминал 2
ros2 topic echo --once /depth/data --qos-reliability best_effort

# Терминал 3
ros2 topic pub --once /pressure/data sensor_msgs/msg/FluidPressure '{fluid_pressure: 111131.65}'
```

При параметрах по умолчанию ожидаем 1 м с учётом погрешности float. Для 101325 Па ожидаем 0 м. При отсутствии сообщений проверить `ros2 node info /depth_converter` и `ros2 topic info -v /pressure/data`.

### Подключить к bringup

В `config/<robot>/depth.yaml` записать параметры ноды. Добавить stingray_depth в exec_depend пакета bringup.

```yaml
depth_converter:
  ros__parameters:
    water_density: 1000.0
    surface_pressure: 101325.0
```

Фрагмент launch для датчика, который публикует давление в ms5837/pressure. Аргумент robot должен быть объявлен в общем launch-файле. Добавить depth_node в LaunchDescription.

```python
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

depth_node = Node(
    package="stingray_depth",
    executable="depth_converter_node",
    parameters=[PathJoinSubstitution([
        FindPackageShare("stingray_bringup"), "config",
        LaunchConfiguration("robot"), "depth.yaml",
    ])],
    remappings=[("pressure/data", "ms5837/pressure")],
)
```

## 6. Переход на STM32 и собственные контроллеры

1. **Аппаратный плагин.** В on_init проверить параметры, имена и каналы. В on_configure открыть транспорт и проверить связь. В on_activate подготовить нулевые команды. Для общего UART назначить одного владельца, даже если плата обслуживает несколько подсистем.
2. **Обмен.** Вынести блокирующий ввод-вывод в отдельный поток. Передавать согласованные снимки через заранее выделенные буферы. Хранить номер пакета и время получения. Проверять возраст отдельно для задания, измерений и связи.
3. **БФС.** При конфигурации построить матрицу и связать интерфейсы по именам. В update распределять тягу, учитывать насыщение и публиковать недостигнутое воздействие. Для САУ экспортировать шесть входов сил и моментов. Прямой стендовый контроллер перед активацией БФС отключить.
4. **САУ.** Передавать последнее задание и оценку состояния из подписок в цикл через подходящий для реального времени буфер. Использовать фактический period. В update избегать выделений памяти, ожидания транспорта и блокирующего логирования.
5. **Защиты.** Разделить состояние Active и физическое разрешение тяги. Предусмотреть запрет тяги при деактивации и ошибке, независимый watchdog на STM32 и явное повторное разрешение после восстановления. Проверить обрыв связи и остановку процесса на стенде до испытаний с движителями.

Для обоих типов плагинов потребуются общая библиотека CMake, регистрация класса через PLUGINLIB_EXPORT_CLASS, XML с типом и базовым классом, экспорт описания плагина и установка библиотеки. В тесте проверить загрузку по имени из конфигурации.

## 7. План изменений и критерии приёмки

| Этап | Что должно проверяться |
|---|---|
| 1. Описания моделей | Xacro раскрывается для bench2 и bench4. Имена joints уникальны, положения датчиков совпадают со схемой |
| 2. Bringup и mock | Одинаковая команда с разным robot даёт два или четыре канала. Видны команды, состояния и освобождение интерфейсов |
| 3. Собственный SystemInterface | Загрузка через pluginlib, переходы lifecycle, отказ при дублировании канала |
| 4. БФС и цепочка контроллеров | Тесты знаков, ранга, пределов и отказа движителя. Один владелец каждого командного интерфейса |
| 5. Транспорт и STM32 | Проверены фрагментация пакетов, задержка, потеря связи и восстановление без самозапуска |
| 6. Датчики, оценка и САУ | Записи rosbag воспроизводятся, проверяются временные метки, координаты, устаревшие данные и насыщение |
| 7. Интеграция со Stingray | Проверены режимы задания, переключение источника, остановка и повторный запуск |

**До фиксации интерфейсов согласовать** оси корпуса и навигационной системы, знак глубины, точку приложения моментов, режимы вертикального управления, формат задания и реакцию на потерю каждого источника данных. Для трёх линейных скоростей и трёх углов нужен явный контракт. Поле angular в Twist означает угловую скорость. Выбор протокола STM32 остаётся открытым до стендового сравнения.

## Материалы ROS 2 Jazzy

- [Controller Manager и spawner](https://control.ros.org/jazzy/doc/ros2_control/controller_manager/doc/userdoc.html)
- [Аппаратные интерфейсы в URDF](https://control.ros.org/jazzy/doc/ros2_control/hardware_interface/doc/hardware_interface_types_userdoc.html)
- [Виртуальное оборудование](https://control.ros.org/jazzy/doc/ros2_control/hardware_interface/doc/mock_components_userdoc.html)
- [Forward Command Controller](https://control.ros.org/jazzy/doc/ros2_controllers/forward_command_controller/doc/userdoc.html)
- [Написание контроллера](https://control.ros.org/jazzy/doc/ros2_controllers/doc/writing_new_controller.html)
- [Цепочка контроллеров](https://control.ros.org/jazzy/doc/ros2_control_demos/example_12/doc/userdoc.html)
- [Несколько экземпляров Controller Manager](https://control.ros.org/jazzy/doc/ros2_control_demos/example_15/doc/userdoc.html)
