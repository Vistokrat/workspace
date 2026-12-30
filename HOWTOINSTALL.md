# Local setup

**English** · [Русский](HOWTOINSTALL.ru.md)

Follow the [clone instructions](README.md) first. Use Bash at the root of the workspace. On Windows, use Git Bash. For an existing checkout, save any edits first and update to the exact component commits.

```sh
git fetch origin --tags
git switch --detach v0.1.1
git submodule sync --recursive
git submodule update --init --recursive
git submodule foreach 'git fetch origin --tags'
bash check.sh
```

## Run one component

- [Engine](https://github.com/Vistokrat/engine/blob/main/HOWTOINSTALL.md) with Rust and Cargo — `cd engine && cargo run --locked --example vistokrat`.
- [Mobile](https://github.com/Vistokrat/mobile/blob/main/HOWTOINSTALL.md) with Flutter, Android SDK and Rust — `python3 mobile/tool/build_local.py --local-test`. The two test APKs appear in `mobile/build/local-apks`. They are for offline and Bluetooth play. Online play needs the server’s public certificate.
- [Room server](https://github.com/Vistokrat/server/blob/main/LINUX.md) with Linux containers, Docker Compose, Dart and Python — run the following in a fresh test project with port 18655 free. The local game test creates synthetic seats.

```sh
docker compose -p vistokrat-ci -f server/compose.yaml build table
docker compose -p vistokrat-ci -f server/compose.yaml up -d --no-build --pull never --wait --wait-timeout 90
python3 -B server/lab_check.py --project vistokrat-ci --dart
docker compose -p vistokrat-ci -f server/compose.yaml down
```

Even if a test fails, run the final command to stop the stack. It retains named volumes. Use a new project name consistently for an isolated rerun. Keep the port on loopback.

## Use the offline release

Download the four `.bundle` files, `versions.json`, `RELEASE.md` and `SHA256SUMS` from [v0.1.1](https://github.com/Vistokrat/workspace/releases/tag/v0.1.1) into a new directory. Check all files before cloning. The bundles include Git history and the release tags. Building still needs the SDKs and any uncached dependencies.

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

The offline checkouts use local bundle files as their remotes. Use a separate [recursive GitHub clone](README.md) to follow future updates. For development, create a working branch in the component you plan to edit.

## Roll back a checkout

Keep the current directory and open the previous release separately.

```sh
git clone --branch v0.1.0 --recurse-submodules https://github.com/Vistokrat/workspace.git vistokrat-previous
cd vistokrat-previous
bash check.sh
```

The previous set contains Mobile 0.1.15+31, Engine 0.1.1 and Server 0.2.0. Finish active rooms before replacing the server. An Android downgrade can be blocked even with the same signer. Test the previous client on a separate emulator and keep the installed copy with its games.
