"""Repository-level checks that run with the standard library only.

  python3 -m unittest discover -s tests
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TREES = ("windows", "macos", "iso-builder", "bootc-migrate")
BRAND_KEYS = ("osName", "productName", "appId", "urlScheme", "repository")


class RepoLayout(unittest.TestCase):
    def test_each_tree_has_agent_rules(self):
        for tree in TREES:
            with self.subTest(tree=tree):
                self.assertTrue((ROOT / tree / "AGENTS.md").is_file())

    def test_brand_json_is_valid(self):
        brand = json.loads((ROOT / "brand" / "brand.json").read_text())
        for key in BRAND_KEYS:
            with self.subTest(key=key):
                self.assertTrue(brand.get(key))


if __name__ == "__main__":
    unittest.main()
