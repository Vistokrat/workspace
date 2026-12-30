"""Exercise the same Bash entry point as CI in disposable local clones."""
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class CheckoutTests(unittest.TestCase):
    def setUp(self):
        area = tempfile.TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.root = Path(area.name) / "kit"
        self.env = dict(os.environ, GIT_ALLOW_PROTOCOL="file", PYTHON=sys.executable)
        self.bash = os.environ.get("GIT_BASH") or shutil.which("bash")
        self.assertIsNotNone(self.bash, "Bash is required")
        self.copy_repo(ROOT, self.root)
        self.copy_repo(ROOT / "engine", self.root / "engine")
        self.copy_repo(ROOT / "mobile", self.root / "mobile")
        self.copy_repo(ROOT / "server", self.root / "server")
        good = self.check()
        self.assertEqual(good.returncode, 0, good.stdout)
        self.assertIn("Verified engine", good.stdout)

    def copy_repo(self, source, destination):
        # A PR checkout has no branch. Keep Git advice out of unittest's result line.
        subprocess.run(["git", "-c", "advice.detachedHead=false",
                        "clone", "--quiet", "--no-hardlinks",
                        str(source), str(destination)], check=True, env=self.env)

    def check(self):
        return subprocess.run([self.bash, "check.sh"], cwd=self.root, env=self.env,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    def rejected(self, reason):
        result = self.check()
        with self.assertRaises(subprocess.CalledProcessError, msg=result.stdout) as failure:
            result.check_returncode()
        self.assertEqual(failure.exception.returncode, 1, result.stdout)
        self.assertIn(reason, result.stdout)
        self.assertNotIn("Verified engine", result.stdout)

    def test_differing_pins(self):
        (self.root / "server/engine.rev").write_text("v9.9.9\n", encoding="ascii")
        self.rejected("Different engine pins")

    def test_invalid_engine_build_number(self):
        (self.root / "mobile/engine.rev").write_bytes(b"v0.1.1+02\n")
        (self.root / "server/engine.rev").write_bytes(b"v0.1.1+02\n")
        self.rejected("Invalid engine tag")

    def test_missing_engine_rebuild(self):
        (self.root / "mobile/engine.rev").write_bytes(b"v9.9.9+42\n")
        (self.root / "server/engine.rev").write_bytes(b"v9.9.9+42\n")
        self.rejected("Missing engine tag")

    def test_untracked_build_input(self):
        (self.root / "server/cmd/table/extra.go").write_text("package main\n", encoding="ascii")
        self.rejected("Modified server sources")

    def test_dirty_engine(self):
        with (self.root / "engine/Cargo.toml").open("a", encoding="utf-8") as manifest:
            manifest.write("\n# local edit\n")
        self.rejected("Modified engine sources")

    def remove_fixture_mobile_tag(self):
        repo = self.root / "mobile"
        manifest = (repo / "pubspec.yaml").read_text(encoding="utf-8")
        version, = re.findall(r"^version: (\d+\.\d+\.\d+\+\d+)$", manifest, re.M)
        tag = "v" + version
        subprocess.run(["git", "tag", "-d", tag], cwd=repo, check=True,
                       env=self.env, stdout=subprocess.PIPE)
        return tag

    def test_missing_mobile_tag(self):
        self.remove_fixture_mobile_tag()
        self.rejected("Missing mobile tag")

    def test_moved_mobile_tag(self):
        repo = self.root / "mobile"
        tag = self.remove_fixture_mobile_tag()
        identity = dict(self.env, GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                        GIT_AUTHOR_EMAIL="test@example.invalid", GIT_COMMITTER_EMAIL="test@example.invalid")
        other = subprocess.check_output(
            ["git", "commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "Unrelated test revision"],
            cwd=repo, text=True, env=identity).strip()
        subprocess.run(["git", "tag", tag, other], cwd=repo, check=True, env=self.env)
        self.rejected("Mobile tag and submodule differ")

    def test_missing_server_tag(self):
        repo = self.root / "server"
        tag = "v" + (repo / "VERSION").read_text(encoding="ascii").strip()
        subprocess.run(["git", "tag", "-d", tag], cwd=repo, check=True,
                       env=self.env, stdout=subprocess.PIPE)
        self.rejected("Missing server tag")


if __name__ == "__main__":
    unittest.main()
