#!/usr/bin/env python3
"""Repeating-key XOR, as done by the dropper's nativeXorChunk.

Usage: python3 xor_decrypt.py <key> <input> <output>
The key is not published. It is stored as a string in the sample's native
library (recover it with: strings -n 20 libzntfeaoo.so).
"""
import sys

key = sys.argv[1].encode()
data = open(sys.argv[2], "rb").read()
out = bytes(b ^ key[i % len(key)] for i, b in enumerate(data))
print("first bytes:", out[:16].hex())
open(sys.argv[3], "wb").write(out)
