"""Build the dependency-free static website from the canonical catalogue."""
import json
import shutil
from pathlib import Path

from render import validate

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "site-dist"


def build(output=OUTPUT):
    data = validate(json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8")))
    output.mkdir(parents=True, exist_ok=True)
    for filename in ("index.html", "style.css", "app.js", "icon.svg"):
        shutil.copyfile(ROOT / "web" / filename, output / filename)
    (output / "entries.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8"
    )
    (output / ".nojekyll").touch()
    return output


if __name__ == "__main__":
    print(build())
