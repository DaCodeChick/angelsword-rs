# 10 — Compatibility Analysis

Requirement family **REQ-COMPAT**. Compatibility is analyzed per dimension. The overall
ambition is settled by DEC-02 (**faithful re-engineering**: preserve functionality, mathematical
behavior, visual characteristics, and avatar asset compatibility; documented improvements and
corrections permitted; incidental implementation constraints not inherited), refined per
dimension by DEC-03..08. Approval status per dimension: `17-requirement-dispositions.md`.

**Compatibility never means reproducing the reference's internal architecture** (Electron,
three.js, PyInstaller helper, minified structure are not compatibility surfaces). Where a
dimension's approved standard is *not* exact equivalence, that is stated explicitly; no exact
compatibility is claimed where the owner approved a different standard.

## Dimension summary (Phase 2B)

| # | Dimension | Required? | Approved standard | Decision |
|---|---|---|---|---|
| C1 | Backward-compatible avatar loading | Yes | Backward-compatible extended format | DEC-03 |
| C2 | Extended format capabilities (manifest/config + extensions) | Yes | Additive, documented extensions | DEC-03 |
| C3 | External tracking protocol compatibility | Yes (all three) | Functional compatibility with two documented divergences | DEC-04 |
| C4 | Animation behavior compatibility | Yes | Numerical fidelity with deliberate corrections | DEC-07 |
| C5 | Rendering / visual compatibility | Yes | Faithful reproduction; pixel-identity not mandatory | DEC-06 |
| C6 | Frame-output interoperability | Yes | Platform-appropriate; Spout2 retained on Windows | DEC-05 |
| C7 | User workflow compatibility | Yes | Goal-level compatibility with approved improvements | DEC-11/08 |
| C8 | Settings compatibility | No | Not required (recorded) | DEC-02 |

### REQ-COMPAT-001 — Backward-compatible avatar loading (C1)
- **Approved standard**: Existing reference-format avatar packages (manifest + parts + optional
  rig/sprites/camera presets) MUST load directly in angelsword-rs **without mandatory
  conversion** and render with equivalent structure (layers, anchors, rig behavior) — DEC-03.
  The built-in reference package (manifest + 39 part PNGs, 1:1 verified) plus the canonical
  fixture of REQ-AVATAR-013 are the acceptance fixtures.
- **Verification**: STATIC-ASSET schema/load tests now statable; visual-equivalence acceptance
  deferred to controlled runtime baselines (UL-07; DEC-06 authorization obtained, measurement
  pending).
- **Boundary**: Compatibility of *extended* (angelsword-rs) packages with the original
  application is not a requirement (DEC-03). Third-party "CutieLab-format" ecosystem existence
  remains unestablished by the corpus; the obligation is format-level, not ecosystem-level.
- Note: the reference's own hardcoded bundled-model coupling (REQ-ANIM-015) limits true
  third-party neutrality even in the reference; REQ-ANIM-015's derivation default (SHOULD)
  addresses this for imported packages.

### REQ-COMPAT-002 — Manifest/configuration semantics and extensions (C2)
- **Approved standard**: The full reference key inventory (research/04 §1, including keys the
  built-in manifest does not use) parses with reference defaults and semantics; unknown keys
  ignored; dangerous-key stripping preserved (security, REQ-NFR-007). angelsword-rs MAY extend
  the format per REQ-AVATAR-014: extensions MUST be documented and MUST NOT compromise
  reference-format package compatibility. Extension versioning and schema mechanics are
  deferred to architecture design (DEC-03).

### REQ-COMPAT-003 — External tracking protocol compatibility (C3)
- **Approved standard**: All three integrations required (DEC-04): VTube Studio plugin protocol
  (VBridger), VTube Studio Mobile, iFacialMocap — plus local webcam/mic. Compatibility standard
  is **functional** (peers drive an angelsword-rs avatar with equivalent parameter
  interpretation per REQ-TRACK-011..017), **with two approved intentional divergences**:
  1. Connection approval is explicit by default (reference: auto-approve ON — DEF-14 corrected).
  2. Network accessibility is configurable and restricted by default (REQ-TRACK-018).
  These divergences are documented compatibility boundaries, not defects.
- **Verification**: Server bounds/limits conformance statable from the corpus; real-peer or
  recorded-capture interop tests need fixtures — UDP packet formats are not documented beyond
  bounds in the corpus (fixture acquisition is a deferred evidence task). Protocol-specific
  authorization and source-validation behavior is defined during architecture planning
  (DEC-04); connectionless (UDP) protocols are not assumed to have connection-approval
  semantics identical to the connection-oriented WS protocol.

### REQ-COMPAT-004 — Animation behavior compatibility (C4)
- **Approved standard**: **Numerical equivalence** (DEC-07 option (a)): same equations,
  constants, units, coordinate conventions, update ordering, clamps, and state transitions —
  the accepted research mathematics (REQ-ANIM, REQ-TRACK formula families) is the default
  behavioral contract, verified by deterministic mathematical regression (impl-test vectors;
  35-spring constant table transcription is future work). Documented defect corrections and
  explicitly approved improvements are permitted; approximation for convenience is not.
- **Boundaries**: Numerical tolerances are not yet fixed (subject to review). The formerly open
  individual disposition DEF-12 (eye-cap asymmetry) is **resolved (Q-02)**: both verified
  reference values (1.14 mapper, 1.18 webcam mapping) are intentionally retained in their
  respective contexts — part of the frozen behavioral contract, not candidates for harmonization.
  "Felt behavior"
  was never observed in the reference (UL-07), so numerical equivalence delivers unverified
  *perceived* fidelity — a known, accepted boundary of this standard.

### REQ-COMPAT-005 — Rendering / visual compatibility (C5)
- **Approved standard**: **Faithful visual reproduction** (DEC-06): preserve layer composition,
  deformation, rendering semantics, texture sampling, transparency, and color behavior.
  Documented corrections and platform-dependent numerical differences permitted. **Pixel-identical
  output is not mandatory** where differences are visually immaterial — exact pixel equivalence
  is not claimed as the standard.
- **Verification**: Pipeline-configuration inspection statable now. Visual acceptance requires
  controlled runtime reference baselines (DEC-06 authorization; measurement **not yet
  performed** — UL-07/UL-08) and comparison criteria that must not be invented. Acceptance
  thresholds are therefore **deferred verification**, not approved numbers.

### REQ-COMPAT-006 — Frame-output interoperability (C6)
- **Approved standard**: **Platform-appropriate broadcast interoperability** (DEC-05): OBS and
  compatible compositing applications can consume transparent avatar frames on all supported
  desktop platforms; **Windows Spout2 compatibility retained**; suitable macOS/Linux output
  capabilities provided (mechanisms deferred to technology evaluation). Correct alpha semantics
  (REQ-OUTPUT-003) on every platform; frame orientation explicitly defined, documented, and
  verified per mechanism (REQ-OUTPUT-004/011).
- **Explicitly not required**: byte-level identity with the reference helper pipeline; exact
  reproduction of incidental reference orientation transformations (UL-02 is not blocking).
- **Verification**: Alpha-contract tests on synthetic pixels statable now; consumer-side capture
  and orientation tests are platform-specific interoperability tests (deferred).

### REQ-COMPAT-007 — User workflow compatibility (C7)
- **Approved standard**: Goal-level (DEC-11/DEC-02): a returning user can accomplish the same
  goals — broadcast, import, manual posing, expression/toggle control, tracking configuration —
  on the first stable release (Apple Silicon macOS). Control placement and visual design may
  differ. The **approved intentional improvements/divergences** shaping workflows away from the
  reference default: output-matching preview framing (DEC-08), user-remappable hotkeys (DEC-11),
  a user-facing pause control (DEC-11), the "Speech Animation Preview" label (Q-03), and
  persistent server-side settings (Q-04). Retained reference behaviors include the default hotkey
  dispatch precedence (Q-01). No requirement demands pixel-level UI reproduction; exact
  UI visual reproduction is **not** an authorized requirement (DEC-02 boundary).
- **Verification**: WF per REQ-UI items (implementation phase).

### REQ-COMPAT-008 — Settings compatibility (C8)
- **Approved standard**: **Not required** (recorded for completeness; DEC-02 authorizes no
  migration obligation and the corpus establishes no importable settings format — the reference's
  localStorage keys are an internal storage detail). Settings are re-enterable through the UI.
  Reading a reference installation's browser storage is not required and not proposed.
- Related settled item (Q-04, doc 16): angelsword-rs persists its **own** applicable server-side
  configuration across restarts (REQ-UI-012) — an intentional divergence from the reference's
  session-scoped behavior; it creates no migration obligation and does not alter this
dimension's exclusion.

## Cross-dimension note

No perceptual compatibility claim (C1 visual equivalence, C5) may be *accepted* until controlled
runtime baselines exist and comparison criteria are agreed (UL-07; DEC-06 authorization in hand,
measurement pending). Static conformance (schema, protocol bounds, formulas, alpha contracts) is
verifiable now. Requirements above state exactly which verification applies to which claim.