# 06 — Model Creation and Import

Requirement family **REQ-MODEL**. The accepted research establishes (Verified, exhaustive bundle
review) that the reference contains **no generative AI and no in-app model authoring**
(research/08 §1). "Model creation" in the reference = external authoring of a JSON+PNG package,
validated import, and verification via debug hooks (research/08 §4).

Requirements below therefore cover import, validation, security, and lifecycle — not generation.
DEC-12 records generative/AI-assisted creation as a deferred future candidate (FC-02);
no requirement proposes one, and no speculative infrastructure may be introduced for it.

AI-component inventory (for the record, per research/08 §3):

| Component | Type | Requirement impact |
|---|---|---|
| MediaPipe FaceLandmarker | Offline, local ML inference (face tracking only) | REQ-TRACK-005 |
| FFT viseme classifier | Hand-tuned heuristic, fixed weights — **not learned** | REQ-TRACK-008 |
| Idle/demo behaviors | Procedural | REQ-ANIM-011/012 |

All requirements: **approval status per `17-requirement-dispositions.md`**.

### REQ-MODEL-001 — Import via file archive or folder
- **Statement**: The application MUST import a model package from either an archive file or a folder
  chosen through a native picker (desktop context), with an equivalent non-native fallback
  (directory-input) where technically applicable.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §5, research/08 §2 (Electron dialogs main.cjs:1161–1341; web fallback
  7904–7960).
- **Dependencies**: REQ-AVATAR-001.
- **Acceptance**: Both entry paths install a valid package and select it (REQ-AVATAR-011).
- **Verification**: WF.

### REQ-MODEL-002 — Package structure and limits
- **Statement**: A valid package MUST contain `manifest.json` (≤4 MB) and a `parts/` directory;
  layer count 3..120; extension allowlist `{.json, .png, .jpg, .jpeg, .webp, .mp3, .wav, .ogg}`;
  ≤300 files; per-file ≤25 MB; total ≤200 MB; `..` paths skipped; model id sanitized
  (`[^a-z0-9_-]+ → _`, ≤48 chars). Optional extras: angle-rig JSON (sanitized), mouth sprite
  sheets, custom-toggle SFX audio.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §5 (allowlist `Wn` 7360; limits); research/08 §2.
- **Dependencies**: REQ-AVATAR-001.
- **Acceptance**: Boundary tests at each limit (299/300/301 files, 4 MB manifest, 2/3/120 layers,
  disallowed extension rejection).
- **Verification**: I/O (boundary vectors).

### REQ-MODEL-003 — Archive-extraction hardening
- **Statement**: Archive extraction MUST enforce: Zip-Slip containment, no symlinks, no absolute or
  alternate-data-stream paths, no `..`/dotfiles/trailing dots/spaces, Windows-reserved-name block,
  depth cap (reference: extractor ≤6 path segments; staging copy walk ≤4 — two distinct verified
  limits), `__MACOSX` skipped, and the REQ-MODEL-002 size/count caps.
- **Classification**: Reference-derived.
- **Evidence**: research/08 §2 (verified limits; D-5 clarification: both depth limits real).
- **Dependencies**: REQ-MODEL-002.
- **Acceptance**: Adversarial archive fixtures (zip-slip, symlink, deep paths, reserved names)
  rejected with clear errors.
- **Verification**: I/O (adversarial fixtures, future).

### REQ-MODEL-004 — Content validation
- **Statement**: Every staged image asset MUST pass magic-byte validation and image-dimension
  validation on the staged copy (copy-then-validate), and the manifest and angle rig MUST pass
  schema sanitization before install.
- **Classification**: Reference-derived.
- **Evidence**: research/08 §2 (`hasValidMagicBytesAndBounds` main.cjs:305; `sanitizeManifest` 460;
  `sanitizeAngleRigObject` 434/497/1319; bounded copy 984–1010). The reference's own
  "TOCTOU-safe" claim is recorded as a mitigation, not a proven property (AUD-M11) — angelsword-rs
  SHOULD meet or exceed this (Proposed strengthening: re-validate at serve time, DEF/SEC posture,
  no defect preserved by obligation).
- **Dependencies**: REQ-MODEL-003.
- **Acceptance**: Corrupt/truncated/mislabelled image fixtures rejected; sanitized manifests
  survive round-trip.
- **Verification**: I/O (fixtures).

### REQ-MODEL-005 — Atomic, persistent installation
- **Statement**: Validated packages MUST be installed atomically (stage → rename) into a persistent
  per-model directory under the application's user-data area, keyed by sanitized model id; import
  MUST be idempotent per id with defined replacement behavior.
- **Classification**: Reference-derived.
- **Evidence**: research/03 §1 (staging `.stage-*` + `fs.renameSync`, main.cjs:1161–1341);
  research/11 §1.
- **Dependencies**: REQ-MODEL-004.
- **Acceptance**: Interrupted import leaves no partial install; re-import replaces cleanly.
- **Verification**: STATE; WF.

### REQ-MODEL-006 — Controlled asset serving
- **Statement**: Installed model assets MUST be served to the rendering layer through a controlled
  mechanism that re-checks path containment and the extension allowlist at request time
  (reference: custom privileged scheme `cutielab-model://`, main.cjs:1081–1110).
- **Classification**: Reference-derived (security property); the specific scheme mechanism is
  implementation detail — the obligation is the containment + allowlist re-check property.
- **Evidence**: research/03 §1; research/08 §2 (D-6 wording: containment + extension at serve;
  content validated once at staging).
- **Dependencies**: REQ-MODEL-005.
- **Acceptance**: Path-escape and disallowed-extension request fixtures denied.
- **Verification**: I/O (fixtures, future).

### REQ-MODEL-007 — Registry and removal
- **Statement**: The application MUST maintain a model registry (built-in models with metadata such
  as accent color) merged with imported models in the picker; imported models MUST be removable
  (with associated resource cleanup per REQ-AVATAR-012); built-in models are not removable.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §5 (`registry.json`; picker wiring 7654–7666; remove 7900–7903);
  research/10 §2.
- **Dependencies**: REQ-MODEL-005, REQ-UI-004.
- **Acceptance**: Import → appears with imported marker → remove → gone from picker and disk.
- **Verification**: WF.

### REQ-MODEL-008 — Session-only fallback import (superseded — DEC-01)
- **Statement**: The reference's non-persistent host path imports models as session-only blob
  resources (marked "(Web session)!") rather than persisting them (research/12 #16, judged
  intentional). **Disposition (DEC-01)**: angelsword-rs is a desktop application on macOS,
  Windows, and Linux; no web-session host exists in scope, so this reference behavior is
  **inapplicable**. A single persistent import behavior (REQ-MODEL-005) is the sole obligation.
  Identifier preserved; not deleted (DEF-16 closed as inapplicable).
- **Classification**: Reference-derived (behavior existed); superseded by DEC-01 scope.
- **Evidence**: research/12 #16; research/04 §5 (blob lifecycle `Ei()` 7893).
- **Dependencies**: DEC-01 (settled).
- **Acceptance**: Import always persists (REQ-MODEL-005); no session-only import mode exists.
- **Verification**: WF.

### REQ-MODEL-009 — Authoring-loop verifiability
- **Statement**: The application MUST provide a supported, documented way to load and verify an
  externally authored manifest without shipping a full editor UI. **Resolved (DEC-13)**: this is
  delivered through the development/test-build QA surface (deterministic manifest loading and
  inspection); production builds expose **no** advanced QA manipulation interface (the reference's
  41 ungated production hooks — defect 12 #10, DEF-10 — are corrected, not inherited).
- **Classification**: Proposed (supported verification path); resolved by DEC-13.
- **Evidence**: research/08 §4; research/03 §5; research/12 #10.
- **Dependencies**: REQ-NFR-010 (testability), REQ-NFR-008.
- **Acceptance**: Dev/test builds can load and inspect an external manifest via the QA surface;
  production builds expose no such interface (inspection test).
- **Verification**: INS; WF.

### REQ-MODEL-010 — Import error reporting
- **Statement**: Import failures (validation, extraction, install) MUST produce a specific,
  user-visible error identifying the failure class; no silent partial imports.
- **Classification**: Proposed (the reference surfaces import errors through status text; a
  structured error taxonomy is an improvement, not reference behavior); **approved (DEC-11)** as
  part of the approved model import workflows.
- **Evidence**: research/11 §5 (status-text error pattern); no reference requirement for taxonomy.
- **Dependencies**: REQ-MODEL-003/004.
- **Acceptance**: Each failure fixture yields a distinct, actionable message.
- **Verification**: WF (future).