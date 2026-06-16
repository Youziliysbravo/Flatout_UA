from pathlib import Path
import csv
import json


SOURCE = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\source_strings.tsv")
TRANSLATIONS = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\uk_translations.json")


def main() -> None:
    translations = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    rows = []
    with SOURCE.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))

    non_empty = [r for r in rows if r["English"]]
    translated = [r for r in non_empty if r["Id"] in translations]
    print(f"Translated: {len(translated)} / {len(non_empty)}")
    print(f"Remaining: {len(non_empty) - len(translated)}")

    by_prefix: dict[str, list[dict[str, str]]] = {}
    for row in non_empty:
        prefix = row["Key"].split("_", 1)[0] if row["Key"] else "(no key)"
        by_prefix.setdefault(prefix, []).append(row)

    for prefix, items in sorted(by_prefix.items()):
        done = sum(1 for item in items if item["Id"] in translations)
        if done or prefix in {"TITLE", "ICON", "INGAME", "CAREER", "UPGRADE", "MENU", "PROFILE"}:
            print(f"{prefix:12} {done:4} / {len(items):4}")


if __name__ == "__main__":
    main()
