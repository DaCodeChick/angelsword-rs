# Closure Audit — AS Adventurer CutieLab v1.0.0 Reconciled Research Corpus

**Role:** research-auditor (independent closure audit).
**Date:** 2026-12-16.

## Audited revisions

| Item | Value |
|---|---|
| Repository | `~/Documents/GitHub/angelsword-rs` (branch `main`) |
| HEAD at audit start | `e028e5892afc0a0cdf88731187c93b03a3c14a62` ("Add repository-wide agent guidelines") |
| Working tree at audit start | clean (`git status` empty; branch up to date with `origin/main`) |
| Audited reconciled corpus | commit `c92df76` ("Reconcile research corpus against audit") as merged into `e028e58` (no `research/` or `reconciliation/` changes in `b26ae00`/`e028e58`) |
| Original research baseline | `46d3178727a712338975f68ea1cdab0258da7794` (recorded in `audit/baseline.txt`) |
| Original audit commit | `bceba53` ("Add independent distribution research audit") |
| Reference distribution (immutable) | `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64` — 187 files / 452,242,169 bytes, independently recounted |

Corpus under audit: `research/00-index.md` … `research/14-research-summary.md` (corrected in place
during reconciliation), `reconciliation/` (5 deliverables), evaluated against `audit/` (immutable)
and the reference distribution. The baseline→HEAD diff touches all 15 research docs plus
`work/analysis/inventory_full.txt` (431 insertions / 311 deletions total).

## Scope

Closure audit, not a repeat of the original audit:

1. Individual reassessment of all **37 audit findings** (AUD-H1…H3, AUD-M1…M11, AUD-L1…L16,
   AUD-I1…I7) and all **8 cross-document discrepancies** (D-1…D-8) →
   `finding-closure-matrix.md`, `discrepancy-closure-matrix.md`.
2. Independent verification of the reconciliation's own discoveries: spring inventory (35 vs 33),
   frozen-helper equivalence, renderer citation re-anchoring, rendering/capture behavior,
   tracking/animation formulas, distribution inventory → `independent-verification.md`.
3. Regression sweep of the corrected corpus for newly introduced inaccuracies, inconsistencies
   and un-closed residue → `regression-findings.md`, `citation-verification.md`.
4. Reassessment of remaining unresolved items → `unresolved-assessment.md`.
5. Overall verdict → `final-verdict.md`.

## Methodology

- **Primary evidence only.** Every load-bearing claim was re-checked against the immutable
  reference distribution, the committed verbatim copies (`work/beautified/*.orig.*` — six files
  re-verified byte-identical to the distribution during this audit) and the beautified bundle
  (`work/beautified/index.beauty.js`, 9,026 lines). Neither the original auditor nor the
  reconciliation researcher was presumed correct.
- **Static analysis only.** No reference binary or script was executed. The frozen helper
  `.pyc` was analyzed by marshal code-object introspection on the host interpreter
  (`work/closure-audit/verify_frozen_helper.py`); nothing from the frozen build was run.
- **Mathematical reproduction.** The audit's spring test vector was independently recomputed
  (`kick(4.4)` → `v=3.9635, x=0.0634`, exact match) and the clamp/bounce branch exercised;
  wire-magic LE byte derivations recomputed; inventory bytes/counts recomputed with `os.walk`+`lstat`.
- **Citation verification.** Anchors listed in `reconciliation/citation-verification.md` were
  re-located in the committed beautified bundle, plus an independent sweep of citations in the
  corrected docs (results in `citation-verification.md`).
- **Privacy.** AGENTS.md followed throughout: reference-root-relative and `~/`-relative paths
  only; a scan of `research/`, `audit/`, `reconciliation/`, `work/` for home-directory identifiers
  and absolute personal paths found none; this audit's artifacts use the same conventions.
- Reproducible verification tooling and scratch output live in `work/closure-audit/`, separate
  from these permanent reports.

## What was and was not re-examined

**Re-examined against primary evidence:** spring constructor/integrator/inventory; head-pose
extraction; head-angle pipeline ordering; mic viseme classifier (all formulas, edge cases,
smoothing, hysteresis); Demo-Speech chain; hotkey dispatch; capture/transport architecture
(gates, dual targets, blit, PBO, acks); texture colorSpace/filter/blend constants; class
identities (`An`/`Yn`/`Ua`/`Uo`/`En`/…); protocol constants and framing; import/serve-time
validation wording; depth limits; frozen-helper structure/constants; inventory completeness;
PYZ/CArchive membership; `.pyd` count; ESC file; bundled-avatar hardcoded constants; version
strings (ws, tasks-vision); `.orig` byte-identity.

**Not re-examined (accepted from prior passes with spot checks only):** the full procedural mouth
SDF structure (never claimed as equation-level; unchanged by reconciliation); vendor-internal
three.js/MediaPipe behavior beyond decoded constants; the original audit's SHA-256 asar↔extracted
comparison (structurally consistent spot checks only); PE-header unsigned confirmation (audit
artifact relied on; independently plausible and non-material); the ~190-claim verification matrix
row-by-row (the 37 findings and 8 discrepancies derived from it were each traced to primary
evidence instead).

## Limitations

- All verification is static; no dynamic behavior was observed (consistent with the corpus's own
  declared constraint).
- Beautified-line citations remain bound to the current beautification pass; `.orig` copies remain
  canonical (re-verified byte-identical here).
- Opcode-level frozen-helper equivalence remains out of reach without a CPython 3.12 disassembler
  (see `unresolved-assessment.md` item 1 for a refinement of the reconciliation's residual claim).