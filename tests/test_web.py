"""Verify the generated site contains the canonical catalogue and its assets."""
import json
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_web import build


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = set()
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("src", "href"):
            if attrs.get(key, "").startswith("./") and attrs[key] != "./":
                self.paths.add(attrs[key][2:])


class WebTests(unittest.TestCase):
    def test_build(self):
        with tempfile.TemporaryDirectory() as temp:
            output = build(Path(temp))
            expected = json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))
            self.assertEqual(expected, json.loads((output / "entries.json").read_text(encoding="utf-8")))
            parser = Assets()
            parser.feed((output / "index.html").read_text(encoding="utf-8"))
            self.assertEqual(len(parser.ids), len(set(parser.ids)))
            for asset in parser.paths:
                self.assertTrue((output / asset).is_file(), asset)
            self.assertTrue((output / ".nojekyll").is_file())


if __name__ == "__main__":
    unittest.main()
