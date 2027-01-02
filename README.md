![Vistokrat workspace](docs/cover.svg)

# Build Vistokrat

**English** · [Русский](README.ru.md) &nbsp; / &nbsp; [Install](HOWTOINSTALL.md) · [Compatibility](ICD.md) · [Release notes](CHANGELOG.md)

One checkout brings together the Android client, the game engine and the room server. Each component keeps its own history and tags. For a game against bots you only need the [Android client and engine](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.md).

## Release candidate `v0.1.2`

In a complete local copy, run `python3 -B tools/check_versions.py` from the workspace root to check the component versions. Use Python 3.11 or later. Substitute `python` if that is your Python 3 command.

**Install +35 manually over +32.** Starting with +33, the app checks `status.json` on GitHub (so +33 can update to +35 in-app). You confirm installation. The public APK supports offline and Bluetooth play. For online play, build a separate APK with the lab’s public certificate and [upgrade the server first](HOWTOINSTALL.md).

| Component | Version | Responsibilities |
| --- | --- | --- |
| [Mobile](https://github.com/Vistokrat/mobile) | `v0.1.16+35` | Flutter table, lessons, Android adapters, Bluetooth and score sheets |
| [Engine](https://github.com/Vistokrat/engine) | [`v0.1.1+2`](https://github.com/Vistokrat/engine/releases/tag/v0.1.1%2B2) | Rust rules, scoring, opponents and saved games |
| [Server](https://github.com/Vistokrat/server) | `v0.3.0` | Go rooms, player sessions and the Docker integration |

Once the tags are available in the [workspace repository](https://github.com/Vistokrat/workspace), clone the full set with its submodules. Install Git and Bash. Set `PYTHON=python` for `check.sh` if needed.

```sh
git clone --branch v0.1.2 --recurse-submodules https://github.com/Vistokrat/workspace.git
cd workspace
bash check.sh
```

## Working on a feature

Change the component that owns the behaviour and keep its tests alongside the change. Update the interface contract in both languages when a caller must change. For a coordinated release, select tested component tags, update the three Git links in a single workspace commit and run [integration](.github/workflows/integration.yml). The parent stores the commit IDs. The relative URLs in [.gitmodules](.gitmodules) keep all three checkouts next to one another.

Start from a full clone. GitHub source archives do not include the submodule contents.

## License

Source code is licensed under the [GNU Affero General Public License v3.0](LICENSE) (`AGPL-3.0-only`). Third-party assets included in `mobile` keep their own licenses: `Manrope` and `Lora` fonts under `SIL OFL-1.1`, and `Kenney Casino Audio 1.1` sound effects under `CC0-1.0`.
