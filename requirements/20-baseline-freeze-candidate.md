# 20 — Baseline Freeze Candidate

Baseline candidate inventory for explicit owner freeze authorization. **The baseline is not
frozen; this document is the candidate record the owner reviews before authorizing the freeze.**

## Identity

| Item | Value |
|---|---|
| Baseline candidate identifier | **ASRS-REQ-BASELINE-CAND-01** |
| Source revision | `41d7ed6037ab94e4f2d693e836ced4e0f65dbed7` (Phase 2B consolidation) + Phase 2C closure working tree (uncommitted at authoring time; commit hash to be recorded by the owner at freeze) |
| Prepared | Phase 2C — final clarification closure and baseline preparation |
| Authoritative approval record | `16-owner-approval-record.md` (13 principal decisions + 4 supplementary clarifications) |
| Requirement dispositions | `17-requirement-dispositions.md` |
| Readiness assessment | `19-baseline-readiness.md` |

## Requirements document inventory (21 documents)

| Doc | Content |
|---|---|
| 00-index.md | Index, provenance, classification vocabulary |
| 01-product-scope.md | Product purpose, boundaries, approved scope |
| 02-avatar-and-assets.md | REQ-AVATAR-001..014 |
| 03-rendering.md | REQ-RENDER-001..014 |
| 04-animation-and-deformation.md | REQ-ANIM-001..015 |
| 05-tracking-and-input.md | REQ-TRACK-001..018, REQ-INPUT-001..007 |
| 06-model-creation-and-import.md | REQ-MODEL-001..010 |
| 07-frame-output-and-interoperability.md | REQ-OUTPUT-001..011 |
| 08-interface-and-workflows.md | REQ-UI-001..014 |
| 09-runtime-and-nonfunctional.md | REQ-RUNTIME-001..006, REQ-NFR-001..015 |
| 10-compatibility.md | REQ-COMPAT-001..008 (8 dimensions) |
| 11-defect-dispositions.md | DEF-01..19 (all closed) |
| 12-evidence-limitations.md | UL-01..09 (all reassessed) |
| 13-traceability-matrix.md | Identifier → evidence → verification map |
| 14-owner-decisions.md | Decision register (all DECIDED, with outcomes) |
| 15-requirements-summary.md | Coverage, counts, readiness |
| 16-owner-approval-record.md | **Authoritative**: DEC-01..13 + CLAR Q-01..Q-04 |
| 17-requirement-dispositions.md | Per-requirement approval status |
| 18-future-candidates.md | FC-01..07 (non-committal register) |
| 19-baseline-readiness.md | Consistency assessment, deferred obligations |
| 20-baseline-freeze-candidate.md | This document |

## Requirement counts and approval distribution

**132 identifiers** (126 original preserved + 6 owner-decision-derived additions; no deletions,
no renumbering; REQ-MODEL-008 preserved as superseded).

| Status | Count |
|---|---|
| Approved — binding | 107 |
| Approved — deferred verification | 17 |
| Approved — deferred numerical thresholds | 6 |
| Superseded (REQ-MODEL-008) | 1 |
| Excluded — not required (REQ-COMPAT-008) | 1 |
| **Total** | **132** |

New identifiers (provenance: doc 17): REQ-AVATAR-014 (DEC-03), REQ-RENDER-014 (DEC-08),
REQ-TRACK-018 (DEC-04), REQ-OUTPUT-011 (DEC-05), REQ-INPUT-007 (DEC-11), REQ-NFR-015 (DEC-13).

## Principal owner decisions (all APPROVED — doc 16)

| DEC | Subject | Outcome (abridged) |
|---|---|---|
| DEC-01 | Target platforms | macOS + Windows + Linux; Apple Silicon macOS primary/first-stable; min OS versions & extra architectures unspecified (deferred sub-item) |
| DEC-02 | Compatibility ambition | Faithful re-engineering; documented improvements/corrections; no incidental constraints inherited; no blanket defect-correction authority |
| DEC-03 | Avatar asset compatibility | Backward-compatible extended format; reference packages load directly; documented extensions (REQ-AVATAR-014); forward compat not required |
| DEC-04 | Tracking interoperability | All three external integrations + local webcam/mic; network restricted by default; explicit connection approval by default (REQ-TRACK-018) |
| DEC-05 | Frame-output interoperability | Platform-appropriate broadcast output; Windows Spout2 retained; alpha + documented/verified orientation; orientation parity not required |
| DEC-06 | Visual fidelity & baseline | Faithful reproduction; pixel-identity not mandatory; controlled runtime measurements authorized (not performed); thresholds pending measurement |
| DEC-07 | Animation compatibility | Numerical fidelity as default contract; deterministic regression; corrections require documented review |
| DEC-08 | Capture/preview framing | Configurable framing; output-matching default; proportions preserved (REQ-RENDER-014) |
| DEC-09 | Performance targets | Provisional 60 FPS nominal (not a guarantee); continue while minimized/unfocused; enforceable budgets from benchmarking |
| DEC-10 | Licensing & distribution | MIT; third-party notices preserved; independent artwork; no bundled reference assets; public source + releases; signing/packaging deferred |
| DEC-11 | Initial release scope | Complete applicable approved feature set on Apple Silicon macOS: avatar/rendering/animation, all tracking, import, broadcast output, decorative FX & expressions, remappable hotkeys, pause control, standard desktop accessibility |
| DEC-12 | Future functionality | FC-01..06 deferred candidates; uncommitted; no speculative infrastructure |
| DEC-13 | Debugging & QA | Production diagnostics (REQ-NFR-015); dev/test-only QA controls; no advanced QA in production |

## Supplementary owner clarifications (all APPROVED — doc 16, Phase 2C)

| Q | Subject | Approved outcome | Applied to |
|---|---|---|---|
| Q-01 | Hotkey dispatch precedence | Retain reference precedence (manifest shadowing included); remappability remains mandatory | DEF-11 Retain; REQ-INPUT-004/007 |
| Q-02 | Eye-open cap asymmetry | Preserve 1.14 (mapper) and 1.18 (webcam mapping) in verified contexts; not harmonized | DEF-12 Retain; REQ-TRACK-007/013 |
| Q-03 | Speech animation label | "Speech Animation Preview" replaces "Demo Speech"; behavior preserved; no TTS | DEF-07 Correct; REQ-ANIM-012, REQ-UI-007 |
| Q-04 | Settings persistence | Applicable server-side configuration persists across restarts; DEC-04 posture preserved; no migration | REQ-UI-012; REQ-COMPAT-008 remains excluded |

## Final defect disposition counts (all 19 closed — doc 11)

| Disposition | Count | Items |
|---|---|---|
| Correct — approved | 6 | DEF-03, DEF-06, DEF-07, DEF-10, DEF-14, DEF-17 |
| Retain (approved) | 4 | DEF-05, DEF-11, DEF-12, DEF-13 |
| Correction permitted (non-binding) | 1 | DEF-19 |
| Deferred (to technology evaluation) | 1 | DEF-04 |
| Inapplicable | 1 | DEF-16 |
| N/A (internal/cosmetic) | 6 | DEF-01, DEF-02, DEF-08, DEF-09, DEF-15, DEF-18 |
| **Total** | **19** | |

## Remaining evidence limitations (doc 12 — none blocks requirements approval)

UL-01 (frozen-helper opcodes; technology-evaluation relevance) · UL-02 (SpoutGL orientation —
no longer blocking any compatibility claim) · UL-03 (unshipped audit tags; provenance only) ·
UL-04 (landmarker provenance; technology evaluation) · UL-05 (matrix layout / physical head-pose
axes — still blocks axis semantics; must not be fabricated) · UL-06 (stray file origin) ·
UL-07 (no runtime observation ever performed — acceptance-gating until baselines captured) ·
UL-08 (mouth shader visual completeness — subset of UL-07) · UL-09 (extraction path variance).

## Deferred verification obligations (approval ≠ acceptance)

1. Controlled runtime reference measurements (DEC-06 authorized; controlled conditions; not performed).
2. Visual acceptance baseline establishment and comparison-criteria agreement (all VIS criteria; REQ-COMPAT-001/005 acceptance).
3. Performance benchmarking and resource-budget establishment (DEC-09; nominal 60 FPS remains provisional; no invented thresholds).
4. UDP protocol fixtures (VTS-Mobile, iFacialMocap) — REQ-TRACK-003/004 interop acceptance.
5. Platform-specific output interoperability verification (REQ-OUTPUT-011; REQ-COMPAT-006).
6. Physical head-pose axis interpretation verification (UL-05; upstream documentation or authorized controlled measurement).
7. Deterministic mathematical and state regression testing (all MAT/STATE/I/O/PROTO/WF criteria; test harness not yet built).
8. Technology evaluation obligations (output mechanisms, inference engine/landmarker selection, signing/notarization/packaging, dependency license compatibility).

## Initial stable release scope (DEC-11 — binding)

Complete applicable approved reference feature set on **Apple Silicon macOS**: all applicable
approved avatar functionality; rendering and animation functionality; all approved tracking
integrations (VTS-plugin, VTS Mobile, iFacialMocap, webcam, mic); approved model import
workflows; approved broadcast output capabilities (platform-appropriate, DEC-05); original
decorative effects and expression functionality; user-remappable hotkeys; user-facing animation
pause control; standard desktop accessibility (keyboard navigation, accessible control labels,
readable interface design). Windows and Linux follow per DEC-01; simultaneous initial releases
not required.

## Explicit exclusions and deferred functionality

- **Excluded (no obligation)**: settings migration from the original application (REQ-COMPAT-008);
  exact reference-orientation reproduction; pixel-identical visual output; reference artwork or
  branding in any artifact; automatic connection approval by default; advanced QA interfaces in
  production builds.
- **Deferred candidates (FC-01..06, uncommitted)**: avatar/rig editor; AI-assisted creation;
  TTS/speech synthesis; plugins/scripting; multiple simultaneous avatars; additional tracking
  sources. Enhanced accessibility (FC-07) partially deferred — not a mandatory acceptance
  criterion. Each requires separate analysis and authorization before implementation.
- **Deferred sub-items**: minimum OS versions and additional CPU architectures (pin before
  platform work); settings persistence mechanism (architecture); extension versioning/schema
  (architecture).

## Remaining approval gaps

**None.** All 132 requirements carry an approved status; all 13 principal decisions and all 4
supplementary clarifications are recorded and applied; all 19 defect dispositions and all 9
evidence limitations are closed/reassessed with recorded positions. The owner-acknowledged
unspecified sub-items (min OS versions, extra architectures) are recorded deferrals, not gaps.

## Baseline change-control policy (proposed for owner adoption at freeze)

Once the owner authorizes the freeze, this baseline becomes controlled. Any change to a frozen
product requirement MUST follow this policy:

1. **Documented justification**: a written rationale identifying the triggering evidence, owner
   direction, or defect discovery that necessitates the change.
2. **Affected identifiers**: every affected requirement, defect disposition, compatibility
   dimension, and decision entry listed by stable identifier.
3. **Traceability updates**: the traceability matrix (doc 13), dispositions (doc 17), approval
   record (doc 16), and any affected subsystem document updated in the same change.
4. **Owner approval**: consequential changes to frozen product requirements (scope, normative
   obligations, compatibility standards, acceptance criteria, decision entries) require explicit
   owner authorization *before* incorporation; non-consequential editorial corrections may be
   applied with documentation.
5. **Record integrity**: historical research/audit/reconciliation records and the reference
   distribution are never modified by baseline changes; superseded requirement identifiers are
   preserved, never deleted or renumbered.
6. **Revision trace**: each accepted baseline change is recorded with its authorizing decision
   reference in doc 16 (amendment entries per its record-keeping rules) and reflected in this
   document's identity table.

## Readiness conclusion

**Ready for owner baseline freeze with explicitly documented deferred verification.** All
approval gaps are closed; all verification deferrals are documented above and in doc 19. The
owner will explicitly authorize the freeze after reviewing the committed closure results; this
document does not declare the baseline frozen.