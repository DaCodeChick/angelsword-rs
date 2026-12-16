# 01 — Distribution Inventory

All paths reference-relative to `/Users/schala/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64`.
Full byte-level listing: `work/analysis/inventory_full.txt`; asar table: `work/analysis/asar_files.json`.

## 1. Top level (Electron distribution root)

| File | Size | Role |
|---|---|---|
| `AS Adventurer CutieLab.exe` | 250,796,032 B | Electron 45.7.0 launcher (Chromium 156.0.8078.129). **Verified** via embedded version strings. Unsigned (README warns about SmartScreen). |
| `chrome_100_percent.pak`, `chrome_200_percent.pak`, `resources.pak` | — | Chromium resource packs |
| `d3dcompiler_47.dll`, `dxcompiler.dll`, `vk_swiftshader.dll`, `vulkan-1.dll`, `vk_swiftshader_icd.json` | — | Chromium GPU/ANGLE stack |
| `electron_wer.dll` | 425,472 B | Electron Windows Error Reporting shim |
| `ffmpeg.dll` | — | Chromium media |
| `icudtl.dat`, `snapshot_blob.bin`, `v8_context_snapshot.bin` | — | ICU/V8 snapshots |
| `locales/` | 55 files | Chromium locale packs |
| `LICENSE.electron.txt`, `LICENSES.chromium.html` | — | Electron/Chromium licenses |
| `README.md` | 3,150 B | First-party distribution readme |
| `resources/` | — | App payload (below) |
| `.DS_Store` | — | macOS artifact from repackaging on macOS (Dec 14); not part of the original Windows build (**Inferred**) |

## 2. `resources/`

| Entry | Size | Role |
|---|---|---|
| `app.asar` | 29,037,008 B | The application package actually loaded by Electron |
| `extracted/` | 28 MB dir | Expansion of app.asar. **Verified byte-identical** to asar contents (all 79 files: size + content equality; no extras either direction). Redundant copy — Electron loads `app.asar`, not this directory (**Verified** by `package.json#main` resolution and standard Electron packaging; extracted/ appears to be a research convenience copy). |
| `icon.ico` | 55,882 B | App/window icon (`main.cjs` ICON_PATH) |
| `scripts/spout_sender.py` | ~9 KB | Python Spout2 sender fallback (used only when the frozen exe is absent — see doc 09) |
| `spout_sender/spout_sender.exe` | 1,712,568 B | PyInstaller onedir freeze of the Spout sender (Python 3.12, console subsystem) |
| `spout_sender/_internal/` | 18 MB | PyInstaller payload: `python312.dll`, 10 CPython `.pyd` extension modules (`_bz2, _ctypes, _decimal, _hashlib, _lzma, _socket, select, unicodedata`), `base_library.zip`, `libcrypto-3.dll`, `libffi-8.dll`, `VCRUNTIME140*.dll`, `SpoutGL/` package, `spoutgl-0.1.2.dist-info/`, `spoutgl.libs/` (delvewheel-repaired `Spout-88ad0af0….dll` = Spout SDK DLL, `msvcp140-….dll`) |
| `` (empty file named with newline-ish name) | 0 B | Stray empty file; artifact (**Verified** present, zero bytes) |

PyInstaller evidence (Verified, static parse of appended CArchive):
- Magic cookie `MEI\x0c\x0b\x0a\x0b\x0e` at offset 1,712,480; big-endian fields: `pkglen=1342904, toc=1342368, tocLen=448, pyver=312`, pylib `python312.dll`.
- Embedded PYZ module name table (plain strings at TOC region offset ≈1,708,297) contains: `spout_sender` (entry module), `SpoutGL`, `SpoutGL.enums`, `SpoutGL.helpers`, `pyimod01_archive`…`pyimod04_pywin32`, `pyiboot01_bootstrap`, and ~110 stdlib modules (argparse, ctypes, json, struct-adjacent, zipfile, …). No NumPy/PIL/etc. — the bridge needs only stdlib + SpoutGL (**Verified**).

## 3. `app.asar` / `extracted/` contents (79 files)

```
/package.json                                  427 B   app manifest (see below)
/electron/main.cjs                           61,029 B   main process (unminified, commented)
/electron/preload.cjs                         2,423 B   context bridge (unminified)
/electron/vbridgerServer.cjs                 40,285 B   tracking receiver (unminified)
/dist/index.html                             25,667 B   renderer shell (unminified)
/dist/assets_bundle/index-DvIjVhCJ.js        305,562 B  first-party renderer app (minified ESM)
/dist/assets_bundle/three-vendor-Nwh9m0gS.js 467,083 B  three.js r172 (third-party)
/dist/assets_bundle/mediapipe-lazy-DZH30SZJ.js 144,857 B @mediapipe/tasks-vision (third-party, lazy)
/dist/assets_bundle/index-DZL-Vjsc.css        13,860 B   renderer stylesheet
/dist/assets/branding/  (3 PNG)                          logos/app icon
/dist/assets/models/registry.json                       model registry (1 built-in model)
/dist/assets/models/queri_lilibit/manifest.json          built-in avatar manifest
/dist/assets/models/queri_lilibit/parts/ (40 PNG)        avatar layer textures
/dist/assets/mediapipe/face_landmarker.task              MediaPipe FaceLandmarker bundled model
/dist/assets/mediapipe/wasm/vision_wasm_internal.js|.wasm MediaPipe WASM runtime
/dist/assets/scene/bg_01..bg_05 PNG                      5-layer parallax backdrop
/node_modules/ws/**  (19 files)                          ws WebSocket library
```

`package.json` (verbatim content):
```json
{
  "name": "as-adventurer-cutielab",
  "productName": "AS Adventurer CutieLab",
  "version": "1.0.0",
  "author": "Angel's Sword Studios",
  "description": "AS Adventurer CutieLab — Lightweight, Hardened 2.5D Live2D-style VTuber Studio by Angel's Sword Studios",
  "private": true,
  "main": "electron/main.cjs",
  "dependencies": {
    "@mediapipe/tasks-vision": "^1.3.0",
    "three": "^0.172.0",
    "ws": "^8.18.0"
  }
}
```
Note: `@mediapipe/tasks-vision` and `three` are **not** present as node_modules in the asar; they were bundled at build time into `dist/assets_bundle/` by the frontend bundler (Vite-style hashed chunk names + modulepreload polyfill in `index-DvIjVhCJ.js`). Only `ws` is shipped as a runtime Node dependency. (**Verified** by inventory.)

## 4. Asset inventory detail

- Avatar parts (40 PNG): wings×2, back_hair, legs×2, arms×2, capelet×2, torso_skirt, neck, potion_pouch, ears×2, face_base, cheek_blush, sclera×2, iris×2, catchlight×2, eyelashes open/closed/happy ×4, eyebrows×2, nose_dot, glasses glint/frame, side_locks×2, front_bangs, hat_beret, arm_left_sword, arm_right_potion.
- Scene layers (5 PNG): sky horizon (opaque), mid buildings, street props, tree canopy, foreground botanicals — matching `scenePlanes` in the manifest.
- MediaPipe: `face_landmarker.task` (bundle TFLite task file) + WASM loader; loaded lazily only in webcam tracking mode.

## 5. Entry points

- Desktop launch → `AS Adventurer CutieLab.exe` → Electron loads `resources/app.asar`, entry `electron/main.cjs` (**Verified**).
- Renderer entry → `dist/index.html` → module `assets_bundle/index-DvIjVhCJ.js` (imports `three-vendor-Nwh9m0gS.js`; dynamically imports `mediapipe-lazy-DZH30SZJ.js` on demand).
- Spout helper → spawned by main as `resources/spout_sender/spout_sender.exe --name=… [--cpu-share]`, stdin/stdout pipe protocol (**Verified**, doc 09).

## 6. Missing / external / dynamically loaded components

- `@mediapipe/tasks-vision` npm package: bundled into lazy chunk; package version string in bundle not conclusively located (see doc 13).
- Python 3.10+ with SpoutGL installed system-wide: **optional** external fallback used only if `spout_sender.exe` is missing (`resolveSpoutPython()` scans standard install dirs + PATH, doc 03/09).
- VTube Studio (desktop), VBridger, iFacialMocap, VTube Studio iOS: external apps that connect **to** this app's listeners; none are bundled.
- OBS Studio + Spout2 capture: external consumer of the Spout sender; not bundled.
- No model-creation/AI-generation backend is bundled (preliminary; see doc 08).