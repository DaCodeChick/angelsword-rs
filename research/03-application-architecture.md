# 03 — Application Architecture

Evidence classes: **[V]** Verified · **[S]** Source-derived · **[I]** Inferred · **[U]** Unresolved.
Renderer citations use `work/beautified/index.beauty.js` line numbers (beautified copy of `resources/extracted/dist/assets_bundle/index-DvIjVhCJ.js`). Main-process citations use `work/beautified/main.cjs.orig` line numbers (verbatim copy of `resources/extracted/electron/main.cjs`).

## 1. Process topology

The distribution is a standard three-process Electron application **[S]**:

1. **Main process** — `electron/main.cjs` (1,564 lines, non-minified, comment-annotated). Owns:
   - `BrowserWindow` creation (main.cjs:931–978) with `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`, `webSecurity: true`, `backgroundThrottling: false`, devTools gated by `isDevToolsAllowed()` (main.cjs:209–210: trusted dev origin or `ASCUTIELAB_DEBUG=1`).
   - Window size 1360×860, min 920×640, `backgroundColor '#0e1320'`, menu bar hidden (main.cjs:932–953).
   - A custom privileged scheme `cutielab-model://` (`MODEL_SCHEME`, registered via `protocol.registerSchemesAsPrivileged`, main.cjs:46) served by `protocol.handle(MODEL_SCHEME, …)` (main.cjs:1081+) that maps requests to imported-model files under `userData/models/<id>/`, re-checking the extension allowlist `ALLOWED_MODEL_ASSET_EXTS` at serve time.
   - An embedded tracking server (`vbridgerServer.cjs`) — loopback WS :8001 + UDP :21412 (VTube Studio Mobile) + UDP :49983 (iFacialMocap). See doc 07.
   - A **Spout2 helper supervisor**: spawns `resources/spout_sender/spout_sender.exe`, writes binary-framed RGBA frames to its stdin, reads newline-JSON status on stdout. See doc 09 for the full protocol.
   - Model import IPC (`models:import-dialog`, main.cjs:1161+): native file/folder dialogs, hardened ZIP extraction (Python `-I` isolated script preferred; PowerShell fallback), Zip-Slip/Zip-Bomb/symlink/reserved-name defenses, staging directory `.stage-*` then atomic `fs.renameSync` into `userData/models/<id>` (main.cjs:1161–1341).
   - IPC event sender checks: every `ipcMain.handle` begins with `isTrustedIpcEvent(e)` (main.cjs:238, usage at 1139–1460).
2. **Preload** — `electron/preload.cjs` (53 lines). Exposes `window.cutelab` with two channel families: `vbridger:*` (get-status, set-port, set-ws-enabled, set-udp, set-vts-mobile, set-allowed-ip, set-auto-approve, on-status, on-parameters) and `spout:*` (get-status, set-enabled, set-name, set-cpu-share, sendSpoutFrame, onSpoutAck, onSpoutStatus). Also `models:list`, `models:delete`, `models:import-dialog`, `isElectron: true`.
3. **Renderer** — `dist/index.html` loads `assets_bundle/index-DvIjVhCJ.js` (single first-party ESM bundle, 305,562 B minified → 9,026 lines beautified). Lazily imports `mediapipe-lazy-DZH30SZJ.js` (MediaPipe FaceLandmarker wrapper) and shares a `three-vendor-Nwh9m0gS.js` chunk (three.js r172).

## 2. Renderer module structure (beautified bundle)

The bundle is one module with a startup function (`Vn()`, invoked at the end: `Vn().catch(h => { console.error("AS Adventurer CutieLab failed to start:", h); })`, index.beauty.js:9024–9026). Major first-party classes, by beautified line:

| Symbol | Line | Role |
|---|---|---|
| `ji` | 213 | Avatar **part layer**: subdivided plane mesh + custom ShaderMaterial (see docs 04/05) |
| `qi` | 630 | Yaw/angle key interpolation helper for the angle rig |
| `Ua` | 725 | (sprite-sheet/mouth-sprite helper; consumed by `Uo()` normalizer) |
| `Ao` | 770 | **Angle rig** evaluator (`evalCh` channel interpolation at 1041, eye/sclera/iris/brow lattices at 1048–1067, `setLatticePoint` 1094, `evaluateEye/evaluateMouth/evaluateLayer`, yaw-scaled mouth 1119) |
| `Ha` | 1296 | Face-tracking **target state** + `computeIdleFallback` (1313) + expression blending (`setExpression`, presets table `Va` at 1122) |
| `ja` | 2240 | **Procedural mouth** renderer: large GLSL fragment (`qa` at 1865) with vowel viseme SDFs (uVisemeA/E/I/O/U at 1876–1880), tongue/teeth/lip-line, `uMouthX` asymmetry; uniform sync at 2373–2374 |
| `Za` | 2565 | Sprite-sheet **mouth** renderer (per-vowel sprites, `Uo()` manifest normalizer) |
| `en` | 3063 | Anime FX / expression overlay system (canvas-drawn symbols, blush glow/hatch at 3987–3996, toggles table `sn` at 3348) |
| `$e` | 3172 | **Spring** (damped oscillator) primitive used by physics |
| `tn` | 3187 | **Physics system**: named springs (pigtail L/R/Y at 3202–3204), wind gusts (`triggerGust` 3242, ambient gust scheduler 3265), jump impulses (3247–3249), ear twitch timer |
| `xn` | 3734 | Face-attribute cache incl. `blushStrength` (3756) |
| `Ln` | 4452 | **Character rig container**: layer map, `headGroup`/`bodyGroup`/`rootGroup`, `walkX` (4511), jump state machine (`triggerJump` 4802, jump constants 4821–4827), walk (4848), angle-rig driven eye/mouth evaluation (4904–4908), pigtail deform (4972–4989), per-layer head-physics coupling (5743) |
| `Rn` | 5871 | **Tracking mapper**: `config` defaults (5880–5899), `calibrateCenter` (5913), `ingestRawBatch` (5934), `mapBrowsFromRaw`, `mapMouthFromRaw`, smoothing/update |
| `An` | 6294 | (audio/SFX engine helpers; `ToggleAudioEngine` instance `L` with buffer cache, master volume, pitch-randomized one-shots) |
| `En` | 6426 | **Spout capture manager**: `captureAndSend(mainRenderer, scene, captureCamera, onCapture, onRestore)` at 6553; two readback paths — async PBO/WebGL2 (`this.pbos`) and direct `readRenderTargetPixels` (6575, 6581); IPC in-flight gate (`ipcInFlight`, latest-wins drop) with `sendSpoutFrame(width, height, true, pixelBuf)` (6578, 6581) |
| `Yn` | 6600 | Scene/backdrop manager (street parallax planes, `setBackdropMode`, `update(t, windStrength)`, `dispose`) |
| `In` | 6845 | **Webcam tracker**: MediaPipe `FaceLandmarker` loader with GPU→CPU delegate fallback (6905–6935), `getUserMedia` 640×480@30 ideal (6949–6966), rAF detect loop (6985+), blendshape→param mapping (6991–7086), head-pose extraction from `facialTransformationMatrixes` (7060–7078) |
| `zn` | 7176 | **Microphone lip-sync**: Web Audio `AnalyserNode` fftSize 2048, smoothing 0.52 (7231–7235); `sample(dt)` computes RMS level, 5 formant-band energies, viseme classifier `Go` (7123) and temporal smoothing |
| `Ca`,`ds`,`Ra` | — | three.js Raycaster / Vector2 / Plane re-exports used for pointer→world picking |

Module-level constants: default model `os = "queri_lilibit"` / `Ni = "Queri Lilibit"` (7411–7413); prototype-pollution-safe deep clone `Mi()` (7427, recursion depth cap 16); import extension allowlist `Wn = {".json",".png",".jpg",".jpeg",".webp",".mp3",".wav",".ogg"}` (7443); camera preset table `ii` (7444–7461: `stage`/`vtuber`/`closeup`/`exploded` with pos/target/fov); ambient particle field factory `Un` (7463+, 36 points, radial-gradient sprite).

## 3. Frame loop and data flow (Verified, index.beauty.js:8960–9022)

`requestAnimationFrame(fo)` drives everything:

1. dt clamped to [0.001, 0.05] s; if paused (`z`) the loop no-ops.
2. If not receiving live tracking, `Ha.computeIdleFallback(dt, pointerX, pointerY, cursorGaze, speechActive)` synthesizes idle gaze/head motion.
3. Mic mode: `zn.sample(dt)` overrides mouth params (8973–8990).
4. `Rn.update(dt, fallback)` → smoothed tracking frame `W` (headYaw/Pitch/Roll, eyes, mouth, brows).
5. Keyboard walk input (`a/d/arrows` → `he`, `w/s` → `pe`, `q/e` → rotation `He`); camera look: when cursor-gaze toggle `G` is on and not in exploded view, yaw/pitch follow the pointer, otherwise slow Lissajous auto-sway (9000–9003).
6. `Ln.update(dt, W, walkVel, yaw, pitch, roll, headFromTracking, walkDepth)` → rig state `mt` (returns `windStrength` for the scene).
7. Scene update `Yn.update(t, mt.windStrength)`; particle update.
8. Camera: exponential smoothing `1 - exp(-dt*7.5)` toward target `X`/`Z`; stage-mode parallax offset; FOV easing; `lookAt(Q)`.
9. Render `setClearColor(0,0,0,0)` + `renderer.render(scene, camera)`.
10. If Spout active: copy camera pose into capture camera `B`, hide/show scene per `includeScene`, and `En.captureAndSend(...)` (9005–9016) — see doc 09.
11. Every ~95 ms, HUD readouts update (9017+), including viseme label from `Cn(W)`.

## 4. Configuration and persistence

- **Renderer persistence** is `localStorage` only. Keys observed: `as_cutielab_active_model`, `as_cutielab_tracking_mode` (vbridger|vts_mobile|ifacial|webcam|mic), `as_cutielab_webcam_device`, `as_cutielab_mic_device`, `as_cutielab_mic_gain` (0.4–2.5), `as_cutielab_breathing`, `as_cutielab_invert_gaze_x`, `as_cutielab_invert_pitch`, `as_cutielab_invert_roll`, `as_cutielab_head_sens` (0.2–1.8), `as_cutielab_mouth_open_sens` (0–1.8), `as_cutielab_mouth_pos_sens` (0–1.8), `as_cutielab_frown_smile_bias` (−1..1), `as_cutielab_brow_furrow_sens` (0.2–2.5), `as_cutielab_blush_strength` (0–2), `as_cutielab_viseme_snap` (0–1), `as_cutielab_vts_mobile_ip/port`, `as_cutielab_ifacial_ip/port`, `as_cutielab_spout_compat` (index.beauty.js:7880–7905, 8163–8180).
- **Main process persistence**: imported models live on disk at `userData/models/<id>` (main.cjs:982–986); no settings file was found for the main process (tracking/spout settings are per-session in-memory; spout compat is mirrored in renderer localStorage).
- **Bootstrapping via URL query**: `?model=`, `?cam=`, `?toggle=`, `?nosplash=1`, injected from env vars `ASCUTIELAB_MODEL`, `ASCUTIELAB_CAM`, `ASCUTIELAB_CUSTOM_TOGGLE`, `ASCUTIELAB_NOSPLASH` (main.cjs:957–962; consumed at index.beauty.js:7858–7876). Splash hides after `max(250, 1650 - elapsedMs)` (7884–7886).

## 5. QA/debug surface (Verified)

`window.__cutelabDebug` (aliased `window.asCutieLabRuntime`) is exported unconditionally in the production bundle (index.beauty.js:8643–9008): ~40 hooks for deterministic stepping (`stepPhysics`, `setParams`, `setViseme`, `ingestRaw`, `setCustomToggle` with fixed-dt settle loops), state introspection (`getStats`, `getMemoryInfo`, `getMouthState`, `getToggleSchema`, `getRigTransforms`, `getCameraState`), and control (`switchModel`, `setCamera`, `setSpoutPreview`, `setPaused`, `loadCustomManifestForQa`, `testMicClassifier`, `testWebcamLandmarker`). This indicates an automated QA harness was used against the shipped build; it is reachable from DevTools in production builds.

## 6. Failure and lifecycle handling

- `beforeunload` tears down webcam, mic, audio, Spout capture, scene, particles, and revokes all imported-model blob URLs (index.beauty.js:8631–8637).
- Main process: `window-all-closed` → `app.quit()` (main.cjs:1554 area); Spout helper receives `quit` command, `kill()` after 400 ms grace (doc 09).
- Load race protection in model switching: monotonic token `Ai` guards `Es()` so stale loads are discarded (index.beauty.js:7890–7902).