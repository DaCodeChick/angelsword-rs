# AS Adventurer CutieLab v1.0.0 — Research Index

Reference root (immutable, read-only): `/Users/schala/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64`
Reference-relative paths below are relative to this root.

Research workspace (outside reference root):
- `research/` — this documentation set.
- `work/beautified/` — beautified copies of minified bundles (`*.orig.*` = verbatim copies; `*.beauty.js` = beautified).
- `work/analysis/` — inventory (`inventory_full.txt`), asar file table (`asar_files.json`).

## Component summary

| Component | Path (reference-relative) | Role | First/Third party |
|---|---|---|---|
| Electron launcher exe | `AS Adventurer CutieLab.exe` | Electron 45.7.0 / Chromium 156.0.8078.129 host | Third-party (Electron) |
| App archive | `resources/app.asar` | 79-file app package | First-party + vendored deps |
| Extracted app | `resources/extracted/` | Byte-identical expansion of app.asar (**Verified**: all 79 files compared by size+content) | — |
| Electron main | `resources/extracted/electron/main.cjs` | Main process (window, IPC, Spout supervision, model import) | First-party |
| VBridger/tracking server | `resources/extracted/electron/vbridgerServer.cjs` | WS + 2×UDP tracking receiver | First-party |
| Preload | `resources/extracted/electron/preload.cjs` | `window.cutelab` context bridge | First-party |
| Renderer bundle | `resources/extracted/dist/assets_bundle/index-DvIjVhCJ.js` | Three.js renderer, animation, tracking, UI (minified, 305,562 B) | First-party |
| three.js vendor chunk | `.../three-vendor-Nwh9m0gS.js` | three.js r172 (`revision: "172"`) | Third-party |
| MediaPipe lazy chunk | `.../mediapipe-lazy-DZH30SZJ.js` | @mediapipe/tasks-vision FaceLandmarker loader (dynamic import) | Third-party |
| Renderer HTML/CSS | `resources/extracted/dist/index.html`, `.../index-DZL-Vjsc.css` | Full UI shell | First-party |
| Built-in model | `resources/extracted/dist/assets/models/queri_lilibit/` | manifest.json + 39 part PNGs (all referenced) | First-party (assets) |
| Model registry | `.../assets/models/registry.json` | Default model table | First-party |
| MediaPipe runtime | `.../assets/mediapipe/face_landmarker.task`, `wasm/vision_wasm_internal.{js,wasm}` | Offline face tracking models | Third-party (Google) |
| Scene backdrop | `.../assets/scene/bg_0*.png` (5 layers) | "Cozy Street" parallax backdrop | First-party (assets) |
| Branding | `.../assets/branding/*.png` | Logos | First-party |
| ws module | `resources/extracted/node_modules/ws/` | WebSocket server (package.json says ^8.18.0) | Third-party |
| Spout bridge script | `resources/scripts/spout_sender.py` | Stdin-framed → Spout2 sender (Python 3) | First-party |
| Spout frozen exe | `resources/spout_sender/spout_sender.exe` + `_internal/` | PyInstaller onedir freeze (Python 3.12) of the bridge | First-party wrapper + third-party libs |
| SpoutGL | `resources/spout_sender/_internal/SpoutGL/` | Spout2 Python wrapper 0.1.2 (BSD-3, Jason Lai) | Third-party |

## Milestone status

| Doc | Topic | Status |
|---|---|---|
| 01 | Distribution inventory | ✅ Complete |
| 02 | Dependencies & licensing | ✅ Complete |
| 03 | Application architecture | ✅ Complete (main, preload, VBridger server, Spout supervision, renderer module map, frame loop, QA surface) |
| 04 | Avatar representation | ✅ Complete (manifest schema, layer mesh, angle rig, mouth mechanisms, import formats) |
| 05 | Rendering pipeline | ✅ Complete (shaders, multi-view atlas, cameras, backdrop, capture path) |
| 06 | Animation & deformation | ✅ Complete (springs, wind, jump/walk, per-layer deform, angle rig, expressions, audio FX) |
| 07 | Tracking & input | ✅ Complete (all 5 sources, mapping formulas, MediaPipe & mic classifier, hotkeys) |
| 08 | Model creation & AI | ✅ Complete (no generative AI; import pipeline; QA-hook evidence) |
| 09 | Frame output & Spout | ✅ Complete (end-to-end protocol recovered) |
| 10 | Interface & workflows | ✅ Complete (all control groups, workflows, status surface) |
| 11 | Runtime & resources | ✅ Complete |
| 12 | Observed defects | ✅ Complete (19 observations; #14 corrected in place) |
| 13 | Unresolved findings | ✅ Complete (7 open, 1 closed) |
| 14 | Research summary | ✅ Complete |

Renderer bundle read status: `index-DvIjVhCJ.js` read **end-to-end** (beautified lines 1–9,026). `mediapipe-lazy-*.js` / `three-vendor-*.js` treated as vendor code; skimmed only where needed to establish first-party behavior (MediaPipe options, three revision).

## Cross-document dependencies

- 03 (architecture) → 09 (Spout protocol), 07 (tracking transports), 08 (import pipeline).
- 04 (avatar format) → 05 (layer rendering), 06 (rig-driven animation).
- 05 (capture path) → 09 (frame protocol); 05 §5 summarizes, 09 is authoritative.
- 06/07 share the tracking-parameter contract (`ingestRawBatch`, doc 07 §6) and physics inputs (doc 06).
- 10 (UI) references config keys from 03 §4 and modes from 07; 11 (runtime) references 09, 07, 08.
- 12/13 collect anomalies across all docs; corrections preserve traceability (e.g., 12 #14).

## Evidence coverage

- Read in full: `main.cjs`, `preload.cjs`, `vbridgerServer.cjs`, `spout_sender.py`, `dist/index.html`, `registry.json`, `queri_lilibit/manifest.json`, renderer bundle `index-DvIjVhCJ.js` (all 9,026 beautified lines).
- Statically inspected (no execution): launcher exe strings, `spout_sender.exe` PyInstaller cookie + PYZ TOC string table.
- Asset inventory: full tree with sizes (`work/analysis/inventory_full.txt`); asar↔extracted byte comparison (`work/analysis/asar_check.mjs`, `asar_files.json`).
- Remaining by design: vendor chunk internals (three.js, MediaPipe) not treated as first-party; frozen exe not decompiled (doc 13 #1).

## Key verified facts (quick reference)

- `resources/extracted/` ≡ `resources/app.asar` byte-for-byte (Verified, automated comparison of all 79 entries).
- Electron 45.7.0, Chromium 156.0.8078.129 (Verified, strings in launcher exe).
- three.js r172 (Verified, `revision: "172"` in vendor chunk).
- `spout_sender.exe` = PyInstaller onedir bundle, Python 3.12 (Verified, PyInstaller cookie: `pkglen=1342904, toc=1342368, toclen=448, pyver=312`, pylib `python312.dll`); embedded PYZ module table contains entry module `spout_sender` plus `SpoutGL`, `SpoutGL.enums`, `SpoutGL.helpers` and stdlib (Verified by string table extraction from the archive TOC region).
- Spout frame protocol magic: `0x43544C42` ("CTLB" frame), `0x4354434D` ("CTCM" command) (Verified, main.cjs + spout_sender.py agree).

## Unresolved findings tracker

See `13-unresolved-findings.md`. Open items:
1. Whether the frozen `spout_sender.exe` bytecode is byte-identical to `scripts/spout_sender.py` (Inferred: same source/protocol; not decompiled).
2. MediaPipe `@mediapipe/tasks-vision` exact version (package.json says ^1.3.0; bundle version string not located).
3. Stray 0-byte file under `resources/` (origin unknown).
4. MediaPipe `face_landmarker.task` model variant/revision provenance.
5. Security-audit tags `[H-1]…[L-4]` in main.cjs comments — audit document not shipped.
6. Python-vs-PowerShell ZIP-extraction path taken on typical user machines (machine-dependent).
7. All dynamic/runtime claims remain source-derived (no execution performed; out of scope).

Closed: former item "40th unreferenced part PNG" — corrected; parts/ matches manifest 1:1 (docs 04 §6, 12 #14, 13 #4).