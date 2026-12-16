# 19 — Baseline Readiness Assessment

Final consistency assessment of the requirements set (consolidated in Phase 2B; clarification
closure in Phase 2C), remaining approval gaps, deferred verification obligations, and readiness
for owner baseline freeze. **This document does not freeze the baseline; freezing is an owner
act.** The baseline candidate inventory is `20-baseline-freeze-candidate.md`.

## Consolidation summary

- All 13 owner decisions recorded authoritatively in `16-owner-approval-record.md`, including
  stipulations and approval boundaries.
- All four supplementary clarifications (Q-01..Q-04) approved and recorded in the doc 16
  supplementary section (Phase 2C); applied to REQ-INPUT-004, REQ-TRACK-007/013, REQ-ANIM-012,
  REQ-UI-012 and defect dispositions DEF-07/11/12. No provisional default remains active.
- All 126 original requirement identifiers preserved; 6 new identifiers added (REQ-AVATAR-014,
  REQ-RENDER-014, REQ-TRACK-018, REQ-OUTPUT-011, REQ-INPUT-007, REQ-NFR-015); 1 superseded
  (REQ-MODEL-008, preserved); 1 excluded-as-not-required (REQ-COMPAT-008). Total: 132.
  Per-requirement status: `17-requirement-dispositions.md`.
- All 19 defect dispositions re-reviewed against decisions: `11-defect-dispositions.md`.
- All 9 evidence limitations reassessed: `12-evidence-limitations.md`.
- All 8 compatibility dimensions reconciled: `10-compatibility.md`.
- Future candidates isolated from commitments: `18-future-candidates.md`.

## Consistency verification results

| Check | Result |
|---|---|
| All 13 decisions accurately recorded (incl. stipulations) | Pass — doc 16 mirrors the approved decision text; no decision weakened or expanded (spot-audited against the Phase 2B assignment wording). |
| All original identifiers accounted for | Pass — 126/126 present; only REQ-MODEL-008 marked superseded (preserved with rationale, not deleted). |
| New identifiers unique | Pass — 6 new IDs checked against the full 126-ID set; no collisions. |
| Approval statuses supported by explicit owner direction | Pass — every approved row in doc 17 cites the DEC(s) that authorize it; umbrella approvals cite DEC-01/02 (and DEC-11 for first-release inclusion) per the owner's stated decision structure. No requirement approved beyond decision extent. |
| No decision silently weakened/expanded | Pass — notable boundary retentions: DEC-06 measurement authorization is controlled-conditions-only and no measurement was performed; DEC-07 did not blanket-approve individual defect corrections (DEF-12 was resolved by explicit CLAR Q-02, not by the blanket permission); DEC-09 60 FPS recorded as provisional; DEC-11 enhanced accessibility not made mandatory. Phase 2C clarifications refine only their noted points. |
| All 19 defect dispositions reviewed | Pass — see doc 11 summary counts. |
| All 9 evidence limitations reassessed | Pass — see doc 12. |
| Compatibility dimensions consistent with decisions | Pass — doc 10 standards match DEC-03..08; no exact-compatibility claim made where a different standard was approved (C6 orientation, C3 approval defaults, C5 pixel-identity, C8 migration). |
| Initial release scope consistent across documents | Pass — docs 01, 08, 09, 16, 17, 18 state the same DEC-11 scope; decorative FX and expression functionality binding (REQ-RENDER-013, REQ-ANIM-010), standard accessibility binding, enhanced accessibility deferred. |
| Deferred candidates not represented as commitments | Pass — FC items have no REQ identifiers; doc 18 boundary rules. |
| Acceptance criteria observable and technology-independent | Pass — no criterion names a language, framework, rendering API, or output technology; mechanism-specific items are marked deferred to technology evaluation. |
| Traceability complete | Pass — doc 13 matrix extended with the 6 new rows; every requirement cites either research evidence or its owner-decision provenance. |
| Privacy | Pass — privacy scan over created/modified artifacts found no personal identifiers or absolute personal paths (path conventions per AGENTS.md). |
| Repository/reference integrity | Pass — only `requirements/` modified; `research/`, `audit/`, `reconciliation/`, `closure-audit/`, `final-corrections/`, reference distribution, and licensing files untouched; no reference binary executed; nothing committed. |

## Supplementary clarification questions — CLOSED (Phase 2C)

The four questions below were open during Phase 2B with recorded provisional defaults. All four
were resolved by explicit owner decision in Phase 2C and are recorded authoritatively in
`16-owner-approval-record.md` (supplementary section). No provisional default remains active;
this section is retained as a historical record of the questions and their closure.

| ID | Question (Phase 2B) | Affects | Approved outcome (Phase 2C) |
|---|---|---|---|
| Q-01 | DEF-11: retain the reference hotkey dispatch order (manifest custom toggles may shadow built-in digit maps) as default, or give built-ins precedence? | REQ-INPUT-004 | **Retain reference precedence** (DEF-11 retained; remappability per REQ-INPUT-007 unchanged; no built-in precedence or mandatory conflict resolution). |
| Q-02 | DEF-12: preserve the eye-open cap asymmetry (mapper 1.14 vs webcam mapping 1.18) or harmonize? | REQ-TRACK-007, REQ-TRACK-013 | **Preserve reference values** in their verified contexts (DEF-12 retained; not harmonized; not an error; UL-05 unaffected). |
| Q-03 | DEF-07: retain the reference "Demo Speech" label or rename? | REQ-ANIM-012 (label only) | **"Speech Animation Preview"** (DEF-07 corrected — approved intentional divergence; behavior preserved; no speech synthesis/TTS; historical terminology retained). |
| Q-04 | REQ-UI-012: should server-side settings persist across restarts, or remain session-scoped? | REQ-UI-012 | **Persist** applicable server-side configuration across restarts (intentional divergence; DEC-04 network posture preserved; no migration obligation; REQ-COMPAT-008 remains excluded; mechanism deferred to architecture). |

Recorded open sub-item (owner-acknowledged as unspecified, not a question): minimum OS versions
and additional CPU architectures (DEC-01) — must be pinned before platform implementation work.

## Deferred verification obligations

None of these blocks requirements approval; all block *acceptance* of the corresponding
criteria and are obligations of later phases:

1. **Controlled runtime reference baselines** (DEC-06 authorized; not performed): visual
   acceptance criteria (all VIS criteria), UL-07/UL-08 closure, REQ-COMPAT-001/005 acceptance.
2. **Performance benchmarking** (DEC-09): enforceable latency/frame-pacing/memory/GPU budgets
   for REQ-NFR-001..004, REQ-OUTPUT-006, REQ-AVATAR-012. Reference and native benchmarks;
   coexistence with streaming/gaming workloads considered.
3. **Protocol fixtures**: VTS-Mobile and iFacialMocap packet-format fixtures (corpus does not
   document UDP formats beyond bounds) — REQ-TRACK-003/004 interop acceptance.
4. **Platform interoperability tests**: per-platform frame-output consumption (OBS on Windows
   Spout2; chosen macOS/Linux mechanisms) — REQ-OUTPUT-011, REQ-COMPAT-006.
5. **Upstream documentation verification**: MediaPipe 4×4 matrix layout for physical head-pose
   axis semantics (UL-05) or authorized controlled runtime comparison — REQ-TRACK-006 axis
   mapping. Must not be fabricated.
6. **Implementation test phase**: all MAT/STATE/I/O/PROTO/WF criteria require the future test
   harness (no harness implemented in this phase).
7. **Technology evaluation**: output mechanisms, inference engine/landmarker selection
   (UL-04), signing/notarization/packaging (DEC-10), dependency license compatibility (DEC-10).

## Approval gaps

- **None.** All 132 requirements carry an approved status (107 binding; 17 deferred
  verification; 6 deferred numerical thresholds; 1 superseded; 1 excluded — doc 17). Q-01..Q-04
  are closed; no provisional default remains active; no requirement is blocked pending a
decision.
- Requirements approval is distinct from implementation acceptance: none of the deferred
  verification obligations below is a requirement-approval gap, and none may be read as
  acceptance of any criterion.

## Readiness conclusion

**Ready for owner baseline freeze with explicitly documented deferred verification.** The set is
internally consistent, fully traceable, decision-complete (13 principal decisions + 4
supplementary clarifications, all recorded in doc 16), and every approval status is
owner-supported. Deferred verification obligations (above) are documented in
`20-baseline-freeze-candidate.md` and do not block the freeze. Baseline freeze itself is an
owner action and has not been performed; the owner will explicitly authorize the freeze after
reviewing the committed closure results. The next authorized phase after freeze is technology
evaluation — not started by this assignment.