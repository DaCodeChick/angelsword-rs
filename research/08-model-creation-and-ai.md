# 08 — Model Creation & AI

## 1. Finding: no generative AI or in-app model authoring (Verified by exhaustive bundle review)

A full read of the 9,026-line renderer bundle, `main.cjs`, `preload.cjs`, `vbridgerServer.cjs`, and the asset tree found **no** generative-AI feature: no image-generation backend, no local inference server, no LLM/diffusion endpoints, no network calls to any AI service (the only outbound-capable code paths are LAN tracking UDP/WS and loopback IPC). The only ML component shipped is **Google MediaPipe FaceLandmarker** (`assets/mediapipe/face_landmarker.task` + WASM), used purely for *face tracking*, not model creation (doc 07 §4).

The name "CutieLab" and marketing-adjacent strings do not correspond to any creation tooling in v1.0.0.

## 2. What "model creation" consists of in this distribution

Model authoring is **out-of-app**: the user supplies an external package, which the app validates and imports. Two consumption formats (doc 04 §5):

1. **ZIP bundle** (`CutieLab Model Archive`) or **folder** picked via native dialog — Electron path (main.cjs:1161–1341).
2. **Folder picker in web fallback** (`<input webkitdirectory>`, index.beauty.js:8183–8240).

A package must contain `manifest.json` (≤4 MB) + `parts/` directory; layers 3..120 (web path) with the schema documented in doc 04. Optional extras: `angleRigFile` JSON (sanitized by `sanitizeAngleRigObject`, main.cjs:434), `mouthSprites` sprite sheets, `customToggles` with SFX (`{startup, idle, end}` audio files, extensions `.mp3/.wav/.ogg`).

### Import security pipeline (Verified, main.cjs)

- ZIP extraction prefers a trusted local Python run with `-I` isolated mode and a fail-closed policy; if no Python is found it falls back to an absolute-path System32 PowerShell script (main.cjs:1181–1276). Both enforce: ≤300 entries, per-entry ≤25 MB, total ≤200 MB, extension allowlist, no symlinks, no absolute/ADS paths, no `..`/dotfiles/trailing dots/spaces, Windows reserved names blocked, Zip-Slip containment check, depth ≤6 segments, `__MACOSX` skipped.
- After extraction: `findManifestRoot`, symlink rejection on manifest/parts, `sanitizeManifest` + `sanitizeAngleRigObject`, per-file staging with bounded copy (`copyFileBounded`, TOCTOU-safe: validates the *staged* copy's magic bytes and image dimensions, `hasValidMagicBytesAndBounds`, main.cjs:305), then atomic rename into `userData/models/<id>`.
- Served back to the renderer through the privileged `cutielab-model://` scheme with re-validation at request time (main.cjs:1081–1110).
- Renderer-side web import enforces the same limits independently and holds files as blob URLs for the session only (not persisted).

## 3. AI-adjacent runtime features (non-generative)

- **MediaPipe FaceLandmarker** — offline, local, GPU/CPU delegate fallback (doc 07 §4). Exact bundled `@mediapipe/tasks-vision` version: Unresolved (see doc 13; package.json declares `^1.3.0`).
- **FFT viseme classifier** — hand-tuned heuristic (function `Go`, index.beauty.js:7123), not learned: fixed linear band-ratio weights, power-2.35 sharpening, argmax dominant vowel (full formulas in doc 07 §5).
- **Idle/demo behaviors** — procedural (idle fallback, demo speech button drives fixed viseme tables, doc 06/07).

## 4. QA tooling as a proxy for the authoring loop

`window.__cutelabDebug.loadCustomManifestForQa(manifest)` (index.beauty.js:8857–8880) accepts an arbitrary manifest object at runtime, loads it against the built-in model's part-URL base, and reports disabled basic toggles/custom ids — evidence that custom manifests were exercised through this hook during development rather than through any shipped editor UI. Combined with `setPreset/setToggle/setCustomToggle/stepPhysics/getToggleSchema`, the shipped "creation" story is: author JSON+PNG externally → import → verify via debug hooks.