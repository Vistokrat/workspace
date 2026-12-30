# Workspace interface contract

**English** · [Русский](ICD.ru.md)

The workspace provides a directory layout and a revision contract. It has no network API.

| Producer | Consumer | Contract |
| --- | --- | --- |
| [Engine](https://github.com/Vistokrat/engine/blob/main/ICD.md) | [Mobile](https://github.com/Vistokrat/mobile/blob/main/ICD.md) | The package, Rust bridge generator and generated Dart content hash must agree. |
| Engine | [Server](https://github.com/Vistokrat/server/blob/main/ICD.md) | The room executable and the server agree on the engine build and rules edition. |
| Server | Mobile | HTTPS on loopback port 18655 with a pinned public root, version checks on admission and recovery. |

In workspace `v0.1.1` both consumers pin engine `v0.1.1+2`. An optional `+` suffix must be a positive build number without a leading zero. For HTTPS admission this build retains identifier `0.1.1`, protocol 2 and rules edition 1. Checkout verification still requires the complete tag including its build number and the exact commit.

## Source checkout

The workspace commit selects three Git objects of mode `160000`. The client and server both select the Rust tag in `engine.rev`. Each tag must resolve to the commit selected by the parent for that component. Use a full clone including tags. Run `bash check.sh` before local edits. It rejects modified or untracked non-ignored component files. Ignored build outputs are outside this check, so run release builds in a fresh directory.

The exact checkout requirement concerns reproducible builds. The runtime compatibility policy is defined separately in the [server contract](https://github.com/Vistokrat/server/blob/main/ICD.md).
