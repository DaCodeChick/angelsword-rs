#!/usr/bin/env python3
"""Compare string constants / names / structure of the frozen spout_sender module
(loaded via 3.14-compatible marshal) against the shipped scripts/spout_sender.py.
Static analysis only; nothing is executed from the reference distribution."""
import marshal, dis, sys, types, re

FROZEN = "~/Documents/GitHub/angelsword-rs/audit/artifacts/spout_sender_frozen.pyc"
SOURCE = "~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64/resources/scripts/spout_sender.py"

raw = open(FROZEN, "rb").read()
frozen = marshal.loads(raw)

def walk(code, prefix=""):
    name = prefix + code.co_name
    strs = [c for c in code.co_consts if isinstance(c, str)]
    nums = [c for c in code.co_consts if isinstance(c, (int, float)) and not isinstance(c, bool)]
    yield name, code.co_names, code.co_varnames, strs, nums
    for c in code.co_consts:
        if isinstance(c, types.CodeType):
            yield from walk(c, name + ".")

def all_strings(code):
    out = []
    for _, _, _, strs, _ in walk(code):
        out.extend(strs)
    return out

fstrs = all_strings(frozen)
fsets = {name: (names, vars_, strs, nums) for name, names, vars_, strs, nums in walk(frozen)}

print("== frozen module structure ==")
for name in fsets:
    names, vars_, strs, nums = fsets[name]
    print(f"{name}: names={len(names)} vars={len(vars_)} strs={len(strs)}")

# Compile the shipped source with host python (3.15) for a string-constant comparison.
src = open(SOURCE).read()
host = compile(src, "spout_sender.py", "exec")
hsets = {name: (names, vars_, strs, nums) for name, names, vars_, strs, nums in walk(host)}

print("\n== per-function comparison ==")
ok = True
for name in sorted(set(fsets) | set(hsets)):
    f = fsets.get(name)
    h = hsets.get(name)
    if f is None:
        print(f"{name}: MISSING IN FROZEN"); ok = False; continue
    if h is None:
        print(f"{name}: extra in frozen (compiler artifact?)"); continue
    fs, hs = set(f[2]), set(h[2])
    fn, hn = set(f[3]), set(h[3])
    miss = hs - fs
    extra = fs - hs
    if miss or extra or fn != hn:
        ok = False
        print(f"{name}: str missing-in-frozen={sorted(miss)!r} extra-in-frozen={sorted(extra)!r} nums_frozen={sorted(fn)} nums_host={sorted(hn)}")
    else:
        print(f"{name}: strings+numbers MATCH")

# Names comparison (identifier usage can differ across compiler versions; report only)
print("\n== co_names diff (informational) ==")
for name in sorted(set(fsets) & set(hsets)):
    f, h = fsets[name], hsets[name]
    if set(f[0]) != set(h[0]):
        print(f"{name}: frozen-only={sorted(set(f[0])-set(h[0]))} host-only={sorted(set(h[0])-set(f[0]))}")

print("\nRESULT:", "ALL STRING/NUMERIC CONSTANTS MATCH" if ok else "DIFFERENCES FOUND (review above)")
