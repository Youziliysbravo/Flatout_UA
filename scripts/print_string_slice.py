from pathlib import Path
import csv
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


SOURCE = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\source_strings.tsv")
PREFIXES = (
    "TITLE_",
    "ICON_",
    "INGAME_",
    "CAREER_",
    "UPGRADE_",
    "GARAGE_",
    "CARSHOP_",
    "OPTIONS_",
    "PROFILE_",
    "UI_",
    "HEADER_",
    "RACE_",
    "RESULT_",
    "MENU_",
)


def main() -> None:
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rows = []
    with SOURCE.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["Key"].startswith(PREFIXES):
                rows.append(row)

    for row in rows[start : start + count]:
        text = row["English"].replace("\n", " / ")
        print(f"{row['Id']}\t{row['Key']}\t{text[:180]}")


if __name__ == "__main__":
    main()
