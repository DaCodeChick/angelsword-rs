# 15 — Requirements Summary and Readiness (Phase 2B)

## Coverage against the accepted research corpus

All 15 accepted research documents remain covered; the coverage table of the Phase 2A draft is
unchanged in substance (each research doc contributed to at least one requirement family or
limitation entry — see `git` history of this document at revision `8a1b737` for the table).
Phase 2B added six owner-decision-derived requirements whose provenance is the decision record
(`16-owner-approval-record.md`) rather than the corpus, by design.

## Requirement counts (Phase 2B)

126 original identifiers preserved + 6 new = **132** total. Per-requirement approval status is
authoritative in `17-requirement-dispositions.md`; evidence classification is preserved from
Phase 2A and kept separate from approval.

| Family | Total | Approved — binding | Approved — deferred verification | Approved — deferred numerical thresholds | Superseded | Excluded |
|---|---|---|---|---|---|---|
| REQ-AVATAR | 14 | 8 | 5 | 1 | — | — |
| REQ-RENDER | 14 | 9 | 5 | — | — | — |
| REQ-ANIM | 15 | 14 | 1 | — | — | — |
| REQ-TRACK | 18 | 16 | 2 | — | — | — |
| REQ-INPUT | 7 | 7 | — | — | — | — |
| REQ-MODEL | 10 | 9 | — | — | 1 | — |
| REQ-OUTPUT | 11 | 10 | — | 1 | — | — |
| REQ-UI | 14 | 14 | — | — | — | — |
| REQ-RUNTIME | 6 | 6 | — | — | — | — |
| REQ-NFR | 15 | 11 | — | 4 | — | — |
| REQ-COMPAT | 8 | 6 | 1 | — | — | 1 |
| **Total** | **132** | **110** | **14** | **6** | **1** | **1** |

- **Deferred verification** = acceptance depends on controlled reference measurements, external
  protocol fixtures, or platform interoperability testing not yet performed (docs 12, 19).
- **Deferred numerical thresholds** = DEC-09 benchmarking pending; no threshold invented.
- **Superseded**: REQ-MODEL-008 (DEC-01 desktop scope; preserved, not deleted).
- **Excluded**: REQ-COMPAT-008 (settings compatibility not required; recorded).
- One approved requirement (REQ-UI-012) carries an open minor sub-question (Q-04).
- New identifiers: REQ-AVATAR-014, REQ-RENDER-014, REQ-TRACK-018, REQ-OUTPUT-011,
  REQ-INPUT-007, REQ-NFR-015 (provenance table in doc 17).

Non-requirement registers: 19 defect dispositions (all reviewed, doc 11), 9 evidence
limitations (all reassessed, doc 12), 13 owner decisions (all approved, docs 14/16),
7 future candidates (FC-01..07, doc 18), 4 clarification questions (Q-01..04, doc 19).

## Approval status

- **130 of 132 requirements carry an approved status** (110 binding; 14 with deferred
  verification; 6 with deferred numerical thresholds). Approval extends only as far as the cited
  owner decision supports; no reference-derived requirement was blanket-approved.
- Five defect corrections are approved on specific decision bases (DEF-03/DEC-10, DEF-06/DEC-08,
  DEF-10/DEC-13, DEF-14/DEC-04, DEF-17/DEC-13); the general DEC-02 permission was **not**
  treated as blanket approval — three individual dispositions remain open questions (Q-01..03).
- No requirement is blocked pending a decision: the four open questions (Q-01..Q-04) adjust
  values/labels within approved requirements and carry recorded provisional defaults
  (`19-baseline-readiness.md`).

## Outstanding owner items

- **Clarification questions**: Q-01 (DEF-11 default hotkey dispatch order), Q-02 (DEF-12
  eye-open cap symmetry), Q-03 (DEF-07 Demo Speech label), Q-04 (server-settings persistence).
- **Owner-acknowledged unspecified sub-items**: minimum OS versions, additional CPU architectures
  (DEC-01) — pinned before platform implementation work.
- Nothing else remains open at the decision level; DEC-01..13 are all approved and recorded.

## Evidence limitations affecting subsequent phases (post-reassessment, doc 12)

- **UL-07/UL-08**: authorization obtained (DEC-06 controlled measurements); baselines **not yet
  captured** — all VIS criteria and perceptual compatibility acceptance remain deferred.
- **DEC-09 benchmarking**: not performed — no enforceable performance numbers exist.
- **UL-05**: still blocks physical head-pose axis semantics (upstream docs or controlled
  measurement); must not be fabricated.
- **UL-02**: no longer blocks any compatibility claim (DEC-05); orientation contract obligation
  remains.
- **UL-04, UL-01**: relevant to technology evaluation only.

## Verification results for this deliverable

- Identifier uniqueness: 132 IDs checked; the 6 new IDs do not collide with any original.
- Traceability: every requirement cites research evidence or its owner-decision provenance
  (doc 13 matrix, extended).
- Privacy scan and repository integrity: performed at completion (reported separately);
  `research/`, `audit/`, `reconciliation/`, `closure-audit/`, `final-corrections/`, the
  reference distribution, and licensing files untouched; only `requirements/` modified;
  nothing committed.
- Cross-document consistency: DEC-01..13 outcomes consistent across docs 01, 08, 09, 10, 11,
  12, 14, 16, 17, 19; initial-release scope consistent (DEC-11); deferred candidates carry no
  requirement identifiers.

## Readiness for project-owner baseline review

**Ready for baseline freeze with explicitly documented deferred verification**, subject to owner
confirmation — see `19-baseline-readiness.md` for the full assessment, the deferred verification
obligations, and the four non-blocking clarification questions. Baseline freeze is an owner act;
the next authorized phase after freeze is technology evaluation (not started).