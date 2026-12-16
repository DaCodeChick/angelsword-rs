# 03 — Rendering and Visual Behavior

Requirement family **REQ-RENDER**. The reference technology (three.js r172, WebGL, Electron
BrowserWindow) is implementation context, not an obligation. Requirements state observable visual
and mathematical semantics. Visual-fidelity standard is settled by DEC-06: **faithful visual
reproduction**; documented corrections and platform-dependent numerical differences permitted;
pixel-identical output not mandatory where differences are visually immaterial. Visual acceptance
thresholds await controlled runtime baselines (DEC-06 authorization; measurement pending).

All requirements: **approval status per `17-requirement-dispositions.md`**.

## Composition and layering

### REQ-RENDER-001 — Layer stacking order
- **Statement**: Part layers MUST composite in manifest-declared stacking order (`zOrder` /
  render-order derivation), with transparency: layers never write depth over each other in a way
  that changes the reference's visual stacking.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1.1/§2 (order derivation 255–256; `depthWrite:false, depthTest:true`
  249–255); research/05 §3.1.
- **Dependencies**: REQ-AVATAR-002.
- **Acceptance**: For the built-in model, layer occlusion sequence matches the reference (visual
  comparison fixture required — see REQ-COMPAT-005; no reference image exists yet, UL-07).
- **Verification**: VIS (future runtime).

### REQ-RENDER-002 — Alpha blending semantics
- **Statement**: Layer compositing MUST use straight (non-premultiplied) source-over for color
  (`SRC_ALPHA / ONE_MINUS_SRC_ALPHA`) with standard alpha-over accumulation
  (`ONE / ONE_MINUS_SRC_ALPHA`). Character-only output MUST preserve straight-alpha semantics so
  downstream compositing ("Straight Alpha" workflows) is correct.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §2 (blending factors decoded exactly: 204/205 color, 201/205 alpha);
  research/05 §5 (straight-alpha un-premultiply blit for character-only capture, shader `Tn`,
  `straightRgb = clamp(rgb/a,0,1)`).
- **Dependencies**: REQ-OUTPUT-003.
- **Acceptance**: Alpha-composited character frames over a checkerboard match straight-alpha
  expectations; un-premultiply path verified numerically on synthetic RGBA (MAT).
- **Verification**: VIS; MAT.

### REQ-RENDER-003 — Texture color handling
- **Statement**: Avatar part textures MUST be treated as raw data (no sRGB decode — reference uses
  NoColorSpace) while backdrop textures use sRGB decode and the renderer output color space is sRGB.
  Any change to this split is an intentional visual divergence that must be declared (it alters
  final colors).
- **Classification**: Reference-derived; **Evidence limited** for the visual-consequence claim
  (no runtime reference imagery — UL-07).
- **Evidence**: research/04 §2/§6, research/05 §1/§3.1 (part colorSpace `""`, backdrop `"srgb"` at
  6325, outputColorSpace 7465; audit AUD-M2).
- **Dependencies**: REQ-AVATAR-001.
- **Acceptance**: Color pipeline configuration matches the split above; pixel-output comparison once
  reference imagery exists (DEC-06).
- **Verification**: INS; VIS (deferred).

### REQ-RENDER-004 — Texture sampling
- **Statement**: Part textures SHOULD sample with trilinear-style mipmapped filtering
  (`minFilter=LinearMipmapLinear`, `magFilter=Linear`, mipmaps on, anisotropy 4, clamp-to-edge);
  multi-view angle atlases use bilinear (Linear/Linear) with no mipmaps and pad 0.003. These are
  reference sampling semantics; alternate settings are a visual-fidelity decision (DEC-06).
- **Classification**: Reference-derived (SHOULD-level).
- **Evidence**: research/04 §2 (242, 372; audit AUD-M2/L2), research/05 §3.2/§6.
- **Dependencies**: REQ-AVATAR-007.
- **Acceptance**: Sampling configuration matches; magnification/minification artifacts within
  reference-equivalent tolerance in visual review.
- **Verification**: INS; VIS.

## Deformation and shader behavior

### REQ-RENDER-005 — Mesh deformation is CPU-vertex based
- **Statement**: Layer deformation MUST be per-vertex displacement against cached undeformed base
  positions (stateless per frame, no cumulative drift), sufficient to reproduce pivot-anchored bend
  behavior (e.g. quadratic falloff tip bend for pigtails — REQ-ANIM-006).
- **Classification**: Reference-derived.
- **Evidence**: research/04 §2 (`ji` 213–403, `basePositions` cache, `deform(fn)` 400+);
  research/06 §5.
- **Dependencies**: REQ-AVATAR-002, REQ-ANIM-006.
- **Acceptance**: Repeated identical inputs yield identical deformed geometry; deformation resets
  to base when inputs are zero.
- **Verification**: MAT; STATE.

### REQ-RENDER-006 — Multi-view (angle) atlas blending
- **Statement**: When a part supplies an angle atlas, adjacent yaw×pitch cells MUST be blended in
  shader as bilinear keyframe interpolation over the 2-D view grid (cell0/cell1 + weights), not
  nearest-cell switching.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §2 (`setMultiViewAtlas`/`updateMultiViewBlend` 372–378); research/05
  §3.2.
- **Dependencies**: REQ-AVATAR-007.
- **Acceptance**: At mid-key yaw/pitch, both neighbor cells contribute with complementary weights
  summing to 1.
- **Verification**: MAT; VIS (deferred).

### REQ-RENDER-007 — Texture-driven layer masks
- **Statement**: Overlay layers (blush, eye parts) MUST support a texture-driven mask whose shape
  comes from a mask texture with placement/deform parameters (center, size, angle, skewX, archY,
  lowerLift, feather default 0.14, clip-invert) that tracks deformed geometry bounds.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §2 (`setMask`/`updateMaskBounds` 363–368, bounds feed ~4895; wording
  corrected during reconciliation — mask shape is texture-driven, not analytic SDF).
- **Dependencies**: REQ-AVATAR-005.
- **Acceptance**: Masked overlays remain aligned to deformed host geometry across rig states.
- **Verification**: VIS (deferred); STATE.

## Camera and viewport

### REQ-RENDER-008 — Camera presets and zoom
- **Statement**: The application MUST provide the four reference camera presets with exact
  reference values: stage pos (0,0.09,3.82)/target (0,0.09,0)/fov 42; vtuber (0,0.29,2.48)/(0,0.29,0)/40;
  closeup (0,0.4,1.15)/(0,0.4,0)/38; exploded (2.25,0.35,2.75)/(0,0.06,0)/44. User zoom multiplies
  only the preset z, clamped `ge ∈ [0.22, 2.6]`. Camera motion uses exponential smoothing
  `k = 1 − exp(−dt·7.5)`.
- **Classification**: Reference-derived.
- **Evidence**: research/05 §4 (table `ii` 7361–7381; zoom clamp 8567–8578; smoothing 8998–8999).
- **Dependencies**: REQ-AVATAR-010 (per-model overrides).
- **Acceptance**: Preset selection yields exact camera state; zoom clamp boundaries hold; smoothing
  constant reproducible via step test.
- **Verification**: MAT; STATE.

### REQ-RENDER-009 — Pointer interaction modes
- **Statement**: The application MUST support: cursor-gaze camera look (pointer drives yaw/pitch
  when enabled and not in exploded view), otherwise slow automatic Lissajous camera sway; exploded
  view left-drag orbit (pitch clamp [0.35, 2.6]), wheel radius (clamp [1.1, 8.5]), double-middle-click
  reset within 360 ms; middle-drag character reposition on a z=0 plane with clamps x ∈ [−5.5, 5.5],
  y ∈ [−3.5, 3.5]; wheel-while-left-drag character rotation.
- **Classification**: Reference-derived (interaction semantics); **resolved (DEC-06)**: constants
  preserved under faithful reproduction; documented corrections permitted, platform-dependent
  numerical differences tolerated.
- **Evidence**: research/05 §4 (pointermove 8533–8545; wheel 8567–8578; reset 8555–8558; raycast
  ~8510–8513).
- **Dependencies**: REQ-UI-005.
- **Acceptance**: Interaction state transitions match documented clamps and resets.
- **Verification**: STATE; WF.

### REQ-RENDER-010 — Viewport and capture dimensions are independent
- **Statement**: On-screen canvas framing and frame-output resolution are independently
  configurable. **Amended (DEC-08)**: the reference's default (output-resolution change alters
  the capture camera aspect only, so broadcast framing can differ from preview — defect record
  12 #6, DEF-06) is no longer the default; the preview represents the broadcast composition by
  default and framing is configurable per REQ-RENDER-014. This is a documented intentional
  divergence from reference behavior.
- **Classification**: Reference-derived (independence); amended by DEC-08 (default behavior).
- **Evidence**: research/12 #6 (`g.resize` + `B.aspect = n/x` at 8496–8498).
- **Dependencies**: REQ-OUTPUT-006, REQ-RENDER-014.
- **Acceptance**: Framing relationship between preview and output is the documented, configurable
  one; default is output-matching.
- **Verification**: STATE; WF.

### REQ-RENDER-011 — Background modes
- **Statement**: The application MUST support at least two scene modes — an opaque layered backdrop
  ("street": 5 parallax planes with wind-driven sway driven by simulation `windStrength`) and a
  fully transparent mode (checkerboard affordance) for compositing — with mode visible in UI status.
  Manifest `defaultScene:"transparent"` selects transparent on model load.
- **Classification**: Reference-derived.
- **Evidence**: research/05 §1–2 (`$s(mode)` 7660; sway update 8997); research/04 §1.3.
- **Dependencies**: REQ-AVATAR-006, REQ-ANIM-004 (wind).
- **Acceptance**: Mode toggle changes backdrop visibility and status text; sway responds to wind
  strength.
- **Verification**: STATE; WF.

### REQ-RENDER-012 — Render-output consistency
- **Statement**: The on-screen render and the captured frame MUST represent the same scene state
  per captured instant (same camera pose mirrored before capture), modulo the declared aspect
  behavior (REQ-RENDER-010) and the one-frame readback latency (REQ-OUTPUT-008).
- **Classification**: Reference-derived.
- **Evidence**: research/05 §5 / research/09 §2 (capture camera mirrors main pose, 9006–9014).
- **Dependencies**: REQ-OUTPUT-001.
- **Acceptance**: Camera pose at capture equals camera pose at frame time in state introspection.
- **Verification**: STATE.

### REQ-RENDER-013 — Ambient particle field (scene decoration)
- **Statement**: The street backdrop SHOULD include a drifting ambient particle field (reference:
  36 points, radial-gradient sprite), visible in street mode and included in capture when the scene
  is included. **Resolved (DEC-11)**: decorative effects are in first stable release scope; the
  "owner may drop" option is closed.
- **Classification**: Reference-derived; in scope per DEC-11.
- **Evidence**: research/05 §1 (`Un` 7384+); research/00 component table.
- **Dependencies**: REQ-RENDER-011.
- **Acceptance**: Particles update and appear only in street mode; visual acceptance deferred to
  baselines.
- **Verification**: VIS (deferred).

### REQ-RENDER-014 — Configurable preview/capture framing (new — DEC-08)
- **Statement**: The application MUST provide configurable preview/capture framing: the preview
  represents the broadcast composition **by default**; independent preview and capture framing
  MUST be permitted; fit, crop, and letterbox behavior MUST be configurable; intended avatar
  proportions MUST be preserved across different aspect ratios; framing differences between
  preview and output MUST be predictable and documented for the user. Intentional improvement
  over the reference's default framing behavior while retaining independent framing capability.
- **Classification**: Owner-decision derived (DEC-08); not reference-derived.
- **Evidence**: `16-owner-approval-record.md` DEC-08.
- **Dependencies**: REQ-RENDER-010, REQ-OUTPUT-002.
- **Acceptance**: Default framing matches output composition at every supported resolution;
  each fit/crop/letterbox mode produces the documented result; avatar proportions preserved in
  all modes; behavior deterministic under resolution changes.
- **Verification**: STATE; WF.