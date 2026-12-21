# Stingray Core 2

Бортовая платформа управления движением АНПА. Сейчас в репозитории настроена среда разработки. Прикладные ROS-пакеты появятся в следующих PR.

Core отвечает за оценку состояния, стабилизацию, БФС ДРК и связь со STM32. Внешний проект Stingray формирует задания и выполняет миссии.

## Быстрый старт

На Ubuntu установи Docker Engine с Compose v2, xauth, VS Code и расширение Dev Containers. Открой корень репозитория и выбери **Dev Containers: Reopen in Container**. При создании контейнера запускается сборка рабочей области.

При открытии VS Code запускает `bash tools/dev.sh build` на хосте. Compose использует готовый локальный образ. UID и GID пользователя developer берутся с хоста. После изменения Dockerfile пересоздай контейнер через **Dev Containers: Rebuild Container**.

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

Образ содержит ROS 2 Jazzy, Cyclone DDS, ros2_control, Eigen, libmodbus, LLVM 18 и Ruff. Для CMake задан C++20. Пока src пуст, проверяются окружение и конфигурация, сборка пакетов и тесты пропускаются. CI запускает изолированный контейнер. Для разработки на Linux используется compose.yaml.

## Несколько контейнеров и GUI

На хосте один раз выполни `bash tools/dev.sh build`. В отдельных терминалах из корня проекта запусти

```bash
bash tools/dev.sh
bash tools/dev.sh rqt
bash tools/dev.sh rviz2
```

Каждый вызов создаёт отдельный временный контейнер с общим репозиторием. Можно открыть несколько оболочек. Сборку запускай в одной из них, чтобы не было одновременной записи в build, install и log. При смене пакетов выполни `source install/local_setup.bash` в уже открытых терминалах. Для разных веток используй отдельные git worktree.

- На Linux используется сеть хоста. По умолчанию ROS_DOMAIN_ID=0. Для отдельного графа задай, например, `ROS_DOMAIN_ID=17 bash tools/dev.sh rqt`. Участникам одного графа нужен одинаковый домен. Порты хоста общие.
- Для X11 и Wayland с XWayland запускай из терминала графической сессии. Скрипт копирует cookie текущего DISPLAY через xauth. Без DISPLAY доступна работа по SSH без GUI. После смены сеанса перезапусти контейнер. Проверка OpenGL — `bash tools/dev.sh glxinfo -B`. Для программного рендеринга — `LIBGL_ALWAYS_SOFTWARE=1 bash tools/dev.sh rviz2`.
- Контейнеры разработки получают весь /dev, включая новые устройства, и доступ к символьным и блочным устройствам. Действуют файловые права Linux. При первом запуске скрипт создаёт локальный .env с GID input и render, если файла ещё нет. Для существующего .env сверь INPUT_GID и RENDER_GID через `getent group input render`. Один UART должен обслуживать один процесс.
- Используй этот режим только с доверенным кодом. Доступ к устройствам, дискам, сети и дисплею хоста существенно ослабляет изоляцию. Для запуска проверок без такого доступа используй команду docker run выше.

[Правила разработки](CONTRIBUTING.md) · [Границы Core](docs/architecture.md) · [Решения](docs/adr/README.md)

## Git

Открывай корень клона с каталогом .git. Проверь `git status` и `git remote -v` в /ws. Для SSH запусти `ssh-add -l` на хосте и в контейнере. VS Code использует встроенную переадресацию агента. tools/dev.sh передаёт сокет работающего агента и имя с почтой из git config. Закрытые ключи не копируются. Доступ к агенту давай только доверенным контейнерам. Для HTTPS в VS Code используй настроенный на хосте credential helper.
