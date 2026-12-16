# Regression Findings — issues introduced or left open by the reconciliation

New observations from this closure audit. Severity measures impact on research correctness.
No reference or prior-corpus artifact was modified; each item is a recommended documentation
correction only.

## REG-1 — Residual stale renderer citations in docs 08/10/12 (Low; evidence traceability)

**Evidence classification:** Incorrect (citation anchors only; the underlying technical claims at
each site are correct).
**Locations & corrections needed:**

| Doc location | Cited | Actual (verified in this audit) |
|---|---|---|
| `research/08-model-creation-and-ai.md` §2 | webkitdirectory fallback "index.beauty.js:8183–8240" | 7904–7960 (web import handler; `de.files` processing at 7904 ff.) |
| `research/12-observed-defects.md` #6 | capture-aspect sync "8623–8627" | 8496–8498 (`g.resize(y,n,x), B.aspect = n/x`) |
| `research/12-observed-defects.md` #16 | "(Web session)!" at 8237 | 7948 |
| `research/10-interface-and-workflows.md` §1 | drawer badges "8163–8170" | 7967 (`btn-spout-badge`/`btn-vbridger-badge` wiring) |
| `research/10-interface-and-workflows.md` §1 | splash progress "7878–7887" | ≈7868–7876 (`Math.max(250, 1650 − n)` at 7874; doc 03 §4 cites this block correctly) |
| `research/10-interface-and-workflows.md` §2 | `Ki()` builder "7689–7744" | 7763–7800 (docs 03/04/06 cite 7763–7800 — the corpus is now internally inconsistent on this anchor) |
| `research/10-interface-and-workflows.md` §2 | mute emoji thresholds "7680–7686" | 7689 |
| `research/10-interface-and-workflows.md` §4 | `getStats()` "8933–8956" | 8921–8944 |

**Context:** two of these (web-import handler, capture-aspect sync) were explicitly identified as
wrong in the original audit's AUD-M8 sample table with the correct values; the reconciliation
fixed them in docs 03–07/09/11 but not in docs 08/10/12. `reconciliation/citation-verification.md`
acknowledges only "a small number of UI micro-anchors in doc 10 … verified at block level"; it
does not disclose the doc 08/doc 12 residue, and its headline claim ("**all** renderer citations
in docs 03–12 were re-verified … citations were kept only when the target line actually contains
the cited construct") is contradicted by this table.
**Downstream impact:** limited — every stale anchor's technical claim is independently correct;
the damage is to the corpus's reproducibility guarantee and to the accuracy of the reconciliation
record itself.
**Recommended correction:** re-anchor the eight citations above (values verified in this audit);
amend `reconciliation/citation-verification.md` with a visible correction note listing the
residue rather than silently editing history.

## REG-2 — Doc 06 §1 introduces a nonexistent spring field (Low; new inaccuracy)

**Location:** `research/06-animation-and-deformation.md` §1: "Fields: `value`, `velocity`,
`target`."
**Evidence:** class `$e` (3172–3186) declares only `value` and `velocity` (plus stored
`stiffness/damping/maxAbs`). `target` is the first parameter of `step(target, dt, s)`, not a
field. This line was **added during reconciliation** (visible as an insertion in the
baseline→HEAD diff), i.e., a new inaccuracy introduced by the correction pass.
**Impact:** a reimplementation following the doc literally would carry per-spring target state the
reference does not have.
**Recommended correction:** "Fields: `value`, `velocity` (plus stored `stiffness`, `damping`,
`maxAbs`); `target` is a per-call argument of `step`."

## REG-3 — Doc 13 #1 states the host marshal cannot load 3.12 bytecode — false (Low/Medium; internally contradictory)

**Location:** `research/13-unresolved-findings.md` #1: "no Python 3.12 disassembler is available
and the host marshal cannot load 3.12 bytecode."
**Evidence:** the reconciliation's own method (docs 09 §1, README, `final-assessment.md`) loaded
the frozen code object with the host 3.14 interpreter's marshal; this audit independently
reproduced the load on both host CPython 3.14.11 and 3.15.3
(`work/closure-audit/verify_frozen_helper.py`). The unresolved opcode-identity status remains
justified — a 3.14/3.15 `dis` cannot faithfully disassemble 3.12 bytecode — but the stated reason
in doc 13 is factually wrong and contradicts docs 09/00 and the reconciliation record.
**Impact:** misrepresents the evidence basis of the corpus's most delicate equivalence claim;
exactly the kind of evidence-integrity statement AGENTS.md requires to be accurate.
**Recommended correction:** doc 13 #1 → "…no Python 3.12 disassembler is available; the host
marshal loads the 3.12 code object (as the reconciliation demonstrated) but host-version
`dis` output is not a faithful 3.12 disassembly."

## REG-4 — Vendor anchor off-by-one in reconciliation artifacts (Low; reconciliation record only)

**Locations:** `reconciliation/finding-dispositions.md` (AUD-M2) and
`reconciliation/citation-verification.md` cite `dh = ""` at `three.beauty.js:20`.
**Evidence:** `dh = ""` is at **19**; line 20 is `Rt = "srgb"`. The research docs themselves do
not cite the `dh` declaration line (they cite 242/6325/7465 and the export table), so the corpus
claim is unaffected; the drift is confined to the reconciliation deliverables.
**Recommended correction:** correction note in `reconciliation/citation-verification.md`
(:20 → :19 for `dh`; `Rt` remains :20).

## REG-5 — Frozen-helper residue overstated: content-level equivalence is stronger than recorded (Informational; refinement, not an error reversal)

**Locations:** `research/00-index.md` (key facts), `research/09-…` §1, `research/13-…` #1,
`reconciliation/unresolved-findings.md` #1: "frozen-only scalars {16,80,64,4} … a 10-string tuple
difference in `main`'s stats-dict keys, only partially resolvable … may reflect … a genuinely
different source revision."
**Evidence (this audit, `work/closure-audit/verify_frozen_helper.py`):**
- All four frozen-only scalars are literal source constants (`16` header read, `4` bytes-per-pixel,
  `80` GPU-name cap, `64` sender-name cap); the live-only `2` sits in the host-artifact
  `__annotate__`. Every scalar difference is source-attested.
- The frozen stats-key tuple has **9** strings and equals the shipped source's stats dict exactly;
  the counted "10th" string (`message`) belongs to the error/warn dict tuple. The live compile
  simply does not fold the dict keys into a tuple constant.
**Assessment:** no string, name or scalar difference between frozen and shipped source remains
unexplained; the "different source revision" hypothesis has no content-level support left. The
Unresolved status of *opcode-level* identity is still legitimate (3.12 disassembler absent), so
this is a refinement of the residual claim, not a closure blocker.
**Recommended correction:** amend the residue description in docs 00/09/13 and
`reconciliation/unresolved-findings.md` #1 to "representational (compiler constant-folding)
differences; all constants source-attested; opcode identity Unresolved solely for lack of a 3.12
disassembler."

## REG-6 — `pigtailR` line cite off by one in reconciliation disposition (Informational)

`reconciliation/finding-dispositions.md` (AUD-L11 row) cites `pigtailR = new $e(84, 6.1, 2.1)`
at 3202; it is at **3203** (3202 is `pigtailL`). The research doc (06 §1) cites no line for it and
the values are correct. Correction-note candidate only.

## REG-7 — Blink-driven jiggle kicks still undocumented (Low; D-8 residue)

**Evidence:** `tn.update` 3263–3264: `eyeOpen > 0.72 && blinkRate > 3.5` →
`lashBncL/R.kick(min(3.5, rate·0.28))` and `clJigY.kick(min(2.8, rate·0.22))` (per side), with
rates from finite differences of the eye channels (3255–3262). The original audit (04-math §4)
flagged this as undocumented and discrepancy D-8 enumerated it for folding; the reconciliation
folded every other D-8 item but this one, and it appears nowhere in `research/` or
`reconciliation/` (grep-verified).
**Impact:** small behavioral omission (blink causes visible lash/cloth jiggle impulses), but it
leaves D-8 not fully discharged.
**Recommended correction:** add one sentence to doc 06 §2 (physics system) documenting the
blink-velocity kicks and the finite-difference feedforward terms.

## Informational observations (no correction required)

- **INFO-1:** Doc 07 §5 places the `<0.1 → "closed"` hysteresis in the classifier bullet although
  it operates on the *smoothed* viseme maxima in `zn.sample` (7283), not inside `Go`. The bullet
  also describes the smoothing pipeline, so no misstatement results; a parenthetical "(applied to
  the smoothed visemes)" would remove all ambiguity.
- **INFO-2:** The original audit's own "Incorrect: 14 (3/5/6)" table remains under-explained at
  source (compound labels), but the reconciliation's two-reading derivation is transparent and the
  audit files are immutable; no action possible or needed beyond what `final-assessment.md` §3
  already does.
- **INFO-3:** `audit/tools/frozen_module_diff.py` contains literal `~/…` paths that Python's
  `open()` does not expand, so the tool as committed would fail if re-run unmodified; it embeds
  no personal absolute paths and its recorded results were independently reproduced by this
  audit's own script. Tool-execution hygiene note only.