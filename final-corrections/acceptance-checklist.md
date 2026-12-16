# Acceptance Checklist — final correction pass

## The four blocking acceptance conditions (closure-audit/final-verdict.md)

### 1. REG-1 — re-anchor the eight stale citations; complete AUD-M8 — **Addressed**
All eight replacement anchors independently located and read in context in
`work/beautified/index.beauty.js`; each range verified to support the complete associated claim
(per-site verification table in `correction-record.md` REG-1). Corrected in `research/08` §2,
`research/10` §1/§2/§4, `research/12` #6/#16. The reconciliation's incomplete re-anchoring is
recorded as a correction note in `final-corrections/correction-record.md` (historical
reconciliation documents unaltered, as the assignment requires — note this differs from the
closure audit's original suggestion of amending `reconciliation/citation-verification.md` in
place, which would have modified an immutable historical record). No stale anchor from the
REG-1 table remains in `research/` (grep-verified). **No independent auditor has yet re-examined
these corrections; formal closure of AUD-M8 remains with the closure auditor.**

### 2. REG-2 — fix the `$e` field list in doc 06 §1 — **Addressed**
Verified against 3172–3186: declared fields `value`/`velocity`; stored `stiffness`/`damping`/
`maxAbs`; `target` is the per-call first argument of `step(target, dt, s)`. Doc 06 §1 corrected;
the 35-spring inventory and all integrator equations preserved unchanged.

### 3. REG-3 — correct the marshal evidence statement in doc 13 #1 — **Addressed**
Re-verified this pass: host `marshal` loads the frozen 3.12 code object (deserialization +
introspection only; nothing executed). Doc 13 #1 now distinguishes deserialization (Verified),
introspection (Verified), structural equivalence (Verified), opcode-level equivalence (Unresolved
— no faithful 3.12 disassembly), and execution compatibility (never tested). No opcode-level
identity is claimed.

### 4. REG-7 — document the blink-velocity jiggle kicks; complete D-8 — **Addressed**
Verified at 3254–3263: finite-difference rates (3254–3262), per-side blink condition
`eyeOpen > 0.72 && rate > 3.5`, impulses `min(3.5, rate·0.28)` → `lashBncL/R` and
`min(2.8, rate·0.22)` → `clJigY` (3263), exact operators and fields confirmed. Added to
`research/06` §2; propagated to `research/03` §2. **Formal closure of D-8 remains with the closure
auditor.**

## Non-blocking correction notes

- **REG-4** (`dh` anchor :19 not :20) — verified; correction note recorded in
  `correction-record.md`; historical reconciliation artifacts unaltered.
- **REG-5** (frozen-helper residue) — independently re-verified (all four frozen-only scalars
  source-attested; live-only `2` confined to `__annotate__`; stats tuple = 9 strings equal to the
  source dict; `message` belongs to the error/warn tuple). Authoritative descriptions corrected in
  `research/00`, `research/09`, `research/13`; unsupported "different source revision" suggestion
  removed; opcode-level Unresolved status preserved; historical reconciliation interpretation
  corrected separately in `correction-record.md`.
- **REG-6** (`pigtailR` at 3203) — verified; anchors added to `research/06` §1; historical note
  recorded.
- **INFO-1** — `research/07` §5 clarifies the hysteresis operates on smoothed visemes (7283).
- **INFO-3** — `AGENTS.md` now explicitly requires language-appropriate path expansion
  (`pathlib.Path.expanduser()` etc.) for executable tooling and prefers repository-relative or
  configurable reference-root paths. Historical audit tooling **not modified**; its known
  execution limitation (literal `~/…` strings are not expanded by Python `open()`) and the
  correction mechanism are recorded in `correction-record.md`. No personal absolute paths were
  introduced anywhere.

## Administrative correction

Closure matrix recounted entry-by-entry: 3 + 9 + 1 + 1 + 16 + 7 = 37 →
**35 Closed, 1 Closed with limitation, 1 Partially closed, 0 Open, 0 Regressed, 0 Superseded.**
The matrix summary's "Closed: 34" is an arithmetic slip against its own enumerated list; recorded
in `correction-record.md`. `closure-audit/` unmodified.

## Remaining legitimate limitations (preserved, not resolvable statically)

1. Frozen-helper **opcode-level** identity — needs a faithful 3.12 disassembly (deserialization
   and structural equivalence are Verified).
2. SpoutGL `sendImage` boolean semantics — pybind11 signature not statically recoverable.
3. MediaPipe 4×4 matrix layout attestation — physical angle correspondence conditional.
4. `face_landmarker.task` and ESC-file provenance; unshipped `[H-1]…[L-4]` audit.
5. Python-vs-PowerShell extractor path — machine-dependent.
6. All dynamic/runtime behavior — nothing was executed anywhere in this project.
7. Procedural mouth SDF visual completeness — source recovered, runtime unobserved.

## Verification results

- **Applied-correction verification:** every correction re-verified against primary evidence
  before editing (see `README.md` methodology); post-edit grep confirms none of the eight stale
  anchors remains in `research/`, and the new anchors are present.
- **Cross-document consistency:** `Ki()` anchor now uniform (7763–7800) across docs 03/04/06/10;
  blink kicks present in docs 03/06; frozen-helper characterization uniform across docs 00/09/13;
  no residual "latest-wins"/"zero-copy" outside historical context (unchanged from closure-audit
  state).
- **Reference integrity:** reference distribution untouched; `audit/`, `reconciliation/`,
  `closure-audit/`, `work/beautified/` unmodified (git-status verified; only `research/*`,
  `AGENTS.md`, and new `final-corrections/` appear).
- **Privacy scan (AGENTS.md requirement):** all newly created/modified artifacts scanned for
  personal account names, home-directory identifiers, absolute personal paths, and email patterns;
  result: clean (report details in the task summary; no sensitive matches reproduced). Historical
  tracked files were previously verified clean and were not re-introduced into any new artifact.
- **Git:** starting revision `49bf5cf`, clean tree at start; no commit, no push performed.