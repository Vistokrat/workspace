![Комплект Vistokrat](docs/cover.svg)

# Сборка Vistokrat

[English](README.md) · **Русский** &nbsp; / &nbsp; [Установка](HOWTOINSTALL.ru.md) · [Совместимость](ICD.ru.md) · [Изменения](CHANGELOG.ru.md)

Одна команда загружает клиент Android, движок и сервер комнат. У каждого компонента своя история и свои теги. Для игры с ботами достаточно [клиента и движка](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.ru.md).

```sh
git clone --recurse-submodules https://github.com/Vistokrat/workspace.git
cd workspace
bash check.sh
```

Проверяйте чистую копию до начала сборки. Нужны Git, Bash и Python версии 3.11 или новее. Если Python 3 запускается командой `python`, укажите `PYTHON=python`.

| Компонент | Версия | Задачи |
| --- | --- | --- |
| [Клиент](https://github.com/Vistokrat/mobile/blob/main/README.ru.md) | `v0.1.15+31` | Стол на Flutter, обучение, Android, Bluetooth и запись пули |
| [Движок](https://github.com/Vistokrat/engine/blob/main/README.ru.md) | `v0.1.1` | Правила, начисления, боты и сохранения на Rust |
| [Сервер](https://github.com/Vistokrat/server/blob/main/README.ru.md) | `v0.2.0` | Комнаты на Go, сеансы игроков и интеграция с Docker |

## Как вносить изменения

Добавляйте функцию и тесты в тот компонент, который отвечает за её поведение. Если меняется вызов из другого модуля, обновите описание интерфейса на обоих языках. Для общего выпуска выберите проверенные теги компонентов, обновите ссылки на их коммиты в одном коммите workspace и запустите [проверку интеграции](.github/workflows/integration.yml). Идентификаторы коммитов хранятся в родительском репозитории. Относительные адреса в [.gitmodules](.gitmodules) сохраняют соседнее расположение каталогов.

Клонируйте репозиторий целиком. В архивы исходников GitHub содержимое субмодулей не входит.
