#!/usr/bin/env python3
"""Independent asar <-> extracted verification. Read-only."""
import json, struct, hashlib, os, sys

REF = "~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64/resources"
ASAR = os.path.join(REF, "app.asar")
EXT = os.path.join(REF, "extracted")

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

with open(ASAR, "rb") as f:
    # asar pickle: uint32 LE sizes: 4, then header payload
    (size1,) = struct.unpack("<I", f.read(4))
    (size2,) = struct.unpack("<I", f.read(4))
    (size3,) = struct.unpack("<I", f.read(4))
    (jsonlen,) = struct.unpack("<I", f.read(4))
    hdr = json.loads(f.read(jsonlen).decode("utf-8"))
    base_offset = 8 + size2  # size2 = 4 + padded json size? compute from pickle: header payload = size2? 
    # Standard: bytes: [4, headerSize+4? ...]. Actual layout: pickles: 4, json_pickle_size... 
    # Simpler: data starts at 8 + json_pickle (size2 aligns with json pickle incl length prefix)
    data_start = 8 + size2
    f.seek(0)
    # Recompute: asar uint32 array: [4, json_size+4?, ...]. Use known-good formula:
    # read 4 uint32s: n1 (always 4), n2 = size of json pickle + 4? we'll walk:
    f.seek(0)
    words = struct.unpack("<4I", f.read(16))
    jsonlen = words[3]
    data_start = 8 + ((jsonlen + 3) & ~3) + 4  # ??? verify by test
    # Fallback robust: locate header json start at 16, data start = 16 + padded(jsonlen)
    data_start = 16 + ((jsonlen + 3) & ~3)
    files = {}
    def walk(node, prefix):
        for name, ent in node.get("files", {}).items():
            p = prefix + "/" + name
            if "files" in ent:
                walk(ent, p)
            else:
                files[p] = (int(ent["size"]), int(ent["offset"]))
    walk(hdr, "")
    # offsets are relative to data_start
    mismatch, ok, missing = [], 0, []
    for p, (sz, off) in sorted(files.items()):
        f.seek(data_start + off)
        content = f.read(sz)
        extpath = os.path.join(EXT, p.lstrip("/"))
        if not os.path.exists(extpath):
            missing.append(p); continue
        econtent = open(extpath, "rb").read()
        if len(econtent) != sz or hashlib.sha256(econtent).digest() != hashlib.sha256(content).digest():
            mismatch.append((p, sz, len(econtent)))
        else:
            ok += 1
    # extras in extracted not in asar
    extras = []
    for root, dirs, fs in os.walk(EXT):
        for name in fs:
            full = os.path.join(root, name)
            rel = "/" + os.path.relpath(full, EXT).replace(os.sep, "/")
            if rel not in files:
                extras.append(rel)
    print(f"asar entries: {len(files)}; sha256-identical: {ok}; mismatched: {len(mismatch)}; missing in extracted: {len(missing)}")
    print(f"extras in extracted (not in asar): {len(extras)}")
    for m in mismatch[:10]: print("MISMATCH", m)
    for m in missing[:10]: print("MISSING", m)
    for e in extras[:10]: print("EXTRA", e)
    # top-level file count check
    print("top-level dirs:", sorted(hdr['files'].keys()))
