# Локальная установка

[English](HOWTOINSTALL.md) · **Русский**

## Проверка комплекта `v0.1.2`

Запускайте команды в Bash из корня workspace. В Windows используйте Git Bash. Для локального кандидата выполните `python3 -B tools/check_versions.py` в полной копии с тремя компонентами. Проверка сверяет объявленные версии. Для подтверждения коммитов и тегов нужен полный клон Git.

Когда теги станут доступны, [клонируйте комплект](README.ru.md) или обновите существующую копию следующими командами. Сначала сохраните свои изменения, в том числе в субмодулях.

```sh
git fetch origin --tags
git switch --detach v0.1.2
git submodule sync --recursive
git submodule update --init --recursive
git submodule foreach 'git fetch origin --tags'
bash check.sh
```

## Переход с +32 на +35

В +32 нет встроенного обновления (с +33 обновление до +35 доступно из игры). Когда в [выпусках клиента](https://github.com/Vistokrat/mobile/releases) появится `v0.1.16+35`, установите публичный APK вручную поверх +32.

1. Выберите ту же архитектуру, что у установленной игры, `arm64-v8a` или `x86_64`. Сверьте SHA-256 файла по `SHA256SUMS` и подпись с установленной версией.
2. Откройте APK и подтвердите установку в Android. Если система отклонит обновление, сохраните установленную игру и её данные. Для проверки другой подписи используйте отдельное устройство.
3. Проверьте версию в профиле. Начиная с +33 игра проверяет [status.json](https://github.com/Vistokrat/mobile/releases/latest/download/status.json) при запуске и через **Профиль и статистика → Проверить обновления**. Загрузку выбираете вы, установку подтверждаете в Android. При сбое проверки можно играть без сети и по Bluetooth.

## Обновление стенда

Публичный APK не подключается к игровому серверу. Для игры по сети нужна отдельная сборка с открытым корневым сертификатом стенда. Она только проверяет статус обновлений.

1. Завершите партии и дождитесь записи результатов в профили. При остановке сервера комнаты и переписка пропадут. Сервер видит текст сообщений и хранит его в памяти до 24 часов.
2. Остановите сервер и сохраните полную копию закрытого каталога `TABLE_DATA`. Сохраните имя проекта Compose и том `identity`. Не удаляйте тома командой `down -v`.
3. Сначала запустите сервер `0.3.0`. Прежний сервер `0.2.1` отклоняет клиент `0.1.16`. Проверьте `table version`, затем вход со сборками стенда `0.1.15+32` и `0.1.16+35`. Проверьте прежний профиль. Для друзей, чата и заполнения мест ботами нужен новый клиент. См. `server/HOWTOINSTALL.ru.md` в этой копии.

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

Когда комплект `v0.1.2` появится в [выпусках workspace](https://github.com/Vistokrat/workspace/releases), сохраните четыре файла `.bundle`, `versions.json`, `RELEASE.md` и `SHA256SUMS` в новой папке. Сначала проверьте контрольные суммы. В файлах есть история Git и теги выпуска. Для сборки ещё нужны SDK и зависимости, которых нет в локальном кэше.

```sh
sha256sum -c SHA256SUMS
git clone --branch v0.1.2 workspace.bundle workspace
git clone --branch v0.1.1+2 engine.bundle workspace/engine
git clone --branch v0.3.0 server.bundle workspace/server
git clone --branch v0.1.16+35 mobile.bundle workspace/mobile
cd workspace
git submodule init
git submodule status
bash check.sh
```

У этих копий локальные файлы указаны как источники Git. Для получения новых выпусков используйте отдельную [копию с GitHub](README.ru.md). Для разработки создайте рабочую ветку в нужном компоненте.

## Возврат к предыдущему комплекту

Сохраните текущую папку. Предыдущий выпуск откройте отдельно.

```sh
git clone --branch v0.1.1 --recurse-submodules https://github.com/Vistokrat/workspace.git vistokrat-previous
cd vistokrat-previous
bash check.sh
```

Предыдущий комплект `v0.1.1` содержит клиент `0.1.15+32`, движок `0.1.1+2` и сервер `0.2.1`. Завершите партии, остановите новый сервер и сохраните его данные отдельно. Запустите предыдущий комплект с копией резервных данных, сделанной до обновления, и соответствующим сертификатом. В этой копии нет более поздних изменений. Android может запретить возврат к +32 даже с той же подписью. Проверьте +32 на отдельном эмуляторе и сохраните установленную игру вместе с партиями.
