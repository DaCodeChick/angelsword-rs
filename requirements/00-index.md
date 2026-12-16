# Requirements Index — angelsword-rs (AS Adventurer CutieLab re-engineering)

**Phase 2C deliverable: final clarification closure and baseline freeze candidate.**
All 13 principal owner decisions and all 4 supplementary clarifications (Q-01..Q-04) are approved
and recorded (`16-owner-approval-record.md`); per-requirement approval status is in
`17-requirement-dispositions.md`; the freeze candidate is `20-baseline-freeze-candidate.md`.
**Baseline freeze is an owner act** — see `19-baseline-readiness.md`.

## Baseline and provenance

| Item | Value |
|---|---|
| Repository | `~/Documents/GitHub/angelsword-rs` |
| Requirements-phase starting revision | `14c3163dad307b18f6c8f620c4b938dbd155dbde` ("Add final acceptance verification"), clean working tree |
| Phase 2B (consolidation) starting revision | `8a1b737979f19be35dac33790eb2181020c9df5f` ("Add engineering requirements documents"), clean working tree |
| Phase 2C (clarification closure) starting revision | `41d7ed6037ab94e4f2d693e836ced4e0f65dbed7` ("Consolidate approved requirements baseline"), clean working tree |
| Accepted research revision | `c16bea6a7e864b403f968476ec7d1bd842ebcf20` |
| Acceptance report revision | `14c3163dad307b18f6c8f620c4b938dbd155dbde` |
| Reference distribution (immutable) | `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64` |
| Research corpus | `research/` docs 00–14 (accepted by `final-acceptance.md`) |
| Historical records (immutable) | `audit/`, `reconciliation/`, `closure-audit/`, `final-corrections/` |

No file outside `requirements/` was created or modified during either phase. Nothing was committed.

## Document map

| Doc | Content | Requirement families |
|---|---|---|
| 01-product-scope.md | Product purpose, boundaries, scope categories | — |
| 02-avatar-and-assets.md | Avatar representation, manifest, model lifecycle | REQ-AVATAR |
| 03-rendering.md | Visual composition and camera behavior | REQ-RENDER |
| 04-animation-and-deformation.md | Springs, rig, expressions, motion semantics | REQ-ANIM |
| 05-tracking-and-input.md | Tracking sources, mapping, audio, hotkeys | REQ-TRACK, REQ-INPUT |
| 06-model-creation-and-import.md | Import, validation, security pipeline | REQ-MODEL |
| 07-frame-output-and-interoperability.md | Frame capture and output interoperability | REQ-OUTPUT |
| 08-interface-and-workflows.md | User workflows and control surface | REQ-UI |
| 09-runtime-and-nonfunctional.md | Runtime behavior and non-functional needs | REQ-RUNTIME, REQ-NFR |
| 10-compatibility.md | Compatibility dimensions | REQ-COMPAT |
| 11-defect-dispositions.md | Original defects and treatment decisions | DEF-* (→ DEC register) |
| 12-evidence-limitations.md | Unresolved evidence and engineering impact | UL-* |
| 13-traceability-matrix.md | Identifier → evidence → acceptance map | — |
| 14-owner-decisions.md | Consolidated owner decision register (all DECIDED; outcomes recorded) | DEC-* |
| 15-requirements-summary.md | Coverage, counts, readiness | — |
| 16-owner-approval-record.md | **Authoritative record of the 13 approved owner decisions + 4 supplementary clarifications (Q-01..04)**, incl. stipulations and approval boundaries | DEC-*, Q-* (authoritative) |
| 17-requirement-dispositions.md | **Requirement-by-requirement reconciliation and approval status** (132 identifiers) | — |
| 18-future-candidates.md | Deferred functionality (DEC-12) and partially deferred accessibility — non-committal register | FC-* |
| 19-baseline-readiness.md | Consistency assessment, clarification closures (Q-01..04), deferred verification obligations, freeze readiness | Q-* |
| 20-baseline-freeze-candidate.md | **Baseline freeze candidate inventory**: ASRS-REQ-BASELINE-CAND-01, counts, decisions, exclusions, change-control policy | ASRS-REQ-BASELINE-CAND-01 |

## Methodology

1. Every requirement is translated from the accepted research corpus (`research/00–14`), which was
   accepted by `final-acceptance.md` at revision `14c3163`. The research audit was **not** reopened;
   documented unresolved findings are treated as genuine evidentiary limits (doc 12 here).
2. Citations use the research corpus's own convention: `research/NN-*.md §S` plus, where a precise
   equation/constant matters, the primary-evidence anchor recorded in the corpus (beautified
   renderer-bundle line numbers, `main.cjs` / `vbridgerServer.cjs` / `spout_sender.py` lines).
3. Requirements are phrased in terms of **observable behavior**, not the reference implementation
   technologies (Electron, three.js, Python helper, minified class names). Where the reference's
   internal mechanism is mentioned, it is labeled as mechanism context, not obligation.
4. No product decision was made on the owner's behalf in Phase 2A; the owner then decided
   DEC-01..13 (Phase 2B) and the four supplementary clarifications Q-01..04 (Phase 2C) — all
   recorded in `16-owner-approval-record.md`. No clarification remains open.

## Classification vocabulary

Every requirement carries one classification:

| Classification | Meaning |
|---|---|
| **Reference-derived** | Directly supported by verified (or explicitly source-derived) reference behavior in the accepted corpus. Not automatically approved. |
| **Owner-decision derived** | Authority is an approved owner decision rather than the reference corpus (the six Phase 2B additions and the amendment clauses within amended requirements). |
| **Proposed** | Suggested engineering requirement not established by the reference. |
| **Owner-approved** | Explicitly authorized by the project owner (DEC-01..13, `16-owner-approval-record.md`). |
| **Decision required** | Cannot be finalized without an owner decision — *no requirement carries this status; all decision items (DEC-01..13, Q-01..04) are resolved*. |
| **Evidence limited** | Dependent on unresolved reference behavior (UL-* cross-reference). |

Approval status is tracked **separately** from classification and is authoritative in
`17-requirement-dispositions.md`: 107 approved — binding; 17 approved — deferred verification;
6 approved — deferred numerical thresholds; 1 superseded; 1 excluded — not required (of 132).

## Normative language

- **MUST** — mandatory within the stated requirement.
- **SHOULD** — recommended; deviation allowed with justification.
- **MAY** — optional.

Normative wording describes requirement content; it does not constitute owner approval.

## Evidence-class inheritance

The corpus distinguishes Verified / Source-derived / Inferred / Unresolved. This phase inherits that
distinction: "Verified" reference facts anchor Reference-derived requirements directly;
"Source-derived" facts anchor them with the caveat that no runtime observation was ever performed
(research/13 #7, #10 — see requirements/12 UL-07). No requirement claims runtime-observed reference
output, because none exists.

## Verification-method vocabulary

INS inspection · MAT mathematical test vectors · I/O deterministic input/output comparison ·
PROTO protocol conformance · STATE state-transition test · VIS visual comparison ·
WF workflow verification · PERF performance measurement (future) · STATIC-ASSET asset load/parse test.

Acceptance criteria that require running software are stated but deferred: this phase produced no
code or test harness.