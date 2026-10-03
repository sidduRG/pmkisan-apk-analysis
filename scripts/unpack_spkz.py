#!/usr/bin/env python3
"""Strip the 4-byte 'SPKZ' header and zlib-decompress the rest.

Usage: python3 unpack_spkz.py <input> <output>
"""
import sys
import zlib

d = open(sys.argv[1], "rb").read()
assert d[:4] == b"SPKZ", "unexpected header: %r" % d[:4]
out = zlib.decompress(d[4:])
print("size:", len(out), "first bytes:", out[:8].hex())
open(sys.argv[2], "wb").write(out)
