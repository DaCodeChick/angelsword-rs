# 10 — Compatibility Analysis

Requirement family **REQ-COMPAT**. Compatibility is analyzed per dimension; each dimension separates
(1) what the reference establishes, (2) what compatibility would mean observably, (3) what is
statically verifiable, (4) what requires runtime comparison, and (5) what remains an owner decision
(the requiredness of each dimension is DEC-02; sub-questions DEC-03/04/05/06/07).

**Compatibility never means reproducing the reference's internal architecture** (Electron, three.js,
PyInstaller helper, minified structure are not compatibility surfaces).

## Dimension summary

| # | Dimension | Required? | Decision |
|---|---|---|---|
| C1 | Avatar asset compatibility | Open | DEC-03 |
| C2 | Manifest/configuration compatibility | Open | DEC-03 |
| C3 | Tracking protocol compatibility | Open | DEC-04 |
| C4 | Animation behavior compatibility | Open | DEC-07 |
| C5 | Rendering / visual compatibility | Open | DEC-06 |
| C6 | Frame-output interoperability | Open | DEC-05 |
| C7 | User workflow compatibility | Partially established | DEC-11 |
| C8 | Settings compatibility | Open (low stakes) | DEC-02 |

### REQ-COMPAT-001 — Avatar asset compatibility (C1)
- **Reference establishes**: A concrete avatar package (manifest + 39 PNG parts, 1:1) and the
  layer-schema semantics of research/04 §1. Whether third-party "CutieLab-format" models exist in
  the wild is **not established** by the corpus.
- **Compatibility means**: A package authored to the reference manifest/rig/sprite schema loads in
  angelsword-rs and renders with equivalent structure (layers, anchors, rig behavior).
- **Static verification**: Schema parse/load of the reference package and schema-conformant fixtures.
- **Runtime verification**: Visual equivalence — **blocked**: no reference imagery exists (UL-07);
  any visual baseline must be captured by running the reference, which requires owner authorization
  (executing untrusted binaries is currently prohibited).
- **Owner decision**: DEC-03. If required, the schema in REQ-AVATAR-002..010 is the compatibility
  contract; note the hardcoded bundled-model coupling (REQ-ANIM-015) limits true third-party
  neutrality even in the reference.

### REQ-COMPAT-002 — Manifest and configuration compatibility (C2)
- **Reference establishes**: The full key inventory (research/04 §1) including keys the built-in
  manifest does not use (`defaultScene`, `worldHeight` default 2.55, `angleRig(File)`,
  `mouthSprites`, `standardToggleSfx`, `customToggles`, `cameraPresets`, `baseOpacity`, segX/segY).
- **Compatibility means**: All recognized keys parse with reference defaults and semantics; unknown
  keys are ignored (reference sanitizers strip dangerous keys — that behavior is security,
  REQ-NFR-007, and should be preserved).
- **Static verification**: Key-by-key parse tests against synthesized manifests.
- **Runtime verification**: Semantic effects (defaults applied) — state-introspection comparison.
- **Owner decision**: Folded into DEC-03.

### REQ-COMPAT-003 — Tracking protocol compatibility (C3)
- **Reference establishes**: Wire-level behavior of three external protocols (research/07 §1–3):
  VTS-plugin WebSocket (bounds, auth flows, parameter names), VTS-Mobile UDP polling, iFacialMocap
  UDP. Only the WS protocol's parameter vocabulary is documented in the corpus; UDP packet formats
  are not further specified — protocol fixtures would need acquisition (future evidence task).
- **Compatibility means**: The listed peer applications can drive an angelsword-rs avatar with
  equivalent parameter interpretation.
- **Static verification**: Server bounds/limits conformance against REQ-TRACK-002/004; alias-table
  equivalence (REQ-TRACK-011).
- **Runtime verification**: Interop tests with real peers or recorded packet captures (fixtures
  not in evidence base).
- **Owner decision**: DEC-04 (which peers, if any). The unified mapper's alias handling means
  internal parameter semantics are already fixed by REQ-TRACK-011..017.

### REQ-COMPAT-004 — Animation behavior compatibility (C4)
- **Reference establishes**: Exact integrator, 35-channel spring table, jump/walk constants,
  coupling formulas, idle/demo cycles (research/06; all Verified as source).
- **Compatibility means** (two distinct options the owner must choose between):
  (a) **Numerical equivalence** — same equations and constants produce the same state series for
  the same inputs (testable via MAT once constants are transcribed);
  (b) **Functional equivalence** — same qualitative behavior (bounce, sway, squash/stretch feel)
  without constant-level identity.
- **Static verification**: None (behavioral).
- **Runtime verification**: Deterministic stepping comparisons (REQ-RUNTIME-003).
- **Owner decision**: DEC-07. "Felt behavior" quality was never observed in the reference (UL-07),
  so even option (a) delivers unverified *perceived* fidelity.

### REQ-COMPAT-005 — Rendering / visual compatibility (C5)
- **Reference establishes**: Compositing semantics (blending, color spaces, sampling), camera
  values, preset table (research/05). The procedural mouth shader is source-complete but
  visually unverified (UL-08).
- **Compatibility means**: For equivalent rig/physics state, the rendered image matches within an
  agreed tolerance — or, weakly, "same visual class" (2.5D layered anime avatar, same alpha
  semantics).
- **Static verification**: Pipeline configuration inspection (color spaces, blending, filtering).
- **Runtime verification**: **Blocked on a reference visual baseline** — requires executing the
  reference or obtaining reference imagery (owner authorization; currently prohibited —
  UL-07/DEF none; this is a constraint, not a defect).
- **Owner decision**: DEC-06 (fidelity degree) and the authorization question embedded in it.

### REQ-COMPAT-006 — Frame-output interoperability (C6)
- **Reference establishes**: RGBA8 frames with mode-dependent alpha semantics (REQ-OUTPUT-003),
  Spout2 delivery, consumer guidance (research/09). End-to-end orientation semantics Partially
  Unresolved (UL-02).
- **Compatibility means**: Two distinguishable targets: (a) OBS (or any consumer) can capture an
  angelsword-rs stream with correct alpha — achievable via Spout2 *or* any mechanism OBS supports
  (e.g. NDI, virtual camera — technology evaluation's concern); (b) byte-level protocol identity
  with the reference helper pipeline — only meaningful if DEC-05 chooses exact Spout2-wire
  compatibility.
- **Static verification**: Alpha-semantics contract tests (MAT on synthetic pixels).
- **Runtime verification**: Consumer-side capture test; orientation test (REQ-OUTPUT-004) — also
  blocked on UL-02 for *reference-matching* orientation, not for self-consistent orientation.
- **Owner decision**: DEC-05.

### REQ-COMPAT-007 — User workflow compatibility (C7)
- **Reference establishes**: The workflow inventory of research/10 §3 (broadcast, import, manual
  posing) and control-group coverage (research/10 §2).
- **Compatibility means**: A returning user can accomplish the same goals; control placement and
  visual design may differ.
- **Static/ runtime verification**: Workflow verification (WF) per REQ-UI items.
- **Owner decision**: DEC-11 (initial release scope determines which workflows ship). No
  requirement demands pixel-level UI reproduction (explicitly out of scope; DEC-06 covers visual
  fidelity of the *render*, DEC-11 covers UI scope).

### REQ-COMPAT-008 — Settings compatibility (C8)
- **Reference establishes**: localStorage key set (research/03 §4) — an internal storage detail,
  not a user contract. No importable settings-file format exists in the reference.
- **Compatibility means**: Effectively none required — settings are re-enterable through the UI.
  Migrating a reference user's stored preferences would require reading browser storage from the
  reference installation; no evidence establishes user demand.
- **Owner decision**: DEC-02 (recommended: treat as not required; recorded for completeness).

## Cross-dimension note

No compatibility claim in any dimension may be *accepted* until a runtime baseline exists, because
the reference was never executed (UL-07). Static conformance (schema, protocol bounds, formulas) is
verifiable now; visual/perceptual claims are not. Requirements above are drafted so acceptance
criteria state exactly which kind of verification applies when.