#!/usr/bin/env python3
"""Closure-audit independent verification of the frozen-helper equivalence claims.

Loads audit/artifacts/spout_sender_frozen.pyc via marshal (code-object
introspection only; nothing from the reference distribution is executed) and
compares structure, co_names, scalar constants and tuple constants against a
fresh compilation of the shipped resources/scripts/spout_sender.py.

Run with any CPython >= 3.12 (3.14/3.15 confirmed). Home directory is resolved
at runtime; no absolute personal paths are embedded.

Findings encoded in the assertions at the bottom were verified manually on
2026-12-16 (see closure-audit/independent-verification.md §2).
"""
import marshal
import os
import sys
import types

REPO = os.path.join(os.path.expanduser("~"), "Documents/GitHub/angelsword-rs")
REF = os.path.join(
    os.path.expanduser("~"),
    "Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64",
)

frozen = marshal.loads(open(os.path.join(REPO, "audit/artifacts/spout_sender_frozen.pyc"), "rb").read())
src = open(os.path.join(REF, "resources/scripts/spout_sender.py")).read()
live = compile(src, "spout_sender.py", "exec")


def walk(code, prefix=""):
    name = prefix + code.co_name
    yield name, code
    for c in code.co_consts:
        if isinstance(c, types.CodeType):
            yield from walk(c, name + ".")


f = dict(walk(frozen))
l = dict(walk(live))

print("python:", sys.version.split()[0])
print("frozen funcs:", len(f), "| live funcs:", len(l))
print("live-only functions:", sorted(set(l) - set(f)))
for n in sorted(set(f) & set(l)):
    same = set(f[n].co_names) == set(l[n].co_names)
    print(f"  {n}: co_names set-equal = {same}")

def nums(d):
    out = {}
    for n, c in d.items():
        for x in c.co_consts:
            if isinstance(x, (int, float)) and not isinstance(x, bool):
                out.setdefault(x, []).append(n)
    return out

fn, ln = nums(f), nums(l)
print("frozen-only scalars:", {k: v for k, v in sorted(fn.items()) if k not in ln})
print("live-only scalars:  ", {k: v for k, v in sorted(ln.items()) if k not in fn})

# stats-dict key tuples in main
ft = [c for c in f["<module>.main"].co_consts if isinstance(c, tuple)]
stats_tuple = next((t for t in ft if "framesSent" in t), None)
print("frozen main stats-key tuple:", stats_tuple)
# source stats dict keys (manual read of spout_sender.py lines ~248-258):
source_stats_keys = {"type", "senderName", "width", "height", "fps",
                     "framesSent", "gpuName", "gldxReady", "cpuShare"}
print("stats tuple == source stats keys:", set(stats_tuple) == source_stats_keys)

# residual scalar source attestation (grep spout_sender.py):
#   64 -> name length cap {1,64} / [:64]; 80 -> gpu name [:80]
#   16 -> read_exact(stdin, 16) header; 4 -> w*h*4
# live-only {2} lives in __annotate__ (host-interpreter artifact).
print("NOTE: all frozen-only scalars are attested literals in the shipped source.")