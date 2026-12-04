import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import install


class InstallerTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.home = Path(temporary.name)
        self.settings = self.home / "custom-codex"
        self.skills = self.home / ".agents" / "skills"
        self.settings.mkdir()

    def run_installer(self):
        return subprocess.run(
            [sys.executable, install.__file__],
            env={**os.environ, "HOME": str(self.home), "CODEX_HOME": str(self.settings)},
            capture_output=True,
            text=True,
        )

    def assert_install_succeeds(self):
        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_installs_exact_files_and_updates_managed_block(self):
        override = self.settings / "AGENTS.override.md"
        override.write_bytes(b" \r\n")
        regular = self.settings / "AGENTS.md"
        original = b"# Existing instructions\r\nKeep this"
        regular.write_bytes(original)
        self.assert_install_succeeds()
        installed = regular.read_bytes()
        self.assertTrue(installed.startswith(original))
        self.assertEqual(override.read_bytes(), b" \r\n")
        self.assertIn(b"every new or resumed session", installed)
        moah_link = self.skills / "moah" / "SKILL.md"
        handover = install.instruction_body("handover").replace(
            "(../moah/SKILL.md)", f"(<{moah_link.as_posix()}>)"
        )
        self.assertIn(handover.encode(), installed)
        self.assertIn(install.instruction_body("agents").replace(
            "(references/session-transfer.md)",
            f"(<{self.skills / 'agents' / 'references' / 'session-transfer.md'}>)",
        ).encode(), installed)
        for name in install.SKILLS:
            self.assertEqual(install.skill_files(self.skills / name), install.skill_files(install.SOURCE / name))
        self.assert_install_succeeds()
        self.assertEqual(regular.read_bytes(), installed)
        regular.write_bytes(original + b"\n\n" + install.BEGIN + b"\nStale\n" + install.END + b"\r\nKeep after\r\n")
        self.assert_install_succeeds()
        self.assertEqual(regular.read_bytes(), installed + b"Keep after\r\n")

    def test_uses_nonempty_override(self):
        override = self.settings / "AGENTS.override.md"
        override.write_bytes(b"Existing override\n")
        regular = self.settings / "AGENTS.md"
        regular.write_bytes(b"Existing fallback\n")
        self.assert_install_succeeds()
        self.assertTrue(override.read_bytes().startswith(b"Existing override\n\n" + install.BEGIN))
        self.assertEqual(regular.read_bytes(), b"Existing fallback\n")

    def test_refuses_conflicting_skill_without_writing_other_files(self):
        custom = self.skills / "handover" / "SKILL.md"
        custom.parent.mkdir(parents=True)
        custom.write_bytes(b"Custom skill")
        result = self.run_installer()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Skill destination differs", result.stderr)
        self.assertEqual(custom.read_bytes(), b"Custom skill")
        self.assertFalse((self.skills / "agents").exists())
        self.assertFalse((self.settings / "AGENTS.md").exists())

    def test_refuses_malformed_markers(self):
        regular = self.settings / "AGENTS.md"
        regular.write_bytes(install.BEGIN + b"\n")
        result = self.run_installer()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("malformed or duplicate", result.stderr)
        self.assertEqual(regular.read_bytes(), install.BEGIN + b"\n")
        self.assertFalse(self.skills.exists())


if __name__ == "__main__":
    unittest.main()
