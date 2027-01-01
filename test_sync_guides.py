import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from sync_guides import sync


class GuideSync(unittest.TestCase):
    def test_public_lifecycle(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True)

            git("init", "-q")
            config = root / ".pages.yml"
            config.write_text('{"content":[]}')
            docs = root / "docs/vehicles-and-tools"
            new = docs / "seeders/row-spacing.md"
            for file in (new, root / "References/example.md", docs / "private/notes.md",
                         docs / "draft.md", root / "docs/unlisted.md"):
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text("# Row Spacing")
            git("add", "docs", "References")
            (docs / "untracked.md").write_text("# Untracked")
            result = sync(root)
            self.assertEqual(json.dumps(result).count('"path"'), 1)
            guide = result["content"][0]["items"][0]["items"][0]
            self.assertEqual(guide["name"], "vehicles-and-tools-seeders-row-spacing")
            self.assertEqual(guide["label"], "Row Spacing")
            config.write_text(json.dumps(result))
            self.assertEqual(sync(root), result)
            git("mv", "docs/vehicles-and-tools/seeders/row-spacing.md",
                "docs/vehicles-and-tools/project-settings.md")
            renamed = sync(root)
            self.assertEqual(renamed["content"][0]["items"][0]["label"], "Project Settings")
            config.write_text(json.dumps(renamed))
            (docs / "project-settings.md").write_text("---\nprivate: true\n---\n# Notes")
            with self.assertRaises(ValueError):
                sync(root)
            git("rm", "--cached", "-f", "docs/vehicles-and-tools/project-settings.md")
            self.assertEqual(sync(root)["content"], [])


if __name__ == "__main__":
    unittest.main()
