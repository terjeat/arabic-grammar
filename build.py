#!/usr/bin/env python3
"""Bundle data/grammar.json and src/template.html into a single standalone HTML file."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
DEFAULT_DATA = ROOT / "data" / "grammar.json"
DEFAULT_TEMPLATE = ROOT / "src" / "template.html"
DEFAULT_OUT = ROOT / "arabic_grammar_architecture_v2.html"
PLACEHOLDER = "/* __GRAMMAR_DATA__ */"


def validate_grammar_data(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict) or not data:
        return ["Root of grammar.json must be a non-empty JSON object."]

    for key, item in data.items():
        if not isinstance(item, dict):
            errors.append(f"Entry '{key}' must be an object.")
            continue
        if item.get("id") != key:
            errors.append(f"Entry '{key}' has mismatched id '{item.get('id')}'.")
        if not item.get("title"):
            errors.append(f"Entry '{key}' is missing 'title'.")
        parent = item.get("parent")
        if parent and parent not in data:
            errors.append(f"Entry '{key}' references unknown parent '{parent}'.")
        for child_id in item.get("children", []):
            if child_id not in data:
                errors.append(f"Entry '{key}' references unknown child '{child_id}'.")
        for hub_id in item.get("hubs", []):
            if hub_id not in data:
                errors.append(f"Entry '{key}' references unknown hub '{hub_id}'.")
        for pid in item.get("principles", []):
            if pid not in data:
                errors.append(f"Entry '{key}' references unknown principle '{pid}'.")

    return errors


def build(data_path: Path, template_path: Path, out_path: Path) -> None:
    data = json.loads(data_path.read_text(encoding="utf-8"))
    errors = validate_grammar_data(data)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    template = template_path.read_text(encoding="utf-8")
    if PLACEHOLDER not in template:
        print(f"Placeholder {PLACEHOLDER!r} not found in {template_path}", file=sys.stderr)
        sys.exit(1)

    serialized = json.dumps(data, ensure_ascii=False, indent=2)
    # Prevent premature </script> termination if any string ever contains it.
    serialized = serialized.replace("</script>", "<\\/script>")

    bundled = template.replace(PLACEHOLDER, serialized, 1)
    out_path.write_text(bundled, encoding="utf-8")

    # Keep index.html in sync for GitHub Pages when building the default output.
    if out_path.resolve() == DEFAULT_OUT.resolve():
        (ROOT / "index.html").write_text(bundled, encoding="utf-8")

    size_kb = out_path.stat().st_size / 1024
    print(f"Built {out_path.name} ({len(data)} entries, {size_kb:.1f} KB)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Path to grammar.json")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE, help="Path to template.html")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output standalone HTML path")
    args = parser.parse_args()
    build(args.data, args.template, args.out)


if __name__ == "__main__":
    main()
