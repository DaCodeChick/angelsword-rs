#!/usr/bin/env python3
"""Final-acceptance audit: independent re-verification of REG-3/REG-5 claims.

Read-only: loads audit/artifacts/spout_sender_frozen.pyc via marshal (raw code
object, no pyc header) and compares against compile() of the shipped
resources/scripts/spout_sender.py. Nothing from the reference distribution is
executed. Repository-relative / ~/ paths only (AGENTS.md path hygiene).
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

raw = open(os.path.join(REPO, "audit/artifacts/spout_sender_frozen.pyc"), "rb").read()
frozen = marshal.loads(raw)  # deserialization only; code object never executed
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
print("live-only funcs:", sorted(set(l) - set(f)))
print("frozen-only funcs:", sorted(set(f) - set(l)))
names_ok = all(set(f[n].co_names) == set(l[n].co_names) for n in set(f) & set(l))
print("co_names set-equal for all shared funcs:", names_ok)

def nums(d):
    out = {}
    for n, c in d.items():
        for x in c.co_consts:
            if isinstance(x, (int, float)) and not isinstance(x, bool):
                out.setdefault(x, []).append(n)
    return out

fn, ln = nums(f), nums(l)
frozen_only = {k: sorted(v) for k, v in sorted(fn.items()) if k not in ln}
live_only = {k: sorted(v) for k, v in sorted(ln.items()) if k not in fn}
print("frozen-only scalars:", frozen_only)
print("live-only scalars:", live_only)
# REG-5 claim: live-only 2 occurs exclusively in __annotate__
two_ok = all("__annotate__" in n for n in live_only.get(2, []))
print("live-only scalar 2 confined to __annotate__:", two_ok)

# stats-key tuple: 9 strings, equals shipped source stats dict
tuples = [c for c in f["<module>.main"].co_consts if isinstance(c, tuple)]
stats = next((t for t in tuples if "framesSent" in t), None)
src_keys = {"type", "senderName", "width", "height", "fps",
            "framesSent", "gpuName", "gldxReady", "cpuShare"}
print("frozen main stats tuple len:", len(stats), "| == source stats keys:", set(stats) == src_keys)
msg_tuple = next((t for t in tuples if "message" in t), None)
print("tuple containing 'message':", msg_tuple)

# protocol magics present in both
magics = (0x43544C42, 0x4354434D)
print("magics in frozen consts:",
      all(m in frozen.co_consts or any(m in c.co_consts for c in f.values()) for m in magics))
print("magics in live consts:",
      all(m in live.co_consts or any(m in c.co_consts for c in l.values()) for m in magics))