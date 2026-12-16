# 02 — Avatar Representation and Model Management

Requirement family **REQ-AVATAR**. External format requirements (manifest, rig, sprite sheets,
part textures) are externally observable and stated as format obligations. Internal representation
(subdivided plane meshes, shader uniform layouts, class structure) is mechanism context only and
constrains nothing unless a visual outcome depends on it (see requirements/03).

All requirements: classification and evidence as marked; approval status **Draft — pending owner
review** unless stated.

## Representation and format

### REQ-AVATAR-001 — Declarative avatar package
- **Statement**: An avatar MUST be representable as a declarative package: one JSON `manifest.json`
  plus N RGBA part images, with optional external angle-rig JSON (`angleRigFile` / `angleRig`) and
  optional mouth sprite sheets (`mouthSprites`).
- **Classification**: Reference-derived.
- **Evidence**: research/04 opening; research/04 §1, §3, §5. Built-in manifest keys verified from
  shipped data (`queri_lilibit/manifest.json`, 13,823 B).
- **Dependencies**: REQ-MODEL-002 (import packaging).
- **Acceptance**: A package in this shape loads and renders; the built-in reference model package
  loads unchanged (see REQ-COMPAT-001).
- **Verification**: STATIC-ASSET; WF.

### REQ-AVATAR-002 — Layer entry schema
- **Statement**: Each manifest layer entry MUST support: `id`, `file`, `group` ∈ {`body`,`head`},
  `zOrder` (stacking), `cx`/`cy`/`w`/`h` (center and size in canvas-normalized units),
  `pivotX`/`pivotY` (0..1 within part), `segX`/`segY` (deformation subdivision; SHOULD default to
  16/20 when absent), `opacity`, and `baseOpacity` (default 1 when absent).
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1.1 (defaults: segX/segY 16/20 and `baseOpacity ?? 1` at bundle
  242; render-order derivation 255–256).
- **Dependencies**: REQ-AVATAR-001.
- **Acceptance**: Reference manifest parses; layer geometry ordering and pivots reproduce reference
  layout (visual check against reference model assets).
- **Verification**: STATIC-ASSET; VIS (future runtime).

### REQ-AVATAR-003 — Canvas normalization
- **Statement**: `cx/cy/w/h` MUST be interpreted as fractions of manifest `canvasWidth`/
  `canvasHeight` (built-in: 960×1280); rendered layer size is `w·canvasWidth` × `h·canvasHeight`
  in scene units derived from the canvas aspect.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1.1 ("normalized by canvasWidth/canvasHeight respectively; e.g.
  `back_hair` w=0.6625 → 636 px").
- **Dependencies**: REQ-AVATAR-002.
- **Acceptance**: Layer pixel placement matches reference computation for shipped manifest values.
- **Verification**: MAT (arithmetic); VIS.

### REQ-AVATAR-004 — Face/body anchors and tilt
- **Statement**: The manifest MUST support `neckPivot` and `mouthAnchor` (normalized canvas
  coordinates) and `faceTiltRad` (static head-group tilt, built-in value 0.14835 rad ≈ 8.5°).
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1.2.
- **Dependencies**: REQ-AVATAR-002.
- **Acceptance**: Head hinge and mouth placement occur at manifest anchors; built-in tilt applied.
- **Verification**: INS; VIS.

### REQ-AVATAR-005 — Semantic layer vocabulary
- **Statement**: The renderer MUST recognize a semantic layer-id vocabulary that gives layers
  special behavior (head-coupled deformation, eye-rig attachment, FX parenting). The verified set
  includes the 48-name vocabulary and the eye-specific ids (`eye_sclera_left/right`,
  `iris_left/right`, `catchlight_left/right`, `cheek_blush`).
- **Classification**: Reference-derived (vocabulary); **Decision required** on whether angelsword-rs
  inherits the exact vocabulary or a redefined one (affects third-party model compatibility —
  DEC-03).
- **Evidence**: research/04 §1.1 (`Bn` set, bundle 4446; eye ids 4636, 4708); consumers research/06
  §5.
- **Dependencies**: REQ-ANIM-006 (per-layer coupling).
- **Acceptance**: Model with vocabulary ids exhibits reference behaviors (e.g. `ahoge`,
  `pigtail_left/right`, `pointed_ear_left/right` animate per REQ-ANIM).
- **Verification**: STATE; WF.

### REQ-AVATAR-006 — Scene planes (backdrop)
- **Statement**: The manifest MUST support a `scenePlanes` array (backdrop quads with `z`, `opaque`
  flag, `swayAmp`) and `defaultScene` (value `transparent` forces transparent mode on load). The
  reference scene has 5 planes with z from −5.0 to −0.55 and swayAmp {0,0,0,0.016,0.024}, plus a
  hardcoded fallback when absent.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1.3; research/05 §1–2; fallback `Dn` bundle 7329.
- **Dependencies**: REQ-RENDER-005 (backdrop modes).
- **Acceptance**: Reference model shows the 5-plane parallax backdrop; manifest with
  `defaultScene:"transparent"` starts transparent.
- **Verification**: STATIC-ASSET; STATE.

### REQ-AVATAR-007 — Angle rig schema
- **Statement**: An optional angle rig MUST be expressible as JSON with `version >= 1` and required
  keys `layers`, `eyes`, `mouth`, containing `yawKeys[]`/`pitchKeys[]` grids and per-part channel
  keyframes with fields: positional/scale/opacity offsets (`dx, dy, sx, sy, rot, op`), optional
  `zOrd`, tint (`tintR/G/B`), rim-light (`rimR/G/B, rimStr, rimDx, rimDy`), nose points
  (`nosePts[8]`), per-vertex lattices (`lx[]/ly[]`); eye records add skew/arch/iris/lash/brow
  sub-transforms and sub-lattices; mouth records add `yawSkew`, `formBias`. Atlas grid dimensions
  default to yaw/pitch key counts (pad 0.003).
- **Classification**: Reference-derived.
- **Evidence**: research/04 §3 (validation `version>=1`, keys at 4740; record fields 1048–1067,
  1119; atlas defaults 4767).
- **Dependencies**: REQ-AVATAR-001; REQ-ANIM-008.
- **Acceptance**: Reference-shaped rig file loads; channel evaluation reproducible via test vectors
  (see REQ-ANIM-009).
- **Verification**: STATIC-ASSET; MAT.

### REQ-AVATAR-008 — Dual mouth mechanisms
- **Statement**: The application MUST support two coexisting mouth renderers — a procedural
  vowel-viseme mouth (targets A/E/I/O/U with parameters including `uOpen, jawOpen, mouthForm,
  mouthFunnel, mouthPucker, mouthShrug, uMouthX, uTongue`) and a sprite-sheet mouth keyed per
  vowel — with opacity-based mixing between them.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §4 (procedural `ja` 2240 / fragment `qa` 1865–2230; sprite `Za` 2565;
  `getMouthState` mixing 8877). Visual completeness of the procedural shader is Unresolved
  (UL-08) — the parameter contract is verified; its rendered appearance is not.
- **Dependencies**: REQ-TRACK-008 (viseme sources).
- **Acceptance**: Setting viseme weights changes mouth rendering through both mechanisms;
  sprite/procedural opacity mixing observable via state introspection.
- **Verification**: STATE; VIS (future runtime; shader completeness UL-08).

### REQ-AVATAR-009 — Manifest-declared custom toggles
- **Statement**: The manifest MUST support `customToggles[]` entries with `id`, `label`, `icon`,
  optional `hotkey` (case-insensitive, `SHIFT+` prefix), `style` ∈ {mad,pink,blue,purple,cyan,gold},
  `exclusiveGroup`, `trigger` (momentary vs stateful), `sfx` ({startup,idle,end} audio), and
  on/off delay/duration envelope fields; plus `standardToggleSfx`.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1; builder `Ki()` 7763–7800; hotkey map `Ee` research/07 §7.
- **Dependencies**: REQ-INPUT-004 (hotkeys); REQ-UI-006.
- **Acceptance**: A manifest with custom toggles renders them in the UI, fires envelopes, plays
  SFX, and honors hotkeys/exclusive groups/trigger semantics.
- **Verification**: WF; STATE.

### REQ-AVATAR-010 — Per-model camera presets
- **Statement**: The manifest MUST support a `cameraPresets` key that overrides/extends the
  built-in preset table (stage/vtuber/closeup/exploded, research/05 §4) on a per-model basis.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §1 (`cameraPresets`, accessor `js(n)` 7644–7646; audit AUD-L13).
- **Dependencies**: REQ-RENDER-007.
- **Acceptance**: Model-supplied preset changes the active camera when selected.
- **Verification**: STATE.

## Model lifecycle

### REQ-AVATAR-011 — Model selection and switching
- **Statement**: The application MUST support selecting from built-in and imported models; switching
  models MUST discard stale in-flight loads (monotonic load-token pattern) and MUST surface a user
  visible error on manifest fetch failure.
- **Classification**: Reference-derived.
- **Evidence**: research/03 §6 (token `Ai` 7787/7820; failure message 7817/7905); research/10 §2
  (picker wiring 7654–7666).
- **Dependencies**: REQ-MODEL-001.
- **Acceptance**: Rapid successive switches never render a stale model; bad manifest produces an
  error message, not a crash.
- **Verification**: STATE; WF (race test with deterministic harness in future test phase).

### REQ-AVATAR-012 — Resource ownership and lifetime
- **Statement**: Model resources (decoded textures, session file handles/object URLs, SFX caches)
  MUST be released on model switch, model removal, and application shutdown; no unbounded growth
  across repeated load/unload cycles is acceptable.
- **Classification**: Reference-derived (behavior pattern), quantified thresholds **Decision
  required** (DEC-09 performance targets).
- **Evidence**: research/11 §2 (disposal, blob revocation `Ei()` 7893, `beforeunload` 8633–8634,
  SFX `clearCache()` 6688).
- **Dependencies**: REQ-NFR-006.
- **Acceptance**: After N load/unload cycles, resource counters return to baseline (measurable via
  introspection of texture/geometry/object-URL counts).
- **Verification**: PERF (future measurement); INS.

### REQ-AVATAR-013 — Existing avatar asset compatibility
- **Statement**: See REQ-COMPAT-001/002 (requirements/10). The built-in reference avatar package
  (manifest + 39 part PNGs, 1:1 verified) is the canonical asset-compatibility fixture.
- **Classification**: Decision required (degree — DEC-03).
- **Evidence**: research/04 §6, research/01 §4.
- **Verification**: STATIC-ASSET; VIS.