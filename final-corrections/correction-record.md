# Correction Record — REG-1 … REG-7, INFO notes, and the finding-count correction

Each entry: disposition, independent primary-evidence verification, affected documents, and — where
the correction touches a historical record — the correction note recorded here instead of an edit
to that record (historical `audit/`, `reconciliation/`, `closure-audit/` files are immutable).

## REG-1 — Residual stale renderer citations (closes AUD-M8; blocks acceptance) — **Corrected**

All eight replacement anchors were located in `work/beautified/index.beauty.js` and read in
context; each verified to support the complete associated claim (not merely to exist):

| Doc | Subject | Old → New | Verification at new anchor |
|---|---|---|---|
| 08 §2 | Web import handler | 8183–8240 → **7904–7960** | 7904 `Array.from(de.files || [])`; handler body through 7960 |
| 12 #6 | Capture-aspect sync | 8623–8627 → **8496–8498** | `g.resize(y, n, x), B.aspect = n / x, B.updateProjectionMatrix()` |
| 12 #16 | Web session message | 8237 → **7948** | `Vt(\`Loaded "${F.name||T}" (Web session)!)\`)` |
| 10 §1 | Drawer badges | 8163–8170 → **7967** | `btn-spout-badge`/`btn-vbridger-badge` wiring on that line |
| 10 §1 | Splash progress | 7878–7887 → **7868–7876** | `a(58,…)`, `a(92,…)`, `a(100,…)` and `Math.max(250, 1650 - n)` at 7874 |
| 10 §2 | `Ki()` builder | 7689–7744 → **7763–7800** | `function Ki(n)` at 7763; matches docs 03/04/06 (removes internal inconsistency) |
| 10 §2 | Mute emoji thresholds | 7680–7686 → **7689** | `L.muted || n === 0 ? "🔇" : n < 45 ? "🔉" : "🔊"` |
| 10 §4 | `getStats()` | 8933–8956 → **8921–8944** | `getStats() {` at 8921; block closes at the `asCutieLabRuntime` alias 8944 |

Affected documents: `research/08`, `research/10`, `research/12` (each corrected site carries an
inline "final correction pass, closure-audit REG-1" note).

**Historical correction note (reconciliation residue, recorded here per the assignment; the
historical reconciliation documents are not altered):** `reconciliation/citation-verification.md`
claimed that *all* renderer citations in docs 03–12 were re-verified and that citations were kept
only when the target line contains the cited construct. That claim was **not true for docs 08/10/12**:
eight anchors (two of them — the web-import handler and capture-aspect sync — explicitly listed as
wrong in the original audit's own AUD-M8 sample table) remained at stale baseline values, and the
file's own caveat covered only "UI micro-anchors in doc 10 … verified at block level", not the doc
08/doc 12 residue. The residue is now corrected in the research docs; the reconciliation record
retains its original wording as history. This discharges the outstanding AUD-M8 closure condition.

## REG-2 — Spring field list in doc 06 §1 (blocks acceptance) — **Corrected**

Primary evidence (`index.beauty.js:3172–3186`, re-read): `$e` declares `value` and `velocity` via
`u(this, …)` and stores `stiffness`, `damping`, `maxAbs` in the constructor; `step(e, t, s = 0)`
takes `target` as its first parameter — there is no `target` field. Doc 06 §1 now states the field
list correctly and shows the `step(target, dt, s)` signature. The verified 35-spring inventory,
constructor semantics, integrator equations, dt clamp, −0.22 bounce, and `kick` semantics are
preserved unchanged. Affected document: `research/06` §1.

## REG-3 — Marshal capability statement in doc 13 #1 (blocks acceptance) — **Corrected**

Independent re-verification: `marshal.load` of `audit/artifacts/spout_sender_frozen.pyc` succeeded
on the host interpreter during this pass (deserialization only; the code object was introspected,
never executed), consistent with the reconciliation's and the closure audit's reported runs.
Doc 13 #1 now states: the host marshal **does** load the frozen 3.12 code object; the actual
blocker is the absence of a faithful Python 3.12 opcode disassembly (host-version `dis` output is
not a faithful 3.12 disassembly). The five evidence levels are now explicitly distinguished:
deserialization (Verified) · introspection (Verified) · structural equivalence (Verified) ·
opcode-level equivalence (Unresolved) · execution compatibility (never tested; out of scope).
The Unresolved status of opcode-level identity is preserved. Affected document: `research/13` #1.

## REG-4 — Vendor anchor `dh = ""` (non-blocking) — **Correction note recorded**

Verified: `three.beauty.js:19` is `const dh = ""`; line 20 is `Rt = "srgb"`. The research docs do
not cite the `dh` declaration line (they cite usage sites 242/6325/7465 and the export table), so
no research-doc change is needed. **Note:** `reconciliation/finding-dispositions.md` (AUD-M2) and
`reconciliation/citation-verification.md` cite `dh` at `three.beauty.js:20`; the correct anchor is
**:19** (`Rt` remains :20). Historical reconciliation artifacts are not modified.

## REG-5 — Frozen-helper residual differences (non-blocking) — **Corrected in research docs; note recorded**

Independent re-verification (marshal deserialization + `compile()` of the shipped source;
introspection only):

- Frozen-only scalar constants **16, 80, 64, 4** are all literal constants in the shipped
  `scripts/spout_sender.py`: `16` = `read_exact(..., 16)` header size; `4` = `byte_len = w * h * 4`;
  `80` = GPU-name cap `[:80]`; `64` = sender-name cap (`{1,64}` regex and `[:64]` truncation).
- The live-only scalar **2** occurs exclusively inside host-generated `__annotate__` code objects
  (verified: every live code object containing the int 2 is an `__annotate__`).
- The frozen stats-key tuple contains **9** strings
  `('type','senderName','width','height','fps','framesSent','gpuName','gldxReady','cpuShare')`,
  exactly equal to the shipped source's stats dict; the previously counted tenth string `message`
  belongs to the separate error/warn tuple `('type','message')`.
- Conclusion: every residual difference is a **representational compiler (constant-folding)
  difference between the 3.12 freeze and the host compiler — not a demonstrated content
  difference**. No string, name, or scalar difference remains unexplained.

Corrections applied to the authoritative descriptions in `research/00` (key facts + tracker item
1), `research/09` §1, and `research/13` #1: the "residual scalar differences unexplained" /
"only partially resolvable" / revision-divergence framing is replaced with the
source-attested representational characterization; **opcode-level identity remains Unresolved**,
solely for lack of a faithful 3.12 disassembly.

**Historical correction note:** `reconciliation/unresolved-findings.md` #1,
`reconciliation/final-assessment.md`, and `reconciliation/finding-dispositions.md` (AUD-H2-adjacent
item) carry the older, overstated residue description ("scalar diffs unexplained", "may reflect …
a genuinely different source revision", "10-string tuple difference"). Those hypotheses have no
remaining content-level support and are withdrawn; the historical documents are left unaltered.

## REG-6 — `pigtailR` line anchor (non-blocking) — **Verified; correction note recorded**

Verified directly: `pigtailLSpring, new $e(86, 6.2, 2.1)` at **3202**; `pigtailRSpring, new $e(84,
6.1, 2.1)` at **3203**. The values were always correct. `research/06` §1 now carries both exact
line anchors. **Note:** `reconciliation/finding-dispositions.md` (AUD-L11 row) cites 3202 for
`pigtailR`; the correct line is **3203**. Historical record unaltered.

## REG-7 — Blink-driven jiggle kicks (closes D-8; blocks acceptance) — **Corrected**

Primary evidence (`index.beauty.js:3254–3263`, re-read): `tn.update` computes finite-difference
rates `(current − prev)/dt` for head yaw/pitch/roll, `walkX`, root Y, gaze X/Y, and eye-open L/R,
refreshing the prev-state at the end of the block (3254–3262). Per side, on
`eyeOpen > 0.72 && blinkRate > 3.5` (3263): `lashBncL/R.kick(min(3.5, rate·0.28))` and
`clJigY.kick(min(2.8, rate·0.22))` — `clJigY` (cloth jiggle Y) receives the impulse from both
sides. Thresholds, impulse caps, multipliers, operators (`>` comparisons, `Math.min`), affected
fields (`lashBncL`, `lashBncR`, `clJigY`) and the per-frame `tn.update` execution context all
verified verbatim. (The closure audit's range "3263–3264" spills one line into `let se = 0`; the
kicks are entirely on 3263.)

Added to `research/06` §2 as a dedicated bullet; propagated to `research/03` §2 (`tn` row) for
cross-document consistency. This discharges the outstanding D-8 closure condition.

## INFO-1 — Hysteresis placement in doc 07 §5 (non-blocking) — **Clarified**

`research/07` §5 now notes the `< 0.1 → "closed"` hysteresis is applied to the *smoothed* viseme
maxima in `zn.sample` (7283), not inside `Go` itself. No technical claim changed.

## INFO-3 — Literal `~/` paths in historical Python tooling (non-blocking) — **Recorded; AGENTS.md strengthened**

`audit/tools/frozen_module_diff.py` (lines 7–8) contains literal `~/…` path strings; Python's
`open()` does **not** expand a leading `~`, so the tool as committed would fail if re-run
unmodified. It embeds no personal absolute paths, and its recorded results were independently
reproduced by the closure audit. The historical tooling is **not modified** (immutable).
The appropriate correction mechanism — `pathlib.Path.expanduser()` / `os.path.expanduser()`, or
repository-relative / configurable reference-root paths — is now explicitly required by
`AGENTS.md` (executable-path hygiene clause), so future tooling will not repeat the pattern.

## Administrative correction — finding-closure-matrix arithmetic

Independent recount of `closure-audit/finding-closure-matrix.md` entries (grep-derived, entry by
entry): High **3 Closed**; Medium **9 Closed + 1 Closed with limitation (M6) + 1 Partially closed
(M8)**; Low **16 Closed**; Informational **7 Closed**. Correct aggregate totals:

- **Closed: 35 · Closed with limitation: 1 · Partially closed: 1 · Open: 0 · Regressed: 0 · Superseded: 0** (37 total)

The matrix's own Summary line states "Closed: 34" while its enumerated list
(H1–H3; M1–M5, M7, M9–M11; L1–L16; I1–I7 = 3+9+16+7) sums to 35 — an arithmetic slip in the
summary line only; every individual entry agrees with the corrected totals. `closure-audit/` is
immutable and was not modified; this record is the authoritative count.

Note on M8: the entry reads "Partially closed" because, at audit time, eight stale anchors remained
in docs 08/10/12. This correction pass re-anchors all eight (REG-1 above), so the residue that
withheld closure no longer exists; whether AUD-M8 is now fully Closed is a determination for the
closure auditor on re-examination, not claimed here.