# 02 — Dependencies and Licensing

## First-party components

| Component | Evidence |
|---|---|
| `electron/main.cjs`, `preload.cjs`, `vbridgerServer.cjs` | Header comments "AS Adventurer CutieLab — Hardened … (Angel's Sword Studios)"; audit-item tags `[H-1]…[L-4]` referencing an internal "Independent Pre-Release Security Audit" (source-derived; the audit itself is not in the distribution) |
| `dist/assets_bundle/index-DvIjVhCJ.js` | First-party app logic (minified) |
| `dist/index.html`, `index-DZL-Vjsc.css` | First-party UI |
| `scripts/spout_sender.py` | First-party (docstring credits Angel's Sword Studios; same audit tags) |
| Assets (model parts, scene, branding) | First-party artwork |

## Third-party runtime dependencies

| Dependency | Version | Where | Purpose | License |
|---|---|---|---|---|
| Electron | 45.7.0 | launcher exe | App runtime | MIT (`LICENSE.electron.txt`) |
| Chromium | 156.0.8078.129 | launcher exe | Rendering/IPC | BSD etc. (`LICENSES.chromium.html`, 5.7 MB) |
| three.js | r172 (`revision: "172"` in vendor chunk; package.json `^0.172.0`) | `three-vendor-Nwh9m0gS.js` | WebGL scene/render | MIT (no license file bundled in asar; upstream three.js is MIT) |
| ws | declared `^8.18.0`; **bundled `node_modules/ws/package.json` version 8.23.1** (reconciled, audit AUD-I1 — earlier note left the bundled version unstated) | asar | VBridger WS server | MIT (`node_modules/ws/LICENSE`, 1,183 B) |
| @mediapipe/tasks-vision | declared `^1.3.0`; **bundled version string `"1.3.0"` located in the lazy chunk during reconciliation** (`mediapipe.beauty.js:3154`) | `mediapipe-lazy-DZH30SZJ.js` + `assets/mediapipe/` | Offline FaceLandmarker tracking | Apache-2.0 upstream; **no license file bundled** |
| MediaPipe FaceLandmarker model + WASM | model version not embedded in `.task` metadata inspected | `assets/mediapipe/face_landmarker.task`, `wasm/vision_wasm_internal.*` | Face mesh inference | Google MediaPipe (Apache-2.0 upstream); not bundled |
| SpoutGL (Python) | 0.1.2 | `spout_sender/_internal/spoutgl-0.1.2.dist-info/METADATA` | Spout2 bindings | BSD-3-Clause (Jason Lai); license file present in dist-info |
| Spout SDK DLL | undetermined version | `SpoutGL/Spout.dll` (500,736 B), identical sha256 to `spoutgl.libs/Spout-88ad0af0….dll` | Shared texture streaming | Spout2 (license terms not bundled) |
| CPython | 3.12 | `python312.dll` in `_internal` | Frozen helper runtime | PSF (not bundled) |
| PyInstaller | 6.x layout (onedir, `pyi-` options strings) | `spout_sender.exe` | Freezing toolchain | GPL-3.0-with-bundling-exception upstream; no notice bundled |
| delvewheel | 1.13.2 patch shim visible in `SpoutGL/__init__.py` | `_internal/SpoutGL/__init__.py` | Wheel DLL repair | n/a |
| Vite-style modulepreload polyfill | — | head of `index-DvIjVhCJ.js` | Build tooling artifact | n/a |

## Licensing observations (facts, not recommendations)

- Bundled licenses: Electron, Chromium, ws, SpoutGL (dist-info), plus SpoutGL LICENSE file.
- **Not bundled**: three.js license text, MediaPipe license text, CPython/PSF, PyInstaller, Spout SDK license, ffmpeg (Chromium-bundled).
- No NOTICE/OSS attribution file exists anywhere in the distribution (**Verified** by full inventory).
- `package.json` marks the app `"private": true`; no app-level LICENSE file exists.

## Relationship map

```
Electron main.cjs
 ├─ require ./vbridgerServer.cjs ── require 'ws' (asar node_modules)      [Node runtime]
 ├─ spawn spout_sender.exe (PyInstaller) ── embeds scripts/spout_sender.py source module
 │        └─ import SpoutGL ── _spoutgl.pyd ── Spout.dll (Spout2 SDK)     [Python 3.12, frozen]
 └─ (fallback) spawn system python.exe -E scripts/spout_sender.py         [only if exe absent]

Renderer index-DvIjVhCJ.js
 ├─ import three-vendor chunk (three r172)
 └─ dynamic import mediapipe-lazy chunk ── loads assets/mediapipe/wasm + face_landmarker.task
```

## Dynamic/optional dependencies

- System Python 3.10–3.13 with `SpoutGL` importable — probed via `resolveSpoutPython()` (`main.cjs`: candidates from `%LOCALAPPDATA%\Programs\Python\Python31x`, `Program Files`, PATH, env `ASCUTIELAB_PYTHON`; excludes WindowsApps and app dirs).
- PowerShell 5.1 (`%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`) — ZIP-extraction fallback when no trusted Python exists for `.zip` model import.
- Windows webcam/microphone devices via Chromium `getUserMedia` (permission gated).