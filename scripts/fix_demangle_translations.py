"""Undo the cp1251-reinterpret mangling that game_text() applied.

The FlatOut 2 font renders real Unicode Cyrillic codepoints directly
(verified: id 1317 "МЕТРИ" is stored as U+041C U+0415 ... and renders
correctly). game_text() reinterpreted UTF-8 bytes as cp1251 characters,
which produced broken mojibake (id 1323 "ON" -> U+0420 U+2019 ...).

This script reverts every mangled entry back to real Cyrillic. Entries that
are already real Cyrillic (or plain ASCII) are left untouched: demangling
them yields invalid UTF-8 and raises, so they are skipped automatically.
"""

from __future__ import annotations

from pathlib import Path
import json


TRANSLATIONS = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\uk_translations.json")


def demangle(s: str) -> str:
    """Reverse game_text: map each char back to its source byte, decode UTF-8."""
    raw = bytearray()
    for ch in s:
        try:
            raw.append(ch.encode("cp1251")[0])
        except UnicodeEncodeError:
            # cp1251-undefined bytes were stored as raw chr(byte) (e.g. 0x98).
            raw.append(ord(ch) & 0xFF)
    return raw.decode("utf-8")  # raises on already-correct Cyrillic / ASCII


def main() -> None:
    data = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    fixed = 0
    skipped = 0
    for key, value in data.items():
        try:
            candidate = demangle(value)
        except UnicodeDecodeError:
            skipped += 1
            continue
        if any(0x400 <= ord(c) <= 0x4FF for c in candidate):
            data[key] = candidate
            fixed += 1
        else:
            skipped += 1

    TRANSLATIONS.write_text(
        json.dumps(dict(sorted(data.items(), key=lambda kv: int(kv[0]))), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Demangled: {fixed}")
    print(f"Left as-is: {skipped}")


if __name__ == "__main__":
    main()
