#!/usr/bin/env python3
"""Check that every local link and asset in the site's HTML pages points to a file that exists.

Usage: python .github/scripts/check_links.py [page.html ...]
With no arguments it checks index.html. External links (http, mailto, tel) are skipped.
Exits with status 1 if anything is missing.
"""
import re
import sys
from pathlib import Path
from html import unescape
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
ATTR = re.compile(r'\b(?:href|src)\s*=\s*"([^"]+)"', re.I)
# Links known to be broken because the file was never committed (*.zip is in
# .gitignore). Reported as warnings, not failures. Remove an entry once its
# file is uploaded or the button is pointed somewhere else.
KNOWN_MISSING = {
    "./Assets/Projects/Mechanical/CAD/Source Files/2d plotter - Source Files.zip",
    "./Assets/Projects/Mechanical/CAD/Source Files/Juniors - Source Files.zip",
}
SKIP = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:", "#", "//")


def check(page: Path) -> list[str]:
    missing = []
    text = page.read_text(encoding="utf-8", errors="replace")
    for raw in ATTR.findall(text):
        if raw.startswith(SKIP) or "${" in raw or "{{" in raw:
            continue
        path = unquote(urlsplit(unescape(raw)).path)
        if not path:
            continue
        target = (ROOT / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
        if path.endswith("/"):
            target = target / "index.html"
        if not target.exists():
            missing.append(raw)
    return missing


def main() -> int:
    pages = [Path(p) for p in sys.argv[1:]] or [ROOT / "index.html"]
    bad = 0
    for page in pages:
        page = page.resolve()
        missing = check(page)
        rel = page.relative_to(ROOT)
        known = sorted({m for m in missing if m in KNOWN_MISSING})
        missing = sorted({m for m in missing if m not in KNOWN_MISSING})
        for m in known:
            print(f"warning  {rel}: {m} (known missing file)")
        if missing:
            bad += len(missing)
            for m in missing:
                print(f"MISSING  {rel}: {m}")
        elif not known:
            print(f"ok       {rel}")
    print(f"\n{bad} missing link(s)" if bad else "\nAll local links resolve.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
