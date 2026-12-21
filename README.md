# Stingray Core 2

Бортовая платформа управления движением АНПА. Сейчас в репозитории настроена среда разработки. Прикладные ROS-пакеты появятся в следующих PR.

Core отвечает за оценку состояния, стабилизацию, БФС ДРК и связь со STM32. Внешний проект Stingray формирует задания и выполняет миссии.

## Быстрый старт

Установи Docker, VS Code и расширение Dev Containers. Открой корень репозитория и выбери **Dev Containers: Reopen in Container**. При создании контейнера запускается сборка рабочей области.

В терминале контейнера выполни

```bash
bash tools/workspace.sh check
```

Без VS Code на Linux можно выполнить те же проверки через Docker

```bash
docker build -f docker/Dockerfile -t stingray-dev .
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$PWD:/ws" -w /ws stingray-dev bash tools/workspace.sh check
```

Образ содержит ROS 2 Jazzy, Cyclone DDS, ros2_control, Eigen, libmodbus, LLVM 18 и Ruff. Для CMake задан C++20. Пока src пуст, проверяются окружение и конфигурация, сборка пакетов и тесты пропускаются. Доступ к устройствам хоста по умолчанию отключён.

[Правила разработки](CONTRIBUTING.md) · [Границы Core](docs/architecture.md) · [Решения](docs/adr/README.md)
