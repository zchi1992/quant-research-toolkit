"""Validate workflow YAML syntax and local Markdown file links."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote

import yaml


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors: list[str] = []
    workflows = sorted((root / ".github/workflows").glob("*.yml"))
    workflows += sorted((root / ".github/workflows").glob("*.yaml"))
    if not workflows:
        errors.append("No GitHub Actions workflows found.")

    for workflow in workflows:
        try:
            with workflow.open(encoding="utf-8") as stream:
                parsed = yaml.safe_load(stream)
            if not isinstance(parsed, dict):
                errors.append(f"{workflow.relative_to(root)}: expected a YAML mapping")
        except (OSError, UnicodeError, yaml.YAMLError) as error:
            errors.append(f"{workflow.relative_to(root)}: {error}")

    for document in sorted(root.rglob("*.md")):
        if ".git" in document.parts:
            continue
        for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^\s)]+)\)", document.read_text()):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target = unquote(target.split("#", 1)[0])
            if target and not (document.parent / target).exists():
                errors.append(f"{document.relative_to(root)}: missing {target}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Workflow YAML and local Markdown file links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
