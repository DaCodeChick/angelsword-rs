# 16 — Owner Approval Record (Authoritative)

Authoritative record of the project owner's decisions on the Phase 2 requirements draft.
All thirteen decisions (DEC-01..DEC-13, register: `14-owner-decisions.md`) were explicitly
approved by the project owner during requirements review (Phase 2B), and the four supplementary
clarifications (Q-01..Q-04) were approved during Phase 2C — see the supplementary section below.
This document is the
authoritative statement of each decision, its stipulations, and its approval boundaries.
Where this record and any earlier draft wording conflict, this record governs.

- Recorded at: Phase 2B consolidation, starting revision `8a1b737` (clean working tree).
- Requirement-level approval consequences are tabulated in `17-requirement-dispositions.md`.
- Approval boundaries recorded below are binding: a decision does not authorize anything
  outside its stated stipulations.

---

## DEC-01 — Target platforms — APPROVED

**Decision**: Support macOS, Windows, and Linux. Apple Silicon macOS is the primary development
and initial stable release target. Windows and Linux are eventual supported platforms;
simultaneous initial releases are not required.

**Stipulations and boundaries**:
- Minimum OS versions and additional CPU architectures remain **unspecified** (recorded open
  sub-item, not a blocker; must be pinned before platform implementation work).
- The architecture must accommodate eventual cross-desktop support without premature
  implementation of every platform backend (architectural concern; noted for the architecture
  phase, not a requirements obligation here).
- Does not decide packaging, signing, or update mechanisms (deferred by DEC-10).

**Consequences**: REQ-NFR-013 binding; REQ-MODEL-008 session-only host path is inapplicable
(defect DEF-16 closed as inapplicable); Spout2 is a Windows-scope mechanism within DEC-05.

## DEC-02 — Overall compatibility ambition — APPROVED

**Decision**: Faithful re-engineering. Preserve original functionality, mathematical behavior,
visual characteristics, and avatar asset compatibility. Permit deliberate improvements and
defect corrections. Do not inherit incidental implementation constraints. Document intentional
behavioral divergences.

**Stipulations and boundaries**:
- Specific compatibility decisions (DEC-03..08) refine this overarching decision.
- This decision does **not** independently authorize every possible defect correction; each
  defect disposition still requires its own decision basis (see `11-defect-dispositions.md`).
- Does not authorize settings migration or exact UI visual reproduction (no authorization
  exists for either; recorded as not required).

## DEC-03 — Avatar asset compatibility — APPROVED

**Decision**: Backward-compatible extended format. Existing reference-format avatar packages
must load directly without mandatory conversion. Preserve established manifest, layer, rig,
sprite, and camera-preset semantics. Permit documented angelsword-rs format extensions.

**Stipulations and boundaries**:
- Extensions must not compromise compatibility with existing reference-format packages.
- Compatibility of newly extended packages with the original application is **not** a
  requirement.
- Extension versioning and schema implementation are deferred to architecture design.
- Asset redistribution is governed by DEC-10 (no reference artwork ships).
- Resolves REQ-AVATAR-005 (semantic vocabulary inherited as part of the format contract) and
  drives new REQ-AVATAR-014 (documented extensions).

## DEC-04 — External tracking interoperability — APPROVED

**Decision**: Retain local webcam and microphone input. Support all three established external
tracking integrations: VBridger / VTube Studio plugin protocol, VTube Studio Mobile, and
iFacialMocap.

**Stipulations and boundaries**:
- Network accessibility must be configurable and **restricted by default**.
- Connection approval must be **explicit by default** where supported by the applicable
  protocol. Automatic approval by default is an intentional divergence from the reference
  (closes DEF-14 as corrected).
- Protocol-specific authorization and source-validation behavior must be defined during
  architecture planning.
- Do not assume connectionless protocols (UDP sources) possess connection-approval semantics
  identical to connection-oriented protocols.

## DEC-05 — Frame-output interoperability — APPROVED

**Decision**: Provide platform-appropriate broadcast interoperability. Support transparent
avatar frame output to OBS and compatible compositing applications on all supported desktop
platforms. Retain Windows Spout2 compatibility. Provide suitable platform-specific output
capabilities on macOS and Linux. Preserve correct alpha semantics. Define, document, and verify
correct frame orientation.

**Stipulations and boundaries**:
- Exact reproduction of incidental reference orientation transformations is **not** required;
  the unresolved SpoutGL orientation parameter (UL-02) is **not** a blocking compatibility
  requirement.
- Specific output technologies remain deferred to technology evaluation.
- Drives new REQ-OUTPUT-011 (platform-appropriate output) and releases REQ-OUTPUT-004 from
  reference-parity obligations to a self-consistent define-test-document contract.

## DEC-06 — Visual fidelity and reference baseline — APPROVED

**Decision**: Faithful visual reproduction. Preserve established visual characteristics, layer
composition, deformation, rendering semantics, texture sampling, transparency, and color
behavior. Permit documented corrections and platform-dependent numerical differences.
Pixel-identical output is not mandatory where differences are visually immaterial.

**Stipulations and boundaries**:
- The owner authorizes obtaining **controlled runtime reference measurements and visual
  comparisons** for future engineering validation.
- This authorization is limited to appropriately controlled conditions that preserve the
  immutable reference distribution. It is **not** authorization for unrestricted execution of
  reference binaries.
- Reference binaries were **not** executed during requirements consolidation; no baseline
  measurements exist yet and none may be invented.
- Visual acceptance thresholds remain dependent upon actual measurements and appropriate
  comparison criteria — they are not established by this decision.

## DEC-07 — Animation behavior compatibility — APPROVED

**Decision**: Numerical fidelity with deliberate corrections. Preserve verified equations,
constants, units, coordinate conventions, spring dynamics, coupling behavior, interpolation,
smoothing, clamps, update ordering, and state transitions. Use the accepted research
mathematics as the default behavioral contract. Establish deterministic mathematical
regression verification. Permit documented defect corrections and explicitly approved
behavioral improvements.

**Stipulations and boundaries**:
- Do not substitute approximate mathematics merely for implementation convenience.
- Numerical tolerances and **individually unresolved defect dispositions remain subject to
  appropriate review** (e.g. DEF-12 eye-open cap asymmetry is still pending; see Q-02 in
  `19-baseline-readiness.md`).

## DEC-08 — Capture and preview framing — APPROVED

**Decision**: Configurable framing with output-matching default. The preview must represent the
broadcast composition by default. Permit independent preview and capture framing. Support
configurable fit, crop, and letterbox behavior. Preserve intended avatar proportions across
different aspect ratios. Make framing differences predictable to the user.

**Stipulations and boundaries**:
- This intentionally improves the reference's default framing behavior (closes DEF-06 as
  corrected) while retaining independent framing capability.
- Drives new REQ-RENDER-014 and amends REQ-RENDER-010.

## DEC-09 — Performance and resource targets — APPROVED

**Decision**: Provisional targets refined through benchmarking. Nominal output target: 60 FPS.
Maintain tracking, animation, rendering, and broadcast output while broadcasting, even when
minimized or unfocused. Benchmark the reference and subsequent native builds. Establish
enforceable latency, frame-pacing, memory, and GPU resource budgets from empirical results.
Consider coexistence with streaming and gaming workloads.

**Stipulations and boundaries**:
- The nominal frame-rate target is **not** an unconditional guarantee across all hardware,
  output resolutions, or avatar complexities.
- Do not invent hard resource ceilings or latency guarantees; none exist yet.
- Benchmarking presupposes the DEC-06 controlled-measurement authorization and has not been
  performed.

## DEC-10 — Licensing and distribution — APPROVED

**Decision**: Project license: MIT. Preserve applicable third-party licenses, copyright
notices, and attribution (closes DEF-03 as corrected). Use independent artwork and branding.
Accept compatible user-supplied avatar packages. Do not bundle unauthorized reference artwork
or proprietary resources. Provide public source distribution and platform-appropriate
downloadable application releases. Dependency licensing compatibility must be evaluated before
adoption.

**Stipulations and boundaries**:
- Signing, notarization, packaging technologies, and release channels remain deferred.
- Repository licensing files were not modified during this consolidation.

## DEC-11 — Initial release scope — APPROVED

**Decision**: Deliver the complete applicable approved reference feature set on Apple Silicon
macOS before the first stable public release. Windows and Linux support follow according to
DEC-01. The initial stable release MUST include:
1. All applicable approved avatar functionality.
2. All applicable approved rendering and animation functionality.
3. All approved tracking integrations (DEC-04 set).
4. Approved model import workflows.
5. Approved broadcast output capabilities.
6. Original decorative effects and expression functionality (REQ-RENDER-013, REQ-ANIM-010 are
   in scope; the "owner may drop" option is closed).
7. User-remappable hotkeys (new REQ-INPUT-007; closes the remappability question on
   REQ-INPUT-004).
8. User-facing animation pause control (REQ-RUNTIME-001 pause capability becomes a shipping UI
   control, not debug-only).
9. Standard desktop accessibility: keyboard navigation, accessible control labels, readable
   interface design (REQ-NFR-012 becomes binding at this standard).

**Stipulations and boundaries**:
- Enhanced accessibility is partially deferred (register: `18-future-candidates.md`); enhanced
  accessibility features are **not** mandatory initial-release acceptance criteria. Consider
  them during future architecture/UI planning; avoid unnecessary architectural barriers.
- Internal development milestones may deliver subsets without reducing the approved first
  stable release scope.

## DEC-12 — Future functionality — APPROVED (as deferred register)

**Decision**: Record as deferred future candidates (register `18-future-candidates.md`,
FC-01..FC-06): integrated avatar and rig editor; AI-assisted avatar creation; speech synthesis
/ TTS integration; plugin and scripting support; multiple simultaneous avatars; additional
tracking sources.

**Stipulations and boundaries**:
- Not committed implementation requirements; not first-release dependencies.
- Each candidate requires separate requirements analysis and authorization before
  implementation.
- Do not introduce speculative abstractions, dependencies, or infrastructure solely to
  accommodate these possibilities.

## DEC-13 — Debugging and QA — APPROVED

**Decision**: Production diagnostics with development-only QA controls (closes DEF-10 as
corrected). Production builds must expose useful runtime statistics, tracking status, output
status, and troubleshooting information (new REQ-NFR-015; supports REQ-UI-011/013).
Development and test builds must support deterministic stepping, controlled input injection,
state inspection, and mathematical verification (REQ-NFR-010, REQ-RUNTIME-003,
REQ-MODEL-009). Advanced QA manipulation interfaces must not be exposed in production builds.

**Stipulations and boundaries**:
- Diagnostic output must comply with project privacy requirements (AGENTS.md; REQ-NFR-009).
- This intentionally corrects the reference application's ungated production QA exposure.

---

# Supplementary Owner Clarifications (Phase 2C) — APPROVED

Four focused clarification questions (Q-01..Q-04), recorded as open during Phase 2B in
`19-baseline-readiness.md`, were resolved by explicit owner decision in Phase 2C. They are
**supplementary** to DEC-01..13: they refine those decisions at the points noted and neither
weaken nor expand any principal decision. The original question identifiers Q-01..Q-04 are
preserved.

## CLAR (Q-01) — Hotkey dispatch precedence — APPROVED

- **Original question**: Q-01 (DEF-11 — default hotkey dispatch order).
- **Approved decision**: **Retain reference precedence.** The reference hotkey dispatch order is
  the default behavior, including the ability of custom manifest hotkeys to shadow built-in digit
  bindings. User-remappable hotkeys remain mandatory (REQ-INPUT-007, DEC-11).
- **Affected requirements**: REQ-INPUT-004 (default dispatch precedence confirmed as drafted);
  REQ-INPUT-007 (remappability unchanged); REQ-UI-006 (labels reflect remapped bindings).
- **Affected defect disposition**: DEF-11 — **Retain (approved)**: intentionally retained
  reference behavior; not a correction.
- **Approval boundaries**: Do not introduce built-in precedence or mandatory conflict-resolution
  behavior as an unapproved product requirement.
- **Compatibility implications**: Input-behavior compatibility with the reference is preserved at
  the default binding set; remappability is an approved workflow improvement layered on top.

## CLAR (Q-02) — Eye-open cap asymmetry — APPROVED

- **Original question**: Q-02 (DEF-12 — mapper cap 1.14 vs webcam-mapping cap 1.18).
- **Approved decision**: **Preserve reference values.** The mapper cap 1.14 and webcam mapping cap
  1.18 are preserved in their respective verified contexts. The values are **not** harmonized and
  the asymmetry is **not** reinterpreted as an implementation error requiring correction.
- **Affected requirements**: REQ-TRACK-007 (webcam mapping, 1.18) and REQ-TRACK-013 (mapper
  curve, 1.14) — both binding as drafted; deterministic regression vectors must encode both
  values in their respective contexts.
- **Affected defect disposition**: DEF-12 — **Retain (approved)**: intentionally retained
  numerical behavior; original mathematical evidence and provenance preserved.
- **Approval boundaries**: Does not resolve unrelated evidence limitations concerning physical
  head-pose axis semantics (UL-05 remains open for that purpose).
- **Compatibility implications**: Numerical fidelity (DEC-07) is strengthened: both verified
  constants are part of the frozen behavioral contract.

## CLAR (Q-03) — Speech animation feature label — APPROVED

- **Original question**: Q-03 (DEF-07 — "Demo Speech" label).
- **Approved decision**: The user-facing label is **"Speech Animation Preview"**, replacing the
  reference label "Demo Speech". The underlying speech animation simulation behavior is
  preserved; the feature produces no synthesized speech or audio.
- **Affected requirements**: REQ-ANIM-012 (label amended; formulas and cycle behavior unchanged);
  REQ-UI-007 (control label).
- **Affected defect disposition**: DEF-07 — **Correct — approved**: approved intentional
  divergence (label correction).
- **Approval boundaries**: Do not introduce speech synthesis, TTS integration, or new animation
  behavior (TTS remains deferred candidate FC-03). Historical research descriptions retain the
  original reference terminology.
- **Compatibility implications**: None — label text is not a compatibility surface (as recorded
  in Phase 2B); behavioral compatibility of the viseme cycle is unaffected.

## CLAR (Q-04) — Settings persistence — APPROVED

- **Original question**: Q-04 (REQ-UI-012 — server-side settings persistence).
- **Approved decision**: **Persist settings across application restarts.** Applicable server-side
  configuration — including tracking ports and output sender names — persists across restarts,
  replacing the reference's session-scoped behavior with persistent application configuration.
- **Affected requirements**: REQ-UI-012 (amended: all enumerated settings, including applicable
  server-side configuration, persist across restarts).
- **Affected defect dispositions**: none directly (the reference session-scoped behavior is a
  deliberate divergence, not a recorded defect).
- **Approval boundaries**: DEC-04 restrictive network defaults and explicit connection approval
  requirements are preserved — settings persistence must not silently authorize external
  connections or weaken network security. Transient connection state, credentials, active
  broadcasting state, and authorization grants are **not** inferred to persist. No settings
  migration from the original application is a requirement; REQ-COMPAT-008 remains excluded
  unless separately authorized. Persistence mechanism, storage format, storage location, and
  implementation details are deferred to architecture design.
- **Compatibility implications**: Intentional divergence from the reference's session-scoped
  server settings (improvement); no compatibility claim is affected. Settings migration remains
  excluded (REQ-COMPAT-008).

### Clarification record-keeping

These four clarifications form part of the owner approval record; amendment follows the same
rules as the record-keeping rules below. No Phase 2B provisional default remains active for any
of Q-01..Q-04.

---

## Record-keeping rules

1. These decisions may be amended only by explicit subsequent owner authorization; amendments
   are recorded here as new revisions with dated entries, never by silent edits.
2. No requirement is approved beyond the extent its cited decision supports; per-requirement
   approval status and its decision basis are recorded in `17-requirement-dispositions.md`.
3. Technology selections remain excluded from all decisions above and belong to the future
   technology-evaluation phase.