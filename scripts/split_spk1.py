#!/usr/bin/env python3
"""Split an 'SPK1' container into its parts.

Layout: "SPK1", uint32 count, then per entry:
uint16 name length, name, uint64 size, data (all little-endian).

Usage: python3 split_spk1.py <input> <output_dir>
Outputs are saved with a .bin extension on purpose, so they cannot be installed by accident.
"""
import os
import struct
import sys

d = open(sys.argv[1], "rb").read()
out_dir = sys.argv[2]
assert d[:4] == b"SPK1", "unexpected header: %r" % d[:4]
n = struct.unpack("<I", d[4:8])[0]
pos = 8
os.makedirs(out_dir, exist_ok=True)
print("entries:", n)
for i in range(n):
    nl = struct.unpack("<H", d[pos:pos + 2])[0]; pos += 2
    name = d[pos:pos + nl].decode(errors="replace"); pos += nl
    size = struct.unpack("<Q", d[pos:pos + 8])[0]; pos += 8
    print(i + 1, name, size, d[pos:pos + 4].hex())
    open(os.path.join(out_dir, "part%d.bin" % (i + 1)), "wb").write(d[pos:pos + size])
    pos += size
print("end position:", pos, "file size:", len(d))
