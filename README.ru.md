![Комплект Vistokrat](docs/cover.svg)

# Сборка Vistokrat

[English](README.md) · **Русский** &nbsp; / &nbsp; [Установка](HOWTOINSTALL.ru.md) · [Совместимость](ICD.ru.md) · [Изменения](CHANGELOG.ru.md)

Одна команда загружает клиент Android, движок и сервер комнат. У каждого компонента своя история и свои теги. Для игры с ботами достаточно [клиента и движка](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.ru.md).

[Выпуск v0.1.1](https://github.com/Vistokrat/workspace/releases/tag/v0.1.1) · [Готовые APK](https://github.com/Vistokrat/mobile/releases/tag/v0.1.15%2B32)

```sh
git clone --branch v0.1.1 --recurse-submodules https://github.com/Vistokrat/workspace.git
cd workspace
bash check.sh
```

Проверяйте чистую копию до начала сборки. Нужны Git, Bash и Python версии 3.11 или новее. Если Python 3 запускается командой `python`, укажите `PYTHON=python`.

| Компонент | Версия | Задачи |
| --- | --- | --- |
| [Клиент](https://github.com/Vistokrat/mobile/blob/main/README.ru.md) | [`v0.1.15+32`](https://github.com/Vistokrat/mobile/releases/tag/v0.1.15%2B32) | Стол на Flutter, обучение, Android, Bluetooth и запись пули |
| [Движок](https://github.com/Vistokrat/engine/blob/main/README.ru.md) | [`v0.1.1+2`](https://github.com/Vistokrat/engine/releases/tag/v0.1.1%2B2) | Правила, начисления, боты и сохранения на Rust |
| [Сервер](https://github.com/Vistokrat/server/blob/main/README.ru.md) | [`v0.2.1`](https://github.com/Vistokrat/server/releases/tag/v0.2.1) | Комнаты на Go, сеансы игроков и интеграция с Docker |

## Как вносить изменения

Добавляйте функцию и тесты в тот компонент, который отвечает за её поведение. Если меняется вызов из другого модуля, обновите описание интерфейса на обоих языках. Для общего выпуска выберите проверенные теги компонентов, обновите ссылки на их коммиты в одном коммите workspace и запустите [проверку интеграции](.github/workflows/integration.yml). Идентификаторы коммитов хранятся в родительском репозитории. Относительные адреса в [.gitmodules](.gitmodules) сохраняют соседнее расположение каталогов.

Клонируйте репозиторий целиком. В архивы исходников GitHub содержимое субмодулей не входит.
