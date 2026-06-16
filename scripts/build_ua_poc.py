from pathlib import Path
import json
import struct


SRC = Path(r"C:\Users\Youzi\Documents\FlatOut2_loc_probe_zoom\data\language\language0.dat")
OUT = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\data\language\language0.dat")
TRANSLATIONS = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\uk_translations.json")


USE_FONT_FALLBACK = True
FONT_FALLBACK = str.maketrans(
    {
        "І": "I",
        "і": "i",
        "Ї": "I",
        "ї": "i",
        "Є": "Е",
        "є": "е",
        "Ґ": "Г",
        "ґ": "г",
    }
)


def read_strings(data: bytes) -> list[str]:
    count = struct.unpack_from("<I", data, 0)[0]
    strings: list[str] = []
    for i in range(count):
        offset, length = struct.unpack_from("<II", data, 4 + i * 8)
        raw = data[offset : offset + length * 2]
        strings.append(raw.decode("utf-16le"))
    return strings


def build_dat(strings: list[str]) -> bytes:
    count = len(strings)
    encoded = [s.encode("utf-16le") for s in strings]
    header_size = 4 + count * 8
    offset = header_size
    header = bytearray(struct.pack("<I", count))
    for text, raw in zip(strings, encoded):
        header.extend(struct.pack("<II", offset, len(text)))
        offset += len(raw) + 2

    body = bytearray()
    for raw in encoded:
        body.extend(raw)
        body.extend(b"\x00\x00")
    return bytes(header + body)


def main() -> None:
    strings = read_strings(SRC.read_bytes())
    translations = {int(k): v for k, v in json.loads(TRANSLATIONS.read_text(encoding="utf-8")).items()}
    for idx, text in translations.items():
        if USE_FONT_FALLBACK:
            text = text.translate(FONT_FALLBACK)
        strings[idx] = text

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(build_dat(strings))

    print(f"Wrote: {OUT}")
    print(f"Rows: {len(strings)}")
    print(f"Changed: {len(translations)}")


if __name__ == "__main__":
    main()
