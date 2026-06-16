from pathlib import Path
import collections
import csv


SOURCE = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\source_strings.tsv")


def main() -> None:
    counts: collections.Counter[str] = collections.Counter()
    ids: dict[str, list[str]] = {}
    with SOURCE.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            text = row["English"].strip()
            if not text:
                continue
            counts[text] += 1
            ids.setdefault(text, []).append(row["Id"])

    for text, count in counts.most_common(220):
        if count <= 1:
            continue
        preview = text.replace("\n", " / ")[:140]
        print(f"{count}\t{','.join(ids[text][:10])}\t{preview}")


if __name__ == "__main__":
    main()
