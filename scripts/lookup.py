"""Look up UI terms by ID, English, or local spelling."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("language")
    parser.add_argument("query")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    catalog = json.loads((root / "terms.json").read_text(encoding="utf-8"))
    if args.language not in catalog["languages"]:
        parser.error("Available languages: " + ", ".join(catalog["languages"]))
    query = args.query.casefold()
    matches = []
    for row in catalog["terms"]:
        cell = row["translations"].get(args.language)
        if cell:
            values = [row["id"].casefold(), row["en"].casefold(), cell["text"].casefold()]
            if any(query in value for value in values):
                matches.append((query not in values, row["id"], cell["text"]))
    for _, identifier, text in sorted(matches):
        print(f"{identifier}\t{text}")
    return 0 if matches else 1


if __name__ == "__main__":
    raise SystemExit(main())
