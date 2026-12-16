#!/usr/bin/env python3
"""Static extraction of the PyInstaller CArchive TOC and PYZ module table from
spout_sender.exe. Read-only; nothing from the reference distribution is executed.

Verified against:
  cookie @ 1,712,480; pkglen=1342904 toc=1342368 tocLen=448 pyver=312 pylib=python312.dll

Notes:
  - CArchive TOC entry layout: !iiiiBc (18-byte header: entryLen, pos, dataLen,
    uncomprLen, compressFlag, typeFlag) followed by a NUL-terminated name; entries
    advance by entryLen (name area is zero-padded).
  - PYZ layout (this build): b'PYZ\\0' + pyc magic(4) + BE uint32 TOC position at
    bytes 8..12; module payloads are zlib-compressed 3.12 .pyc bodies (no 16-byte
    pyc header). The TOC itself is an UNCOMPRESSED marshalled list of
    (name, (ispkg, offset, length)) at that position and is readable with any
    CPython marshal that supports the basic container types (tested: 3.15).
  - The entry module `spout_sender` is a CArchive entry (typeFlag 's'), NOT a PYZ
    member. Its payload is a raw marshalled 3.12 code object; it loads with
    Python 3.14's marshal (see frozen_module_diff.py).
"""
import struct, zlib, sys, os

EXE = ("~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64/"
       "resources/spout_sender/spout_sender.exe")
OUT = os.path.join(os.path.dirname(__file__), "..", "artifacts")

data = open(EXE, "rb").read()
off = data.rfind(b"MEI\x0c\x0b\x0a\x0b\x0e")
magic, pkglen, toc, tocLen, pyver = struct.unpack("!8sIIii", data[off:off + 24])
pylib = data[off + 24:off + 88].split(b"\0")[0].decode()
arch = len(data) - pkglen
print(f"cookie@{off} pkglen={pkglen} toc={toc} tocLen={tocLen} pyver={pyver} "
      f"pylib={pylib} arch_start={arch}")

pos, end = arch + toc, arch + toc + tocLen
entries = []
while pos < end:
    elen, epos, dlen, ulen, cflag, tflag = struct.unpack("!iiiiBc", data[pos:pos + 18])
    name = data[pos + 18:data.index(b"\0", pos + 18)].decode()
    entries.append((name, epos, dlen, ulen, cflag, tflag))
    pos += elen
print(f"CArchive TOC entries ({len(entries)}):")
for name, epos, dlen, ulen, cflag, tflag in entries:
    print(f"  {name:36s} pos={epos:8d} dlen={dlen:8d} ulen={ulen:8d} c={cflag} t={tflag!r}")

# entry module
for name, epos, dlen, ulen, cflag, tflag in entries:
    if name == "spout_sender":
        raw = data[arch + epos: arch + epos + dlen]
        if cflag:
            raw = zlib.decompress(raw)
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, "spout_sender_frozen.pyc"), "wb").write(raw)
        print("wrote artifacts/spout_sender_frozen.pyc", len(raw), "bytes (raw 3.12 code object)")

# PYZ
for name, epos, dlen, ulen, cflag, tflag in entries:
    if name.startswith("PYZ"):
        raw = data[arch + epos: arch + epos + dlen]
        if cflag:
            raw = zlib.decompress(raw)
        assert raw[:4] == b"PYZ\x00"
        toc_pos = struct.unpack("!I", raw[8:12])[0]
        import marshal
        tocobj = marshal.loads(raw[toc_pos:])
        print(f"PYZ: {len(raw)} bytes, {len(tocobj)} modules, toc@{toc_pos}")
        with open(os.path.join(OUT, "pyz_toc.txt"), "w") as f:
            f.write(repr(tocobj))
        print("wrote artifacts/pyz_toc.txt")
