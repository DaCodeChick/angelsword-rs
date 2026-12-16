# AS Adventurer CutieLab v1.0.0 — Research Index

> **Reconciled 2026-12-16** against the independent audit in `~/Documents/GitHub/angelsword-rs/audit/`. Every audit finding (AUD-H1…H3, AUD-M1…M11, AUD-L1…L16, AUD-I1…I7, discrepancies D-1…D-8) was independently re-verified against primary evidence; dispositions are in `reconciliation/finding-dispositions.md`. Corrections below are marked inline where they change a prior claim.

Reference root (immutable, read-only): `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64`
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
| ws module | `resources/extracted/node_modules/ws/` | WebSocket server (package.json declares ^8.18.0; **bundled version is 8.23.1** — `node_modules/ws/package.json`, Verified) | Third-party |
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
| 12 | Observed defects | ✅ Complete (19 observations; #14 corrected in place; #1/#5/#7/#11 corrected during reconciliation) |
| 13 | Unresolved findings | ✅ Reconciled (items 1–2 re-adjudicated with audit evidence; numbering gap fixed) |
| 14 | Research summary | ✅ Reconciled (spring count, transport wording, equivalence claim corrected) |

All milestone statuses are **source-complete**, not behavior-complete: the procedural mouth shader is *recovered as source* but its visual/runtime completeness was not demonstrated (audit D-8/I7) — see `reconciliation/unresolved-findings.md`.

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
- `spout_sender.exe` = PyInstaller onedir bundle, Python 3.12 (Verified, PyInstaller cookie: `pkglen=1342904, toc=1342368, toclen=448, pyver=312`, pylib `python312.dll`). **Corrected during reconciliation (audit AUD-L4, re-verified against `audit/artifacts/pyz_toc.txt`):** `spout_sender` is **not** a PYZ module — the PYZ contains 112 modules (`SpoutGL`, `SpoutGL.enums`, `SpoutGL.helpers` + ~109 stdlib/bootloader); `spout_sender` itself is a **CArchive top-level entry** (typeFlag `s`, stored size 6,179 B). The earlier "PYZ contains spout_sender" claim was a string-scan false attribution.
- Spout frame protocol magic (harmonized labeling, audit D-3): frame packets use `0x43544C42` (little-endian wire bytes `42 4C 54 43`, big-endian ASCII reading "CTLB"), command packets use `0x4354434D` (LE wire bytes `4D 43 54 43` = "MCTC", big-endian ASCII reading "CTCM") (Verified, main.cjs:74–75 + spout_sender.py agree). Hex constants + LE wire bytes are canonical; "CTLB"/"CTCM" are convenience labels only.
- Bundled `@mediapipe/tasks-vision` version string `"1.3.0"` located in the lazy chunk (`mediapipe.beauty.js:3154`), consistent with the `^1.3.0` declaration (reconciled; closes tracker item 2).
- `ws` bundled version 8.23.1 (`node_modules/ws/package.json`, Verified) — reconciled addition (audit AUD-I1).
- Frozen-helper equivalence: frozen `spout_sender` bytecode vs `scripts/spout_sender.py` re-compared during reconciliation via audit artifacts (host interpreter `marshal` load — deserialization succeeds): identical function sets and code-object names, protocol magics present. **Residual differences corrected in the final correction pass (closure-audit REG-5):** frozen-only scalars 16/80/64/4 are all literal source constants; the live-only 2 sits in the host-generated `__annotate__`; the frozen stats-key tuple (9 strings) equals the shipped source's stats dict exactly. All differences are representational compiler (constant-folding) differences, not content differences. Equivalence holds at name/structure/content level; opcode-level identity remains Unresolved solely for lack of a faithful 3.12 disassembly (historical reconciliation wording left unaltered; see `final-corrections/correction-record.md`).

## Unresolved findings tracker

See `13-unresolved-findings.md` and `reconciliation/unresolved-findings.md`. Open items after reconciliation:
1. Frozen `spout_sender.exe` bytecode vs `scripts/spout_sender.py` — **partially resolved**: name/structure/content equivalence Verified at the code-object level (residual differences shown to be representational compiler artifacts, all source-attested); full opcode-level identity still Unresolved (no faithful Python 3.12 disassembly available; the host marshal does load the 3.12 code object).
2. ~~MediaPipe `@mediapipe/tasks-vision` exact version~~ — **Resolved**: `"1.3.0"` string located in `mediapipe.beauty.js:3154` (independently confirmed).
3. Stray 0-byte file under `resources/` — filename now characterized as the single byte `0x1B` (ESC); origin still unknown.
4. MediaPipe `face_landmarker.task` model variant/revision provenance — unchanged (Unresolved).
5. Security-audit tags `[H-1]…[L-4]` in main.cjs comments — audit document not shipped (Unresolved).
6. Python-vs-PowerShell ZIP-extraction path taken on typical user machines (machine-dependent; Unresolved).
7. All dynamic/runtime claims remain source-derived (no execution performed; out of scope).
8. **New (reconciled):** semantics of the boolean argument in `SpoutGL.Sender.sendImage(...)` (`invert` position) — pybind11 signature not statically recoverable from `_spoutgl.cp312-win_amd64.pyd`; the end-to-end frame-orientation claim is therefore Partially-Unresolved (audit AUD-M6).
9. **New (reconciled):** row/column-major interpretation of MediaPipe `facialTransformationMatrixes[0].data` (the Eigen column-major assumption is not attested in-distribution); the angle *assignments* hold as written for either layout reading, but the physical yaw/pitch/roll correspondence does not (audit AUD-H1 nuance).

Closed: former item "40th unreferenced part PNG" — corrected; parts/ matches manifest 1:1 (docs 04 §6, 12 #14, 13 #4).