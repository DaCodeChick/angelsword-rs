# Research Reconciliation — AS Adventurer CutieLab v1.0.0

**Date:** 2026-12-16
**Task:** Reconcile the research corpus (`research/` docs 00–14) against the completed independent
audit (`audit/`), independently verifying every audit finding against primary evidence before
accepting it, correcting the research docs in place, and recording dispositions.

## Inputs

- **Reference distribution (immutable):** `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64`
- **Audit corpus (immutable):** `audit/` — README, 01-evidence-integrity, 03-claim-verification-matrix,
  04-mathematical-verification, 05-findings, 06-cross-document-discrepancies,
  07-unresolved-and-defect-reassessment, 08-reliability-assessment, plus `audit/artifacts/`
  (`pyz_toc.txt`, `spout_sender_frozen.pyc`) and `audit/tools/`.
- **Research corpus (correctable):** `research/00-index.md` … `research/14-research-summary.md`.
- **Work artifacts (correctable):** `work/beautified/` (beautified copies + `.orig` verbatim),
  `work/analysis/` (inventory, asar table).

## Starting state (recorded before any change)

- Git HEAD: `bceba5370b895396a93d31ae0cc12ecf0da5add6` ("Add independent distribution research audit");
  prior commit `46d3178` (audited research baseline).
- Working tree: clean (0 changes) at reconciliation start.
- **No commits or pushes were made** during this task; all changes remain in the working tree.

## Method

1. Read the entire audit corpus and enumerated every finding: **37 findings**
   (AUD-H1…H3, AUD-M1…M11, AUD-L1…L16, AUD-I1…I7) plus **8 cross-document discrepancies** (D-1…D-8).
2. **Independently re-verified every finding against primary evidence** (grep/sed/python against
   `work/beautified/*.js`, `main.cjs.orig`, `vbridgerServer.cjs.orig`, the immutable distribution,
   and the audit's own artifacts where the audit had produced new evidence, e.g. `pyz_toc.txt` and
   `spout_sender_frozen.pyc`). Auditor findings were treated as claims, not authority.
3. Applied corrections directly to `research/` docs, each marked inline as
   "corrected during reconciliation (audit AUD-…)" so provenance is preserved; prior claims that a
   correction supersedes are struck through where the doc previously used that convention.
4. Regenerated the one deficient evidence artifact (`work/analysis/inventory_full.txt`) with a
   provenance header; the original is recoverable from Git history at HEAD `bceba53`.
5. Constraints honored throughout: reference root and `audit/` untouched; no untrusted binaries or
   scripts executed (the frozen `.pyc` was analyzed via code-object introspection only, on the host
   interpreter, never executed); descriptive research only — no implementation planning, no code,
   no tech selection, no portability work; `~`-relative paths preserved.

## Verification outcomes at a glance

- **33 of 37 audit findings accepted** (accepted, several accepted-and-expanded with additional
  primary evidence the audit did not cite).
- **4 partially accepted** — AUD-H2 and AUD-L12 (the audit's *direction* is right, but its own spring
  count of 33 is wrong; the actual `new $e(` count is **35**), AUD-M6 (wording fix accepted; the
  SpoutGL sub-claim remains honestly Unresolved — nothing further is statically determinable),
  AUD-M11 (softening accepted; recorded as design-mitigation characterization).
- **0 findings rejected.** No audit finding was contradicted by primary evidence in a way that
  reverses it; two audit sample anchors were themselves slightly off and were corrected during
  re-anchoring (see `citation-verification.md`: `Mi()` is at 7322 not 7333; `Un` at 7384 not 7383).
- All 8 cross-document discrepancies (D-1…D-8) resolved by harmonizing the affected docs.
- The audit's own finding-total inconsistency (08-reliability "Incorrect: 14 (3H, 5M, 6L)") was
  reconciled by deriving counts directly from `05-findings.md` classifications — see
  `final-assessment.md` §3.

## Deliverable files

| File | Contents |
|---|---|
| `finding-dispositions.md` | Per-finding disposition (accepted / accepted-and-expanded / partially-accepted / rejected / unresolved), independent verification evidence, and where each correction landed. |
| `correction-matrix.md` | Old claim → new claim → trigger finding → primary-evidence citation, per corrected location. |
| `citation-verification.md` | Full re-anchoring of renderer citations (especially past line 7300), method, coverage, and the two audit anchor inaccuracies found. |
| `unresolved-findings.md` | Consolidated open items after reconciliation (incl. two new items surfaced by this pass). |
| `final-assessment.md` | Post-reconciliation confidence assessment, residual risk, and the derived finding-count reconciliation. |

## What changed in `research/`

All 15 docs were touched. The substantive corrections (details in `correction-matrix.md`):
MediaPipe head-pose formulas (doc 07), spring integrator semantics and 35-spring inventory
(docs 03/06/14), Spout transport policy and buffer handling (docs 03/05/09/11/12/14),
`An`/`Yn`/`Ua` class identities (docs 03/05/06), texture colorSpace/filtering and blending factors
(docs 04/05), Demo Speech behavior (docs 06/08/10/12), head-angle pipeline ordering (doc 07),
hotkey dispatch order and `-`→despair binding (docs 07/12), command-magic wire bytes (docs 00/09),
jump-velocity polarity (doc 06), PYZ vs CArchive membership (docs 00/01/09), `.pyd` count and ESC
filename (doc 01), auto-approve default and port fallback (docs 03/07/11), `cameraPresets`/
`baseOpacity` schema keys (doc 04), exploded-view default attribution (doc 05), PBO latency and
self-heal (docs 05/09/11), tasks-vision version resolved (docs 00/01/02/08/13), ws bundled version
(docs 00/02), inventory artifact regenerated (doc 01), full citation re-anchoring (all docs).