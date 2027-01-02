"""Run the public CLI against deliberately small, independent source fixtures."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECK = Path(__file__).resolve().parents[1] / "tools" / "check_versions.py"
DART = "mobile/lib/online_version.dart"
GO = "server/cmd/table/compatibility.go"
FILES = {
    "mobile/pubspec.yaml": "name: preferans\nversion: 0.1.16+35\n",
    "server/VERSION": "0.3.0\n",
    "mobile/engine.rev": "v0.1.1+2\n",
    "server/engine.rev": "v0.1.1+2\n",
    "engine/Cargo.toml": '[package]\nname = "preferans_engine"\nversion = "0.1.1+2"\n',
    "engine/Cargo.lock": ('version = 4\n[[package]]\nname = "preferans_engine"\n'
                          'version = "0.1.1+2"\n'),
    "engine/src/model.rs": "pub const ONLINE_RULES_VERSION: u32 = 1;\n",
    "engine/src/service.rs": "const VERSION: i64 = 1;\n",
    "mobile/lib/nearby.dart": "const _clubVersion=3;\n",
    "mobile/lib/platform/online_store.dart": "const ownerStoreVersion = 1;\n",
    "mobile/lib/config/game_config.dart": "const gameConfigVersion = 1;\n",
    "server/cmd/table/contacts.go": "const contactsVersion = 1\n",
    DART: """const onlineProtocol = 2;
const supportedServer = '0.3.0';
const friendsVersion = 1;
const chatVersion = 1;
const fillVersion = 1;
String get _wireEngine => engine == '0.1.1+2' ? '0.1.1' : engine;
""",
    GO: """const (
    appVersion      = "0.1.16"
    previousApp     = "0.1.15"
    onlineEngine    = "0.1.1"
    protocolVersion = "2"
    defaultRules    = 1
    friendsVersion  = "1"
    chatVersion     = "1"
    fillVersion     = "1"
)
""",
}


class VersionContractTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tree = Path(tmp.name) / "workspace check"
        for path, data in FILES.items():
            dest = self.tree / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(data, encoding="utf-8")

    def check(self):
        return subprocess.run(
            [sys.executable, "-B", str(CHECK), "--root", str(self.tree)],
            cwd=self.tree, capture_output=True, text=True, timeout=15,
        )

    def reject(self, path, broken):
        dest = self.tree / path
        dest.write_text(broken, encoding="utf-8")
        try:
            result = self.check()
            with self.assertRaises(subprocess.CalledProcessError) as failure:
                result.check_returncode()
            self.assertEqual(failure.exception.returncode, 1, result)
            self.assertEqual(result.stdout, "")
            self.assertIn(path, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            self.assertNotIn("do-not-log", result.stderr)
            self.assertEqual(dest.read_text(encoding="utf-8"), broken)
        finally:
            dest.write_text(FILES[path], encoding="utf-8")

    def test_exact_matrix(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0.1.16+35", result.stdout)

    def test_each_endpoint_and_format_rejects_drift(self):
        for path, needle in (
            ("mobile/pubspec.yaml", "+35"),
            ("server/VERSION", "0.3.0"),
            ("server/engine.rev", "+2"),
            ("mobile/engine.rev", "+2"),
            ("engine/Cargo.toml", "+2"),
            ("engine/Cargo.lock", "+2"),
            ("engine/src/model.rs", "1;"),
            ("engine/src/service.rs", "1;"),
            ("mobile/lib/nearby.dart", "3;"),
            ("mobile/lib/platform/online_store.dart", "1;"),
            ("mobile/lib/config/game_config.dart", "1;"),
            ("server/cmd/table/contacts.go", "1"),
            (DART, "'0.1.1'"),
            (DART, "+2"),
            (DART, "'0.3.0'"),
            (DART, "onlineProtocol = 2"),
            (GO, '"0.1.16"'),
            (GO, '"0.1.15"'),
            (GO, '"0.1.1"'),
            (GO, '"2"'),
            (GO, "defaultRules    = 1"),
        ):
            with self.subTest(path=path, needle=needle):
                self.assertIn(needle, FILES[path])
                changed = re.sub(r"\d", "9", needle)
                self.reject(path, FILES[path].replace(needle, changed))

    def test_each_feature_is_checked_on_both_sides(self):
        for feature in ("friendsVersion", "chatVersion", "fillVersion"):
            for path in (GO, DART):
                with self.subTest(feature=feature, path=path):
                    changed = "".join(line.replace("1", "2") if feature in line else line
                                      for line in FILES[path].splitlines(keepends=True))
                    self.reject(path, changed)

    def test_ambiguous_malformed_and_missing_input(self):
        self.reject("mobile/pubspec.yaml", FILES["mobile/pubspec.yaml"] + "version: do-not-log\n")
        self.reject("server/VERSION", "0.3.0\n0.3.0\n")
        self.reject("engine/Cargo.toml", "[package\n")
        self.reject(DART, FILES[DART] + "const chatVersion = 1;\n")
        self.reject(GO, FILES[GO].replace("previousApp", "// previousApp"))
        (self.tree / GO).write_bytes(b"\xff")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn(GO, result.stderr)
        (self.tree / GO).unlink()
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn(GO, result.stderr)
