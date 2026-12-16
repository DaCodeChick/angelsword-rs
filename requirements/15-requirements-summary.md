# 15 — Requirements Summary and Readiness

## Coverage against the accepted research corpus

All 15 accepted research documents are covered; each contributed to at least one requirement family
or limitation entry:

| Research doc | Covered by |
|---|---|
| 00 index | Baseline revisions (00-index), evidence-class inheritance, component context |
| 01 distribution inventory | DEC-01/DEC-10 context, REQ-NFR-013/014, DEF-01/02 |
| 02 dependencies & licensing | REQ-NFR-011, REQ-NFR-014, DEF-03, DEC-10 |
| 03 architecture | REQ-RUNTIME-001..005, REQ-AVATAR-011/012, REQ-UI-001/011/012, REQ-NFR-008 |
| 04 avatar representation | REQ-AVATAR-001..013, REQ-MODEL-002 |
| 05 rendering pipeline | REQ-RENDER-001..013, REQ-OUTPUT-001/003/008 |
| 06 animation & deformation | REQ-ANIM-001..015 |
| 07 tracking & input | REQ-TRACK-001..017, REQ-INPUT-001..006 |
| 08 model creation & AI | REQ-MODEL-001..010, requirements/06 AI inventory, REQ-NFR-009 |
| 09 frame output & Spout | REQ-OUTPUT-001..010 (incl. transport record) |
| 10 interface & workflows | REQ-UI-001..014 |
| 11 runtime & resources | REQ-RUNTIME-001..006, REQ-NFR-003..006 |
| 12 observed defects | requirements/11 (DEF-01..19, 1:1) |
| 13 unresolved findings | requirements/12 (UL-01..09) |
| 14 research summary | Scope and inventory cross-checks (requirements/01) |

## Requirement counts

Primary classification per requirement (flags noted in 13-traceability-matrix do not change the
primary count; mixed requirements are counted under their dominant classification with the mix
noted in the matrix):

| Family | Total | Reference-derived | Proposed | Decision required | Evidence limited |
|---|---|---|---|---|---|
| REQ-AVATAR | 13 | 12 | 0 | 1 | 0 |
| REQ-RENDER | 13 | 12 | 1 | 0 | 0 |
| REQ-ANIM | 15 | 13 | 2 | 0 | 0 |
| REQ-TRACK | 17 | 13 | 0 | 3 | 1 |
| REQ-INPUT | 6 | 6 | 0 | 0 | 0 |
| REQ-MODEL | 10 | 7 | 2 | 1 | 0 |
| REQ-OUTPUT | 10 | 9 | 0 | 0 | 1 |
| REQ-UI | 14 | 14 | 0 | 0 | 0 |
| REQ-RUNTIME | 6 | 5 | 0 | 1 | 0 |
| REQ-NFR | 14 | 5 | 6 | 2 | 1 |
| REQ-COMPAT | 8 | 0 | 0 | 8 | 0 |
| **Total** | **126** | **96** | **11** | **16** | **3** |

Plus non-requirement registers: 19 defect dispositions (DEF-01..19), 9 evidence limitations
(UL-01..09), 13 owner decisions (DEC-01..13).

Many reference-derived requirements carry decision *flags* (e.g. REQ-RENDER-009 → DEC-06,
REQ-TRACK-001 → DEC-04): their content is reference-verified, but their binding force or constants
depend on the referenced DEC.

## Approval status

- **Owner-approved requirements: 0.** Every requirement is **Draft — pending owner review**.
- Reference-derived classification asserts reference behavior only; no requirement is an approved
  project obligation until the owner reviews and the applicable DEC entries resolve.
- No proposed requirement has been represented as approved anywhere in this set.

## Outstanding owner decisions

**13 open decisions** (DEC-01..DEC-13, requirements/14). Blocking hierarchy:

1. **DEC-02** (compatibility ambition) — umbrella for COMPAT dimensions.
2. **DEC-06(2)** (baseline authorization) — gates every visual/perceptual acceptance criterion
   (UL-07); without it, no visual compatibility claim can ever be accepted.
3. **DEC-05** (frame-output interoperability) — defines the product's core deliverable contract.
4. **DEC-04** (tracking interop + server posture), **DEC-01** (platform) — major scope levers.
5. DEC-03, DEC-07, DEC-08, DEC-09, DEC-10, DEC-11, DEC-12, DEC-13 — refinements and policy.

## Evidence limitations affecting subsequent phases

- **UL-07** (nothing was ever executed): blocks all VIS/PERF acceptance criteria and any perceptual
  compatibility claim until DEC-06(2) resolves.
- **UL-02** (SpoutGL boolean semantics): blocks reference-matching frame-orientation claims;
  resolved for angelsword-rs by defining an explicit orientation contract (REQ-OUTPUT-004).
- **UL-05** (MediaPipe matrix layout): blocks physical head-pose axis semantics; resolvable via
  upstream documentation or runtime comparison; blocks architecture-phase axis mapping.
- **UL-04** (landmarker provenance), **UL-01** (frozen-helper opcodes), **UL-03/06/09**: do not
  block requirements or near-term architecture (see requirements/12 table).

## Verification results for this deliverable

- Identifier uniqueness: verified programmatically across all documents (see completion report).
- Traceability: every reference-derived requirement cites a research document; precise equations/
  constants retain primary anchors in 13-traceability-matrix.
- Privacy scan and repository integrity check: performed at completion (reported separately;
  reference distribution, `research/`, `audit/`, `reconciliation/`, `closure-audit/`,
  `final-corrections/` untouched; only `requirements/` created; nothing committed).
- Cross-document consistency: identifiers, decision cross-references, and defect/UL mappings
  cross-checked; DEF-10 row updated to reference DEC-13.

## Readiness for project-owner requirements review

**Ready for review as a draft.** Recommended review order: 14 (decisions) → 01 (scope) →
10 (compatibility) → 11/12 (defects/limitations) → subsystem docs. After DEC resolution, the next
authorized phase may be: (a) requirements baseline freeze, then (b) technology evaluation — neither
of which this assignment performed.