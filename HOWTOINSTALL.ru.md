# Локальная установка

[English](HOWTOINSTALL.md) · **Русский**

Сначала [клонируйте проект](README.ru.md). Запускайте команды в Bash из корня workspace. В Windows используйте Git Bash. Для обновления существующей копии сначала сохраните свои изменения, затем получите закреплённые версии.

```sh
git fetch origin --tags
git switch --detach v0.1.1
git submodule sync --recursive
git submodule update --init --recursive
git submodule foreach 'git fetch origin --tags'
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

## Установка из файлов выпуска

Скачайте четыре файла `.bundle`, `versions.json`, `RELEASE.md` и `SHA256SUMS` из [выпуска v0.1.1](https://github.com/Vistokrat/workspace/releases/tag/v0.1.1) в новую папку. Сначала проверьте контрольные суммы. В файлах есть история Git и теги выпуска. Для сборки ещё нужны SDK и зависимости, которых нет в локальном кэше.

```sh
sha256sum -c SHA256SUMS
git clone --branch v0.1.1 workspace.bundle workspace
git clone --branch v0.1.1+2 engine.bundle workspace/engine
git clone --branch v0.2.1 server.bundle workspace/server
git clone --branch v0.1.15+32 mobile.bundle workspace/mobile
cd workspace
git submodule init
git submodule status
bash check.sh
```

У этих копий локальные файлы указаны как источники Git. Для получения новых выпусков используйте отдельную [копию с GitHub](README.ru.md). Для разработки создайте рабочую ветку в нужном компоненте.

## Возврат к предыдущему комплекту

Сохраните текущую папку. Предыдущий выпуск откройте отдельно.

```sh
git clone --branch v0.1.0 --recurse-submodules https://github.com/Vistokrat/workspace.git vistokrat-previous
cd vistokrat-previous
bash check.sh
```

Предыдущий комплект содержит клиент 0.1.15+31, движок 0.1.1 и сервер 0.2.0. Завершите действующие партии перед заменой сервера. Android может запретить установку более ранней версии даже с той же подписью. Проверьте прежний клиент на отдельном эмуляторе и сохраните установленную игру вместе с партиями.
