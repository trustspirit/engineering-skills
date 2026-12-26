"""Offline smoke checks for copied skills and user installations. Standard library only."""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ("sw-eng", "be-eng", "fe-eng")


def check_graph(directory):
    pending = [directory / "sw-eng" / "SKILL.md"]
    seen = set()
    while pending:
        source = pending.pop().resolve(strict=True)
        if source in seen:
            continue
        seen.add(source)
        for link in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
            if link.startswith("https://"):
                continue
            path, _, anchor = link.partition("#")
            if Path(path).is_absolute():
                raise AssertionError(f"Nonportable link in {source}: {link}")
            target = (source.parent / path).resolve(strict=True) if path else source
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                if anchor not in {h.lower().replace(" ", "-") for h in headings}:
                    raise AssertionError(f"Missing heading in {target}: {anchor}")
            pending.append(target)
    expected = {p.resolve() for name in SKILLS for p in (directory / name).rglob("*.md")}
    if expected != seen:
        raise AssertionError(f"Unreachable or external files: {expected ^ seen}")


class Portability(unittest.TestCase):
    def test_project_copy(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "project with spaces" / ".agents" / "skills"
            for name in SKILLS:
                shutil.copytree(ROOT / name, directory / name)
            check_graph(directory)

    @unittest.skipUnless(os.name == "posix", "The shell installer targets macOS and Linux")
    def test_user_installation(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "temporary home"
            claude, codex = home / "custom claude", home / "custom codex"
            env = dict(os.environ, HOME=str(home), CLAUDE_CONFIG_DIR=str(claude),
                       CODEX_HOME=str(codex))
            files = [claude / "CLAUDE.md", codex / "AGENTS.override.md"]
            for path in files:
                path.parent.mkdir(parents=True)
                path.write_text("Existing instructions.", encoding="utf-8")

            def install(*args):
                subprocess.run(["sh", str(ROOT / "install.sh"), *args], cwd=tmp,
                               env=env, check=True, stdout=subprocess.PIPE)

            install("--skills-only")
            for path in files:
                self.assertEqual(path.read_text(), "Existing instructions.")
            install()
            first = [path.read_bytes() for path in files]
            install()
            self.assertEqual(first, [path.read_bytes() for path in files])
            for content in first:
                self.assertTrue(content.startswith(b"Existing instructions."))
                self.assertEqual(content.count(b"<!-- engineering-skills:start -->"), 1)
            for directory in (home / ".agents" / "skills", claude / "skills"):
                for name in SKILLS:
                    self.assertTrue((directory / name).samefile(ROOT / name))
                check_graph(directory)


if __name__ == "__main__":
    unittest.main(verbosity=2)
