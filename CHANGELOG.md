# Workspace releases

**English** · [Русский](CHANGELOG.ru.md)

## 0.1.2 — release candidate

- Pair Mobile `0.1.16+35` with Server `0.3.0`. Keep Engine `0.1.1+2`, protocol 2 and rules edition 1 unchanged.
- [Upgrade from +32](HOWTOINSTALL.md) manually. Starting with +33, the app checks `status.json` on GitHub (so +33 can update to +35 in-app). The public APK can offer installation. The lab build only checks status.
- Server `0.3.0` accepts `0.1.15` clients for play. Friends, chat and filling vacant private seats with bots require the new lab client. Restarting the server clears rooms and messages.
- [Check version declarations](tools/check_versions.py) before tags exist. Once tagged, use `bash check.sh` to check submodule commits and the Flutter bridge as well.

## 0.1.1

- Pin Mobile 0.1.15+32, Engine 0.1.1+2 and Server 0.2.1 together. Keep the online engine identifier and game rules unchanged.
- Reject missing engine tags and malformed build numbers. Continue to accept previous tags without build numbers.
- Document the offline checkout, upgrade and rollback checks.

## 0.1.0

- Assemble Mobile 0.1.15+31, Engine 0.1.1 and Server 0.2.0 in a single recursive Git clone.
- Verify all three release tags, the shared engine selection and the generated Flutter bridge.
- Test the actual Dart client against the local Docker table, including a wrong CA and a rejected replay.
