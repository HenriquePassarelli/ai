"""Behavioral checks for the bundled validator."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parents[1] / "validate_skill.py"


class ValidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.skill = Path(self.temp.name) / "example-skill"
        self.skill.mkdir()

    def check(self, text):
        (self.skill / "SKILL.md").write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, "-I", str(VALIDATOR), str(self.skill)], capture_output=True, text=True)

    def test_minimal_and_extended_shapes(self):
        text = "---\nname: example-skill\ndescription: Explain when to use it.\n---\nInstructions.\n"
        self.assertEqual(self.check(text).returncode, 0)
        for folder in ("references", "scripts", "assets", "agents"):
            (self.skill / folder).mkdir()
        (self.skill / "agents" / "openai.yaml").write_text("interface: {}\n")
        result = self.check(text)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Codex-specific", result.stdout)

    def test_rejects_invalid_name_and_empty_description(self):
        result = self.check("---\nname: wrong--name\ndescription: ''\n---\nInstructions.\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("name must match", result.stderr)
        self.assertIn("description must be", result.stderr)

    def test_rejects_duplicate_keys_and_nonstring_metadata(self):
        self.assertEqual(self.check("---\nname: example-skill\nname: example-skill\ndescription: x\n---\nDo.\n").returncode, 1)
        result = self.check("---\nname: example-skill\ndescription: x\nmetadata:\n  count: 1\n---\nDo.\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("metadata must", result.stderr)

    def test_warns_about_extension(self):
        result = self.check("---\nname: example-skill\ndescription: x\ncontext: fork\n---\nDo.\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("nonstandard frontmatter field", result.stdout)

    def test_missing_manifest(self):
        result = subprocess.run([sys.executable, "-I", str(VALIDATOR), str(self.skill)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)


if __name__ == "__main__":
    unittest.main()
