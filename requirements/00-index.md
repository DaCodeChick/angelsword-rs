# Requirements Index — angelsword-rs (AS Adventurer CutieLab re-engineering)

**Phase 2 deliverable: engineering requirements and scope definition. Draft — not an approved baseline.**

## Baseline and provenance

| Item | Value |
|---|---|
| Repository | `~/Documents/GitHub/angelsword-rs` |
| Requirements-phase starting revision | `14c3163dad307b18f6c8f620c4b938dbd155dbde` ("Add final acceptance verification"), clean working tree |
| Accepted research revision | `c16bea6a7e864b403f968476ec7d1bd842ebcf20` |
| Acceptance report revision | `14c3163dad307b18f6c8f620c4b938dbd155dbde` |
| Reference distribution (immutable) | `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64` |
| Research corpus | `research/` docs 00–14 (accepted by `final-acceptance.md`) |
| Historical records (immutable) | `audit/`, `reconciliation/`, `closure-audit/`, `final-corrections/` |

No file outside `requirements/` was created or modified during this phase. Nothing was committed.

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
| 14-owner-decisions.md | Consolidated owner decision register | DEC-* |
| 15-requirements-summary.md | Coverage, counts, readiness | — |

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
4. No product decision was made on the owner's behalf; all open product questions are in
   `14-owner-decisions.md` (DEC-*), and affected requirements are flagged **Decision required**.

## Classification vocabulary

Every requirement carries one classification:

| Classification | Meaning |
|---|---|
| **Reference-derived** | Directly supported by verified (or explicitly source-derived) reference behavior in the accepted corpus. Not automatically approved. |
| **Proposed** | Suggested engineering requirement not established by the reference. |
| **Owner-approved** | Explicitly authorized by the project owner. *(None as of this draft.)* |
| **Decision required** | Cannot be finalized without an owner decision (DEC-* cross-reference). |
| **Evidence limited** | Dependent on unresolved reference behavior (UL-* cross-reference). |

Approval status is tracked **separately** from classification: every requirement in this draft is
**Draft — pending owner review**, unless noted otherwise. A reference-derived classification means
"the reference did this"; it does not mean "angelsword-rs must do this".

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