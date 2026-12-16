# 08 — Model Creation & AI

> Reconciled against `audit/`: TOCTOU wording softened to match what the code actually guarantees (AUD-M11/D-6), serve-time revalidation scoped (containment + extension only), Demo Speech wording fixed (AUD-M3), tasks-vision version resolved, depth-limit clarification (D-5).

## 1. Finding: no generative AI or in-app model authoring (Verified by exhaustive bundle review)

A full read of the 9,026-line renderer bundle, `main.cjs`, `preload.cjs`, `vbridgerServer.cjs`, and the asset tree found **no** generative-AI feature: no image-generation backend, no local inference server, no LLM/diffusion endpoints, no network calls to any AI service (the only outbound-capable code paths are LAN tracking UDP/WS and loopback IPC). The only ML component shipped is **Google MediaPipe FaceLandmarker** (`assets/mediapipe/face_landmarker.task` + WASM), used purely for *face tracking*, not model creation (doc 07 §4).

The name "CutieLab" and marketing-adjacent strings do not correspond to any creation tooling in v1.0.0.

## 2. What "model creation" consists of in this distribution

Model authoring is **out-of-app**: the user supplies an external package, which the app validates and imports. Two consumption formats (doc 04 §5):

1. **ZIP bundle** (`CutieLab Model Archive`) or **folder** picked via native dialog — Electron path (main.cjs:1161–1341).
2. **Folder picker in web fallback** (`<input webkitdirectory>`, index.beauty.js:7904–7960 — `de.files` processing at 7904; anchor corrected in the final correction pass, closure-audit REG-1).

A package must contain `manifest.json` (≤4 MB) + `parts/` directory; layers 3..120 (web path) with the schema documented in doc 04. Optional extras: `angleRigFile` JSON (sanitized by `sanitizeAngleRigObject`, main.cjs:434), `mouthSprites` sprite sheets, `customToggles` with SFX (`{startup, idle, end}` audio files, extensions `.mp3/.wav/.ogg`).

### Import security pipeline (Verified, main.cjs)

- ZIP extraction prefers a trusted local Python run with `-I` isolated mode and a fail-closed policy; if no Python is found it falls back to an absolute-path System32 PowerShell script (main.cjs:1181–1276). Both enforce: ≤300 entries, per-entry ≤25 MB, total ≤200 MB, extension allowlist, no symlinks, no absolute/ADS paths, no `..`/dotfiles/trailing dots/spaces, Windows reserved names blocked, Zip-Slip containment check, depth ≤6 segments, `__MACOSX` skipped.
- After extraction: `findManifestRoot`, symlink rejection on manifest/parts, `sanitizeManifest` + `sanitizeAngleRigObject`, per-file staging with bounded copy (`copyFileBounded`, main.cjs:984–1010 — comment tags `Security [M-3, M-5]`; **wording corrected during reconciliation, AUD-M11**: the code copies via bounded reads and then validates the *staged copy's* magic bytes/dimensions, which mitigates TOCTOU swap attacks on the source, but "TOCTOU-safe" is a design-intent characterization, not a demonstrated property; the source path can still be re-opened between checks), then atomic rename into `userData/models/<id>`.
- Served back to the renderer through the privileged `cutielab-model://` scheme with **path-containment and extension re-validation at request time** (main.cjs:1081–1110; content was validated once at staging — no content re-check at serve time).
- Renderer-side web import enforces the same limits independently and holds files as blob URLs for the session only (not persisted).
- Depth-limit clarification (D-5): extractor rejects entries deeper than **6** path segments; the staging/copy walk caps at **≤4** — two distinct limits, both Verified.

## 3. AI-adjacent runtime features (non-generative)

- **MediaPipe FaceLandmarker** — offline, local, GPU/CPU delegate fallback (doc 07 §4). Bundled `@mediapipe/tasks-vision` version string `"1.3.0"` located during reconciliation at `mediapipe.beauty.js:3154`, consistent with the `^1.3.0` declaration (closes doc 13 #2).
- **FFT viseme classifier** — hand-tuned heuristic (function `Go`, index.beauty.js:7123), not learned: fixed linear band-ratio weights, power-2.35 sharpening, argmax dominant vowel with 0.1 hysteresis (full formulas doc 07 §5).
- **Idle/demo behaviors** — procedural (idle fallback; the "Demo Speech" button drives the pseudo-viseme cycle of `computeIdleFallback`, 1356–1362 — no speech synthesis or audio playback; doc 12 #7).

## 4. QA tooling as a proxy for the authoring loop

`window.__cutelabDebug.loadCustomManifestForQa(manifest)` (index.beauty.js:8787) accepts an arbitrary manifest object at runtime, loads it against the built-in model's part-URL base, and reports disabled basic toggles/custom ids — evidence that custom manifests were exercised through this hook during development rather than through any shipped editor UI. Combined with `setPreset/setToggle/setCustomToggle/stepPhysics/getToggleSchema`, the shipped "creation" story is: author JSON+PNG externally → import → verify via debug hooks.