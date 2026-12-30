# Workspace releases

**English** · [Русский](CHANGELOG.ru.md)

## 0.1.1

- Pin Mobile 0.1.15+32, Engine 0.1.1+2 and Server 0.2.1 together. Keep the online engine identifier and game rules unchanged.
- Reject missing engine tags and malformed build numbers. Continue to accept previous tags without build numbers.
- Document the offline checkout, upgrade and rollback checks.

## 0.1.0

- Assemble Mobile 0.1.15+31, Engine 0.1.1 and Server 0.2.0 in a single recursive Git clone.
- Verify all three release tags, the shared engine selection and the generated Flutter bridge.
- Test the actual Dart client against the local Docker table, including a wrong CA and a rejected replay.
