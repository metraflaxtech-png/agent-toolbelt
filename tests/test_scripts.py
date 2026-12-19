import os
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from skilllib import render_cursor_rule
from validate_skills import main, validate


class ValidatorTests(unittest.TestCase):
    def test_valid_skill_and_stale_generated_rule(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "demo"
            folder.mkdir()
            description = "A fixture for validator tests"
            body = "# Demo\n"
            (folder / "SKILL.md").write_text(
                f"---\nname: demo\ndescription: {description}\n---\n\n{body}",
                encoding="utf-8",
            )
            rule = folder / "rule.mdc"
            rule.write_text(render_cursor_rule({"description": description}, body), encoding="utf-8")
            self.assertEqual(validate([folder]), [])
            rule.write_text("stale\n", encoding="utf-8")
            self.assertIn("rule.mdc is out of date", validate([folder])[0])
            self.assertEqual(validate([folder], check_rules=False), [])

    def test_invalid_utf8_rule_does_not_stop_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "demo"
            folder.mkdir()
            (folder / "SKILL.md").write_text(
                "---\nname: demo\ndescription: A fixture for validator tests\n---\n\n# Demo\n",
                encoding="utf-8",
            )
            (folder / "rule.mdc").write_bytes(b"\xff")
            other = Path(temp) / "other"
            other.mkdir()

            stderr = StringIO()
            with patch("validate_skills.skill_dirs", return_value=[folder, other]):
                with redirect_stderr(stderr):
                    self.assertEqual(main([]), 1)
            message = stderr.getvalue()
            self.assertIn("skills/demo: rule.mdc", message)
            self.assertIn("UTF-8", message)
            self.assertIn("skills/other: missing SKILL.md", message)
            self.assertNotIn("Traceback", message)

    def test_missing_skill_and_empty_repository(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertIn("missing SKILL.md", validate([Path(temp)])[0])
        self.assertEqual(validate([]), ["no skills found in skills/"])

    def test_unreadable_skill_md_does_not_stop_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            unreadable = Path(temp) / "broken"
            unreadable.mkdir()
            skill_file = unreadable / "SKILL.md"
            skill_file.write_text("---\nname: broken\ndescription: A fixture for unreadable tests\n---\n\n# Broken\n", encoding="utf-8")
            other = Path(temp) / "other"
            other.mkdir()

            original_read_text = Path.read_text

            def flaky_read_text(path_self, *args, **kwargs):
                if path_self == skill_file:
                    raise OSError("permission denied")
                return original_read_text(path_self, *args, **kwargs)

            stderr = StringIO()
            with patch("validate_skills.skill_dirs", return_value=[unreadable, other]):
                with patch.object(Path, "read_text", flaky_read_text):
                    with redirect_stderr(stderr):
                        self.assertEqual(main([]), 1)
            message = stderr.getvalue()
            self.assertIn("skills/broken: SKILL.md", message)
            self.assertIn("permission denied", message)
            self.assertIn("skills/other: missing SKILL.md", message)
            self.assertNotIn("Traceback", message)


@unittest.skipUnless(os.name == "posix", "installer requires Bash")
class InstallerTests(unittest.TestCase):
    def test_reinstall_preserves_existing_files(self):
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / ".claude" / "skills" / "code-review"
            skill.mkdir(parents=True)
            note = skill / "note.txt"
            note.write_text("keep me\n")
            subprocess.run(
                ["bash", str(ROOT / "scripts" / "install.sh"), "claude", "--project", "code-review"],
                cwd=temp, check=True, capture_output=True,
            )
            self.assertEqual(note.read_text(), "keep me\n")
            self.assertEqual((skill / "SKILL.md").read_bytes(),
                             (ROOT / "skills" / "code-review" / "SKILL.md").read_bytes())

    def test_invalid_skill_leaves_project_unmodified(self):
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(
                ["bash", str(ROOT / "scripts" / "install.sh"), "cursor", "code-review", "Unknown"],
                cwd=temp, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("unknown skill", result.stderr)
            self.assertFalse((Path(temp) / ".cursor").exists())

    def test_project_install_does_not_follow_destination_symlink(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "project"
            project.mkdir()
            elsewhere = Path(temp) / "elsewhere"
            elsewhere.mkdir()
            (project / ".cursor").symlink_to(elsewhere, target_is_directory=True)
            result = subprocess.run(
                ["bash", str(ROOT / "scripts" / "install.sh"), "cursor", "code-review"],
                cwd=project, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 1)
            self.assertEqual(list(elsewhere.iterdir()), [])
