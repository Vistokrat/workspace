# Local setup

**English** · [Русский](HOWTOINSTALL.ru.md)

## Check workspace `v0.1.2`

Use Bash at the workspace root, or Git Bash on Windows. For the local candidate, run `python3 -B tools/check_versions.py` in a complete copy with all three components. This checks version declarations. Verifying tags and commits requires a full Git clone.

Once the tags are available, [clone the workspace](README.md) or update an existing checkout as follows. Save edits in the workspace and its submodules first.

```sh
git fetch origin --tags
git switch --detach v0.1.2
git submodule sync --recursive
git submodule update --init --recursive
git submodule foreach 'git fetch origin --tags'
bash check.sh
```

## Upgrade from +32 to +35

Build +32 has no in-app updater (build +33 can update to +35 in-app). Once `v0.1.16+35` appears in the [mobile releases](https://github.com/Vistokrat/mobile/releases), install the public APK manually over +32.

1. Match the installed architecture, `arm64-v8a` or `x86_64`. Verify the file’s SHA-256 against `SHA256SUMS` and the signing certificate against the installed app.
2. Open the APK and confirm installation in Android. If Android refuses the update, keep the installed game and its data. Use a separate device to test a different signer.
3. Check the version in the profile. From +33, the app checks [status.json](https://github.com/Vistokrat/mobile/releases/latest/download/status.json) at startup and via **Profile & stats → Check for updates**. You choose whether to download and confirm installation in Android. Offline and Bluetooth play remain available if the check fails.

## Upgrade the lab

The public APK has no game server configured. Online play requires a separate build with the lab’s public root certificate. This build checks update status only.

1. Finish active games and wait for results to reach the profiles. Stopping the server clears rooms and messages. The server sees message text and keeps it in memory for up to 24 hours.
2. Stop the server and back up the entire private `TABLE_DATA` directory. Keep the Compose project name and the `identity` volume. Avoid `down -v`, which removes volumes.
3. Start Server `0.3.0` first. The old server `0.2.1` rejects client `0.1.16`. Check `table version`, then join with lab builds `0.1.15+32` and `0.1.16+35`. Verify the existing profile. Friends, chat and filling seats with bots require the new client. See `server/HOWTOINSTALL.md` in this checkout.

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

Once `v0.1.2` is available in [workspace releases](https://github.com/Vistokrat/workspace/releases), save the four `.bundle` files, `versions.json`, `RELEASE.md` and `SHA256SUMS` in a new directory. Check all files before cloning. The bundles include Git history and the release tags. Building still needs the SDKs and any uncached dependencies.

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

The offline checkouts use local bundle files as their remotes. Use a separate [recursive GitHub clone](README.md) to follow future updates. For development, create a working branch in the component you plan to edit.

## Roll back a checkout

Keep the current directory and open the previous release separately.

```sh
git clone --branch v0.1.1 --recurse-submodules https://github.com/Vistokrat/workspace.git vistokrat-previous
cd vistokrat-previous
bash check.sh
```

Workspace `v0.1.1` contains Mobile `0.1.15+32`, Engine `0.1.1+2` and Server `0.2.1`. Finish games, stop the new server and preserve its data separately. Start the previous set with a copy of the pre-upgrade backup and the matching certificate. Later changes are absent from this snapshot. Android can block a downgrade even with the same signer. Test +32 on a separate emulator and keep the installed game and its saves.
