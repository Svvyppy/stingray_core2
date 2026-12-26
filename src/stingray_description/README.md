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

## Профиль NeoWelt

Позиции и ориентации десяти движителей, VN100, датчика давления и DVL
перенесены без изменения из `robots/neowelt/06.00 NeoWelt.urdf` и заданы
относительно `base_link`, как в экспорте. В профиле NeoWelt фрейма
`base_link_fur` нет.
Для каждого движителя в `robots/neowelt/thrusters.yaml` задайте `model: T200`
или `model: T50`. Макрос подставляет STL из `meshes/common/thruster/`.
Эти два STL используют миллиметры, поэтому генератор автоматически задаёт
масштаб `0.001` по всем осям. При необходимости его можно переопределить полем
`mesh_scale: [x, y, z]`. У файлов локальная длинная ось — Z, поэтому генератор
поворачивает визуальную модель так, чтобы она совпала с +X фрейма движителя,
и совмещает центр её bounding box с началом фрейма. Визуальные поправки можно
переопределить полями `mesh_origin: [x, y, z]` и
`mesh_rpy: [roll, pitch, yaw]`; физическая поза joint при этом не меняется.
Пока типы отдельных движителей не подтверждены по CAD, поле `model` оставлено
`null`, поэтому будет показана условная геометрия цилиндра. При желании можно
указать собственное поле `mesh` с URI `package://`.

Общий генератор присоединяет mesh корпуса непосредственно к `base_link`.
По умолчанию путь строится по имени робота как
`package://stingray_description/meshes/<robot>/<robot>.STL`.
Для NeoWelt это `meshes/neowelt/neowelt.STL`. В исходном URDF габариты корпуса
не записаны. После приведения STL-осей применяется дополнительный поворот
корпусной модели на 180° по курсу; фрейм `base_link` и позы устройств не
поворачиваются. Для `VN100` и DVL visual origin совмещает объёмный центроид
меша с link-фреймом; тонкая ось моделей переводится в вертикальную. Исходные
позы `imu_link` и `dvl_link` сохранены.

Общие STL доступны другим ROS-пакетам через зависимости от
`stingray_description` и URI, например
`package://stingray_description/meshes/common/sensors/vn100.STL` или
`package://stingray_description/meshes/common/thruster/T200.STL`. Каталог
`meshes/` уже устанавливается вместе с пакетом.

Положение DVL и датчиков взято из предоставленной CAD-выгрузки. Оси измерений
VN100, точку измерения глубиномера и фактическую модель каждого движителя
следует сверить по документации комплектующих и CAD. Каждую связь TF должен
публиковать один источник; имена дочерних фреймов должны быть уникальны.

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
и направление локальной +X по вектору положительной силы на аппарат.
Направление видно по осям TF. Для проверки чисел используйте
`ros2 run tf2_ros tf2_echo base_link thruster_01_link`.

## Виртуальный стенд ros2_control

Оба launch-файла выбирают модель по `robots/<robot>/robot.urdf.xacro`.
Для просмотра геометрии используй display.launch.py. Для проверки команд
запускай core.launch.py отдельно. Он передаёт Xacro аргумент `mock_control:=true`
и загружает `stingray_bringup/config/<robot>/controllers.yaml`.

| robot | Каналы | Назначение |
|---|---|---|
| bench2 | thruster_01, thruster_02 | Двухканальный учебный стенд |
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
