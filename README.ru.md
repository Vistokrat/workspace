![Комплект Vistokrat](docs/cover.svg)

# Сборка Vistokrat

[English](README.md) · **Русский** &nbsp; / &nbsp; [Установка](HOWTOINSTALL.ru.md) · [Совместимость](ICD.ru.md) · [Изменения](CHANGELOG.ru.md)

Одна команда загружает клиент Android, движок и сервер комнат. У каждого компонента своя история и свои теги. Для игры с ботами достаточно [клиента и движка](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.ru.md).

## Кандидат на выпуск `v0.1.2`

В полной локальной копии проверьте версии командой `python3 -B tools/check_versions.py` из корня workspace. Нужен Python 3.11 или новее. Если Python 3 запускается командой `python`, используйте её вместо `python3`.

**С +32 на +35 нужно перейти вручную.** Начиная с +33 игра проверяет `status.json` на GitHub (с +33 обновление до +35 доступно из приложения). Установку подтверждаете вы. Публичный APK поддерживает игру без сети и по Bluetooth. Для игры на сервере соберите отдельный APK с сертификатом стенда и [сначала обновите сервер](HOWTOINSTALL.ru.md).

| Компонент | Версия | Задачи |
| --- | --- | --- |
| [Клиент](https://github.com/Vistokrat/mobile/blob/main/README.ru.md) | `v0.1.16+35` | Стол на Flutter, обучение, Android, Bluetooth и запись пули |
| [Движок](https://github.com/Vistokrat/engine/blob/main/README.ru.md) | [`v0.1.1+2`](https://github.com/Vistokrat/engine/releases/tag/v0.1.1%2B2) | Правила, начисления, боты и сохранения на Rust |
| [Сервер](https://github.com/Vistokrat/server/blob/main/README.ru.md) | `v0.3.0` | Комнаты на Go, сеансы игроков и интеграция с Docker |

После появления тегов в [репозитории workspace](https://github.com/Vistokrat/workspace) загрузите комплект вместе с субмодулями. Установите Git и Bash. Если нужно, задайте `PYTHON=python` для `check.sh`.

```sh
git clone --branch v0.1.2 --recurse-submodules https://github.com/Vistokrat/workspace.git
cd workspace
bash check.sh
```

## Как вносить изменения

Добавляйте функцию и тесты в тот компонент, который отвечает за её поведение. Если меняется вызов из другого модуля, обновите описание интерфейса на обоих языках. Для общего выпуска выберите проверенные теги компонентов, обновите ссылки на их коммиты в одном коммите workspace и запустите [проверку интеграции](.github/workflows/integration.yml). Идентификаторы коммитов хранятся в родительском репозитории. Относительные адреса в [.gitmodules](.gitmodules) сохраняют соседнее расположение каталогов.

Клонируйте репозиторий целиком. В архивы исходников GitHub содержимое субмодулей не входит.

## Лицензия

Исходный код распространяется по лицензии [GNU Affero General Public License v3.0](LICENSE) (`AGPL-3.0-only`). Сторонние ресурсы в `mobile` сохраняют собственные лицензии: шрифты `Manrope` и `Lora` — под `SIL OFL-1.1`, звуки `Kenney Casino Audio 1.1` — под `CC0-1.0`.
