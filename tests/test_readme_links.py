import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ReadmeLinkTests(unittest.TestCase):
    def test_all_tracked_writeups_are_linked_from_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        links = set(re.findall(r"\]\((\./[^)#]+)\)", readme))
        writeups = {
            path.name
            for path in ROOT.glob("*.md")
            if path.name not in {"README.md"}
        }
        linked_files = {Path(link).name for link in links}
        self.assertEqual(writeups, linked_files)

    def test_readme_relative_targets_exist(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for target in re.findall(r"\]\((\./[^)#]+)\)", readme):
            with self.subTest(target=target):
                self.assertTrue((ROOT / target[2:]).is_file())


if __name__ == "__main__":
    unittest.main()
