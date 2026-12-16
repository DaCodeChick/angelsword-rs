# Final Corrections — AS Adventurer CutieLab v1.0.0 Research Corpus

**Date:** 2026-12-16.
**Role:** final research correction pass (narrowly scoped documentation corrections — not new research).

## Starting state

| Item | Value |
|---|---|
| Repository | `~/Documents/GitHub/angelsword-rs` (branch `main`) |
| HEAD at pass start | `49bf5cf` ("Add independent closure audit reports") |
| Closure-audited revision | `e028e5892afc0a0cdf88731187c93b03a3c14a62` (per assignment; closure audit committed on top in `49bf5cf`) |
| Working tree at pass start | clean (`git status` empty) |
| Reference distribution (immutable) | `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64` — untouched |

## Scope

Satisfy the four blocking acceptance conditions in `closure-audit/final-verdict.md` (REG-1/AUD-M8,
REG-2, REG-3, REG-7/D-8), address the non-blocking correction notes (REG-4, REG-5, REG-6, INFO-1,
INFO-3), apply the finding-count arithmetic correction, and update AGENTS.md's executable-path
hygiene rule. Historical records (`audit/`, `reconciliation/`, `closure-audit/`) were **not**
modified; corrections to their interpretations are recorded here instead.

## Methodology

1. Read AGENTS.md and the complete committed closure audit (8 documents, 747 lines).
2. **Independently re-verified every correction against primary evidence before applying it** —
   the closure audit's tabulated values were treated as claims:
   - All eight REG-1 replacement anchors located and read in context in
     `work/beautified/index.beauty.js`; each range confirmed to support the complete associated
     claim (e.g., 8496–8498 contains `g.resize(y,n,x), B.aspect = n/x`; 7689 contains the exact
     emoji-threshold expression; 7948 contains the `(Web session)!` message; 7868–7876 contains the
     58/92/100 % splash steps and `Math.max(250, 1650 - n)` at 7874).
   - `$e` class (3172–3186) re-read: declared fields are `value` and `velocity` only; `stiffness`,
     `damping`, `maxAbs` stored in the constructor; `target` is the first parameter of
     `step(e, t, s = 0)` — REG-2 confirmed.
   - Frozen-helper residue re-derived by direct marshal deserialization of
     `audit/artifacts/spout_sender_frozen.pyc` and `compile()` of the shipped
     `resources/scripts/spout_sender.py` (introspection only; nothing executed): frozen-only ints
     {16, 64, 80} + `4` all source-attested (`read_exact(...,16)` header, `{1,64}`/`[:64]`
     name cap, `[:80]` GPU-name cap, `w * h * 4`); live-only `2` occurs exclusively inside
     host-generated `__annotate__` code objects; the frozen stats-key tuple is exactly
     `('type','senderName','width','height','fps','framesSent','gpuName','gldxReady','cpuShare')`
     (9 strings) matching the source stats dict, and `('type','message')` exists as a separate
     tuple — REG-5 confirmed.
   - `pigtailLSpring (86,6.2,2.1)` at 3202 and `pigtailRSpring (84,6.1,2.1)` at 3203 — REG-6
     confirmed.
   - `three.beauty.js:19` = `const dh = ""`, `:20` = `Rt = "srgb"` — REG-4 confirmed.
   - Blink kicks re-read at 3254–3263: finite-difference rates for head yaw/pitch/roll, walkX,
     root Y, gaze X/Y, eye L/R (3254–3262); per side `eyeOpen > .72 && rate > 3.5` →
     `lashBnc?.kick(min(3.5, rate*.28))` and `clJigY.kick(min(2.8, rate*.22))` (3263) —
     REG-7 confirmed. (The closure audit's range "3263–3264" spans one line into `let se = 0`;
     the kicks are entirely on 3263.)
3. Applied corrections to the authoritative research documents only
   (`research/00, 03, 06, 07, 08, 09, 10, 12, 13`) plus one AGENTS.md hygiene clause.
4. Recounted the closure matrix (independent tally: see `correction-record.md` §8).
5. Privacy scan and reference-integrity check per AGENTS.md (see `acceptance-checklist.md`).

## Files changed

- `research/00-index.md`, `research/03-application-architecture.md`,
  `research/06-animation-and-deformation.md`, `research/07-tracking-and-input.md`,
  `research/08-model-creation-and-ai.md`, `research/09-frame-output-and-spout.md`,
  `research/10-interface-and-workflows.md`, `research/12-observed-defects.md`,
  `research/13-unresolved-findings.md`
- `AGENTS.md` (executable-path hygiene clause — explicitly required by this assignment)
- `final-corrections/` (this directory)

No other files were touched; `audit/`, `reconciliation/`, `closure-audit/`, and the reference
distribution are unmodified (verified via `git status` and targeted diffs).

## Final status

All four blocking acceptance conditions and all non-blocking notes are addressed
(details: `correction-record.md`, `acceptance-checklist.md`). Legitimate unresolved findings
(SpoutGL boolean semantics, MediaPipe matrix layout, opcode-level frozen-helper identity,
provenance items, runtime behavior) are preserved. No independent auditor has yet examined these
corrections; acceptance of the corrections by the closure auditor remains outstanding.