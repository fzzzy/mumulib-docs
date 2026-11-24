"""Every relative link in the Markdown here names a file or directory that is
here: a page moved or renamed leaves no link pointing at nothing.

    python3 check_links.py

Links to other sites, and to a heading alone (#...), are not followed.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent

# [text](target), the target up to whitespace or the closing parenthesis
LINK = re.compile(r"\]\(([^)\s]+)\)")


def broken() -> list[str]:
    found = []
    for page in sorted(ROOT.rglob("*.md")):
        for number, line in enumerate(page.read_text().splitlines(), 1):
            for target in LINK.findall(line):
                if re.match(r"[a-z]+:", target) or target.startswith("#"):
                    continue
                path = (page.parent / target.split("#")[0]).resolve()
                if not path.exists():
                    found.append(f"{page.relative_to(ROOT)}:{number}: {target}")
    return found


if __name__ == "__main__":
    links = broken()
    print("\n".join(links) or "Every link names a page that is here.")
    sys.exit(1 if links else 0)
