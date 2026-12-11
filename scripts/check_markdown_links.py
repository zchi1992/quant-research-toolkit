"""Validate local Markdown file links."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote


def check_local_markdown_links(root: Path) -> list[str]:
    errors = []
    for document in sorted(root.rglob("*.md")):
        if ".git" in document.parts:
            continue
        for target in re.findall(
            r"(?<!!)\[[^\]]+\]\(([^\s)]+)\)", document.read_text()
        ):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target = unquote(target.split("#", 1)[0])
            if target and not (document.parent / target).exists():
                errors.append(f"{document.relative_to(root)}: missing {target}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = check_local_markdown_links(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Local Markdown file links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
