![Vistokrat workspace](docs/cover.svg)

# Build Vistokrat

**English** · [Русский](README.ru.md) &nbsp; / &nbsp; [Install](HOWTOINSTALL.md) · [Compatibility](ICD.md) · [Release notes](CHANGELOG.md)

One checkout brings together the Android client, the game engine and the room server. Each component keeps its own history and tags. For a game against bots you only need the [Android client and engine](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.md).

[Release v0.1.1](https://github.com/Vistokrat/workspace/releases/tag/v0.1.1) · [Android APKs](https://github.com/Vistokrat/mobile/releases/tag/v0.1.15%2B32)

```sh
git clone --branch v0.1.1 --recurse-submodules https://github.com/Vistokrat/workspace.git
cd workspace
bash check.sh
```

Check a fresh clone before building. Use Git, Bash and Python 3.11 or later. Set `PYTHON=python` if that is the Python 3 command on your system.

| Component | Version | Responsibilities |
| --- | --- | --- |
| [Mobile](https://github.com/Vistokrat/mobile) | [`v0.1.15+32`](https://github.com/Vistokrat/mobile/releases/tag/v0.1.15%2B32) | Flutter table, lessons, Android adapters, Bluetooth and score sheets |
| [Engine](https://github.com/Vistokrat/engine) | [`v0.1.1+2`](https://github.com/Vistokrat/engine/releases/tag/v0.1.1%2B2) | Rust rules, scoring, opponents and saved games |
| [Server](https://github.com/Vistokrat/server) | [`v0.2.1`](https://github.com/Vistokrat/server/releases/tag/v0.2.1) | Go rooms, player sessions and the Docker integration |

## Working on a feature

Change the component that owns the behaviour and keep its tests alongside the change. Update the interface contract in both languages when a caller must change. For a coordinated release, select tested component tags, update the three Git links in a single workspace commit and run [integration](.github/workflows/integration.yml). The parent stores the commit IDs. The relative URLs in [.gitmodules](.gitmodules) keep all three checkouts next to one another.

Start from a full clone. GitHub source archives do not include the submodule contents.
