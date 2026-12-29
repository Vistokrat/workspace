# Локальная установка

[English](HOWTOINSTALL.md) · **Русский**

Сначала [клонируйте проект](README.ru.md). Запускайте команды в Bash из корня workspace. В Windows используйте Git Bash. Для обновления существующей копии сначала сохраните свои изменения, затем получите закреплённые версии.

```sh
git pull --ff-only
git submodule sync --recursive
git submodule update --init --recursive
bash check.sh
```

## Запуск отдельного компонента

- [Движок](https://github.com/Vistokrat/engine/blob/main/HOWTOINSTALL.ru.md) с Rust и Cargo — `cd engine && cargo run --locked --example vistokrat`.
- [Клиент](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.ru.md) с Flutter, Android SDK и Rust — `python3 mobile/tool/build_local.py --local-test`. Две тестовые APK появятся в `mobile/build/local-apks`. В них доступны офлайн-игра и Bluetooth. Для игры через сервер потребуется его открытый сертификат.
- [Сервер комнат](https://github.com/Vistokrat/server/blob/main/LINUX.ru.md) с Linux-контейнерами, Docker Compose, Dart и Python — выполните команды ниже для нового тестового проекта со свободным портом 18655. Проверка создаёт тестовых игроков.

```sh
docker compose -p vistokrat-ci -f server/compose.yaml build table
docker compose -p vistokrat-ci -f server/compose.yaml up -d --no-build --pull never --wait --wait-timeout 90
python3 -B server/lab_check.py --project vistokrat-ci --dart
docker compose -p vistokrat-ci -f server/compose.yaml down
```

Даже при ошибке выполните последнюю команду для остановки стенда. Именованные тома сохранятся. Для повторной изолированной проверки используйте новое имя проекта во всех командах. Оставьте порт доступным только на этом компьютере.
