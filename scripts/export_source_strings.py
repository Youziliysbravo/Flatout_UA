from pathlib import Path
import csv
import re
import struct


BASE = Path(r"C:\Users\Youzi\Documents\FlatOut2_loc_probe_zoom\data\language")
OUT = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\source_strings.tsv")


def read_dat(path: Path) -> list[str]:
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 0)[0]
    rows: list[str] = []
    for i in range(count):
        offset, length = struct.unpack_from("<II", data, 4 + i * 8)
        rows.append(data[offset : offset + length * 2].decode("utf-16le"))
    return rows


def main() -> None:
    strings = read_dat(BASE / "language0.dat")
    keys: dict[int, str] = {}
    for line in (BASE / "languages.bed").read_text(encoding="utf-8").splitlines():
        match = re.match(r"\s*([^=]+?)\s*=\s*(\d+)\s*$", line)
        if match:
            keys[int(match.group(2))] = match.group(1).strip()

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter="\t")
        writer.writerow(["Id", "Key", "English"])
        for idx, text in enumerate(strings):
            writer.writerow([idx, keys.get(idx, ""), text])

    non_empty = sum(1 for s in strings if s)
    short = sum(1 for s in strings if 0 < len(s) <= 20)
    medium = sum(1 for s in strings if 20 < len(s) <= 80)
    long = sum(1 for s in strings if len(s) > 80)
    print(f"Wrote: {OUT}")
    print(f"Total: {len(strings)}")
    print(f"Non-empty: {non_empty}")
    print(f"Short: {short}")
    print(f"Medium: {medium}")
    print(f"Long: {long}")


if __name__ == "__main__":
    main()
