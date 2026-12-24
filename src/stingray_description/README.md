# stingray_description

## Запуск в ROS 2 Jazzy

В devcontainer из корня репозитория выполните

```bash
bash tools/workspace.sh build
source install/local_setup.bash
ros2 launch stingray_description display.launch.py robot:=demo
```

По умолчанию запускается учебная модель `demo` из `robots/demo/`.
Все размеры, расположение десяти движителей, VN100 и глубиномера придуманы
для визуализации. Начало координат выбрано в центре коробки.
Не используйте эти данные для управления аппаратом.

Для работы без окна добавьте `use_rviz:=false`. В другом терминале можно проверить TF
и отдельно получить XML из установленного пакета.

```bash
source install/local_setup.bash
pkg_share="$(ros2 pkg prefix --share stingray_description)"
xacro "$pkg_share/robots/demo/robot.urdf.xacro" > /tmp/demo.urdf
ros2 run tf2_ros tf2_echo base_link base_link_fur
```

## Заполнение NeoWelt

В `robots/neowelt/` замените `null` измерениями. Ноль допустим как измеренное
значение координаты или угла. Источники измерений укажите в комментариях YAML.

| Файл | Что подтвердить по CAD и комплектации |
| --- | --- |
| `geometry.yaml` | Общее начало координат на корпусе, длину, высоту, ширину и позу центра визуальной модели в FUR |
| `thrusters.yaml` | Позицию и ориентацию каждого движителя с учётом знака силы на аппарат |
| `sensors.yaml` | Состав и модели датчиков, позу измерительных осей VN100, точку измерения давления и ориентацию фрейма глубиномера |

Удалите неподтверждённые записи датчиков, при отсутствии датчиков задайте
`sensors: {}`. Каждую связь TF должен публиковать один источник.
Имена дочерних фреймов должны быть уникальны.

В `base_link` (FLU) оси направлены вперёд, влево, вверх. В дочернем
`base_link_fur` (FUR) они направлены вперёд, вверх, вправо.
Поворот +π/2 вокруг X уже переводит (x, y, z) в (x, −z, y).
Координаты FUR записывайте без повторного преобразования.
Размеры box по XYZ в FUR идут в порядке длина, высота, ширина.

Поля `position` (метры) и `rpy` (радианы вокруг фиксированных X, Y, Z)
задаются относительно `parent` для оборудования. В FUR второй угол задаёт
вращение вокруг вертикали. У движителей необязательны `min_thrust`
и `max_thrust` в ньютонах. Размеры цилиндров и маленьких коробок условны.

Для замены примитивов поместите модели в `meshes/neowelt/`. Внутри `hull`,
конкретного датчика или движителя добавьте поле вида
`mesh: package://stingray_description/meshes/neowelt/hull.stl`.
Экспортируйте в метрах, совместив оси и начало модели с локальным фреймом.
Поворот для коррекции STL задавайте внутри visual, сохраняя физическую позу.
После добавления файлов повторите сборку и запустите

```bash
ros2 launch stingray_description display.launch.py robot:=neowelt
```

В RViz включите TF → Show Names. Сверьте начало `imu_link` и три оси
с измерительными осями на чертеже. У `thruster_01_link` проверьте центр
и красную ось +X по вектору положительной силы на аппарат.
Выступ на цилиндре отмечает эту сторону. Для проверки чисел используйте
`ros2 run tf2_ros tf2_echo base_link_fur thruster_01_link`.

## Виртуальный стенд ros2_control

Оба launch-файла выбирают модель по `robots/<robot>/robot.urdf.xacro`.
Для просмотра геометрии используй display.launch.py. Для проверки команд
запускай core.launch.py отдельно. Он передаёт Xacro аргумент `mock_control:=true`
и загружает `stingray_bringup/config/<robot>/controllers.yaml`.

| robot | Каналы | Назначение |
|---|---|---|
| bench2 | thruster_1, thruster_2 | Двухканальный стенд без геометрии корпуса |
| demo | thruster_01 … thruster_10 | Учебная модель с десятью каналами |
| neowelt | thruster_01 … thruster_10 | Профиль требует измерений из CAD |

После сборки и подключения окружения запусти один стенд.

```bash
ros2 launch stingray_bringup core.launch.py robot:=demo use_rviz:=false
```

Во втором терминале подключи ту же рабочую область. Проверь, что оба
контроллера активны и у каждого движителя доступен интерфейс thrust.
Команды ниже предназначены только для изолированного mock-стенда demo.

```bash
source install/local_setup.bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
ros2 topic pub --once /thruster_controller/commands std_msgs/msg/Float64MultiArray '{data: [1,2,3,4,5,6,7,8,9,10]}'
ros2 topic echo --once /dynamic_joint_states
```

Сверь значения thrust по именам суставов. Порядок команды задаёт список
joints в YAML. GenericSystem зеркалирует команды в состояния. Углы вращения
винтов и динамика корпуса не вычисляются. Для проверки двух каналов останови
первый launch, выбери `robot:=bench2` и передай массив из двух чисел.
