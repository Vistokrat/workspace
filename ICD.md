# Workspace interface contract

**English** · [Русский](ICD.ru.md)

The workspace provides a directory layout and a revision contract. It has no network API.

| Producer | Consumer | Contract |
| --- | --- | --- |
| [Engine](https://github.com/Vistokrat/engine/blob/main/ICD.md) | [Mobile](https://github.com/Vistokrat/mobile/blob/main/ICD.md) | The package, Rust bridge generator and generated Dart content hash must agree. |
| Engine | [Server](https://github.com/Vistokrat/server/blob/main/ICD.md) | The room executable and the server agree on the engine build and rules edition. |
| Server | Mobile | HTTPS on loopback port 18655 with a pinned public root, version checks on admission and recovery. |

In workspace `v0.1.2` both consumers pin engine `v0.1.1+2`. An optional `+` suffix must be a positive build number without a leading zero. For HTTPS admission this build retains identifier `0.1.1`, protocol 2 and rules edition 1. Checkout verification still requires the complete tag including its build number and the exact commit.

## Online compatibility

Server `0.3.0` accepts lab clients `0.1.16+33` and `0.1.15+32` for play. Server `0.2.1` rejects `0.1.16`. Friends, chat and filling vacant seats with bots (`/v2/fill`) require `0.1.16`. Each feature uses version `1`.

Before each operation, including recovery, client `0.1.16` sends an anonymous `POST /v2/status`. It checks the server release, engine build, protocol, rules and required features before sending credentials or message text. The client sends `X-Vistokrat-App: 0.1.16` and `X-Vistokrat-Engine: 0.1.1`. The server returns the full `0.1.1+2` in `X-Vistokrat-Engine-Build`. An unsupported protocol returns HTTP 426.

## Android updates

Separately, the app checks [status.json](https://github.com/Vistokrat/mobile/releases/latest/download/status.json) in the latest mobile release on GitHub. Schema `1` identifies the offered version with `latest` and `build`. A true `maintenance` flag or an installed build below `minimum` blocks online entry. Offline and Bluetooth play remain available. The `apks` entries for `arm64-v8a` and `x86_64` each require `sha256`, `bytes` and `versionCode`.

The lab build checks status only. After the user agrees to download, the public APK checks size, SHA-256, package, signer, architecture and version before opening Android’s installer. [Upgrading from +32](HOWTOINSTALL.md) is manual.

## Source checkout

The [version declaration check](tools/check_versions.py) covers neither Git tags nor network negotiation. The workspace commit selects three Git objects of mode `160000`. The client and server both select the Rust tag in `engine.rev`. Each tag must resolve to the commit selected by the parent for that component. Use a full clone including tags. Run `bash check.sh` before local edits. It rejects modified or untracked non-ignored component files. Ignored build outputs are outside this check, so run release builds in a fresh directory.

The exact checkout requirement concerns reproducible builds. The runtime compatibility policy is defined separately in the [server contract](https://github.com/Vistokrat/server/blob/main/ICD.md).
