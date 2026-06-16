from __future__ import annotations

from pathlib import Path
import shutil
import struct
import zlib


ROOT = Path(r"C:\Users\Youzi\Documents")
PROJECT = ROOT / "FlatOut2_UA_POC"
TEMPLATE = ROOT / "FlatOut2_UA_POC.bfs"
BACKUP = ROOT / "FlatOut2_UA_POC.partial.bfs"
OUT = ROOT / "FlatOut2_UA_POC.bfs"
LANGUAGE0 = PROJECT / "data" / "language" / "language0.dat"

DATA_OFFSET = 0x2000
ENTRY_OFFSET = 0x1F91
UNCOMPRESSED_SIZE_OFFSET = ENTRY_OFFSET + 8
COMPRESSED_SIZE_OFFSET = ENTRY_OFFSET + 12


def main() -> None:
    template = bytearray(TEMPLATE.read_bytes())
    if template[:4] != b"bfs1":
        raise ValueError(f"Not a bfs1 archive: {TEMPLATE}")
    if len(template) < DATA_OFFSET:
        raise ValueError("Template archive is smaller than its data offset")

    if OUT.exists() and not BACKUP.exists():
        shutil.copy2(OUT, BACKUP)

    payload = LANGUAGE0.read_bytes()
    compressed = zlib.compress(payload, level=6)

    header = template[:DATA_OFFSET]
    struct.pack_into("<I", header, UNCOMPRESSED_SIZE_OFFSET, len(payload))
    struct.pack_into("<I", header, COMPRESSED_SIZE_OFFSET, len(compressed))

    OUT.write_bytes(bytes(header) + compressed)
    print(f"Wrote: {OUT}")
    print(f"Backup: {BACKUP}")
    print(f"Uncompressed: {len(payload)}")
    print(f"Compressed: {len(compressed)}")
    print(f"Archive size: {OUT.stat().st_size}")


if __name__ == "__main__":
    main()
