"""Check the local Vistokrat version matrix with Python 3.11+.

This is a read-only check of declarations before tags exist. It neither replaces
check.sh (published submodule commits and tags) nor tests protocol negotiation.
No project code is imported or executed.
"""

import argparse
import re
import sys
import tomllib
from pathlib import Path


# Reviewed release targets. Wire identifiers and stored formats have independent
# lifetimes, even where their values happen to coincide today.
APP = "0.1.16+35"
PREVIOUS_APP = "0.1.15"
SERVER = "0.3.0"
ENGINE = "0.1.1+2"
WIRE_ENGINE = "0.1.1"
PROTOCOL = "2"
RULES = "1"
FEATURES = {"friendsVersion": "1", "chatVersion": "1", "fillVersion": "1"}

DART = "mobile/lib/online_version.dart"
GO = "server/cmd/table/compatibility.go"
PINS = {
    "server/VERSION": SERVER,
    "mobile/engine.rev": "v" + ENGINE,
    "server/engine.rev": "v" + ENGINE,
}
DART_CONSTANTS = {
    DART: {"onlineProtocol": PROTOCOL, "supportedServer": repr(SERVER), **FEATURES},
    "mobile/lib/config/game_config.dart": {"gameConfigVersion": "1"},
    "mobile/lib/platform/online_store.dart": {"ownerStoreVersion": "1"},
    "mobile/lib/nearby.dart": {"_clubVersion": "3"},
}
GO_CONSTANTS = {
    GO: {
        "appVersion": f'"{APP.partition("+")[0]}"',
        "previousApp": f'"{PREVIOUS_APP}"',
        "onlineEngine": f'"{WIRE_ENGINE}"',
        "protocolVersion": f'"{PROTOCOL}"',
        "defaultRules": RULES,
        **{key: f'"{value}"' for key, value in FEATURES.items()},
    },
    "server/cmd/table/contacts.go": {"contactsVersion": "1"},
}


def check(root: Path) -> list[str]:
    errors = []
    sources = {}

    def read(path):
        if path not in sources:
            try:
                sources[path] = (root / path).read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                errors.append(f"{path}: missing or unreadable")
                sources[path] = ""
        return sources[path]

    def expect(path, key, pattern, expected):
        # Match every declaration, including incorrect and duplicate values.
        # Fail closed on changes to the supported single-line source layout.
        if re.findall(pattern, read(path), re.MULTILINE) != [expected]:
            errors.append(f"{path}: expected one {key} with value {expected}")

    for path, target in PINS.items():
        if read(path) not in (target, target + "\n"):
            errors.append(f"{path}: expected {target}")

    expect("mobile/pubspec.yaml", "version", r"^version[ \t]*:[ \t]*(.*)$", APP)
    for path in ("engine/Cargo.toml", "engine/Cargo.lock"):
        try:
            packages = tomllib.loads(read(path))["package"]
            if path.endswith(".toml"):
                packages = [packages]
            versions = [item["version"] for item in packages
                        if item["name"] == "preferans_engine"]
        except (tomllib.TOMLDecodeError, KeyError, TypeError):
            versions = []
        if versions != [ENGINE]:
            errors.append(f"{path}: expected one preferans_engine {ENGINE}")

    for path, fields in DART_CONSTANTS.items():
        for key, value in fields.items():
            expect(path, key, rf"^[ \t]*const[ \t]+{key}[ \t]*=[ \t]*(.*?);[ \t]*$", value)

    for path, fields in GO_CONSTANTS.items():
        for key, value in fields.items():
            expect(path, key, rf"^[ \t]*(?:const[ \t]+)?{key}[ \t]*=[ \t]*(.*?)[ \t]*$", value)

    expect(DART, "_wireEngine", r"^[ \t]*String get _wireEngine => (.*);[ \t]*$",
           f"engine == '{ENGINE}' ? '{WIRE_ENGINE}' : engine")
    expect("engine/src/model.rs", "ONLINE_RULES_VERSION",
           r"^pub const ONLINE_RULES_VERSION: u32 = (.*);$", RULES)
    expect("engine/src/service.rs", "SQLite game snapshot",
           r"^const VERSION: i64 = (.*);$", "1")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Directory containing mobile, server and engine")
    errors = check(parser.parse_args().root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Version declarations match: mobile {APP}, server {SERVER}, "
          f"engine {ENGINE} (wire {WIRE_ENGINE}), protocol {PROTOCOL}, rules {RULES}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
