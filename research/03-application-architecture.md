# 03 — Application Architecture

> Reconciled against `audit/` (see `reconciliation/`): class identities `An`/`Yn`/`Ua` corrected (AUD-M1, AUD-L8), transport/backpressure wording corrected (AUD-H3), all renderer citations past line 7300 re-anchored (AUD-M8), auto-approve/port-fallback facts added (AUD-M9).

Evidence classes: **[V]** Verified · **[S]** Source-derived · **[I]** Inferred · **[U]** Unresolved.
Renderer citations use `work/beautified/index.beauty.js` line numbers (beautified copy of `resources/extracted/dist/assets_bundle/index-DvIjVhCJ.js`). Main-process citations use `work/beautified/main.cjs.orig` line numbers (verbatim copy of `resources/extracted/electron/main.cjs`).

## 1. Process topology

The distribution is a standard three-process Electron application **[S]**:

1. **Main process** — `electron/main.cjs` (1,564 lines, non-minified, comment-annotated). Owns:
   - `BrowserWindow` creation (main.cjs:931–978) with `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`, `webSecurity: true`, `backgroundThrottling: false`, devTools gated by `isDevToolsAllowed()` (main.cjs:209–210: trusted dev origin or `ASCUTIELAB_DEBUG=1`).
   - Window size 1360×860, min 920×640, `backgroundColor '#0e1320'`, menu bar hidden (main.cjs:932–953).
   - A custom privileged scheme `cutielab-model://` (`MODEL_SCHEME`, registered via `protocol.registerSchemesAsPrivileged`, main.cjs:46) served by `protocol.handle(MODEL_SCHEME, …)` (main.cjs:1081–1110) that maps requests to imported-model files under `userData/models/<id>/`, re-checking **path containment and the extension allowlist `ALLOWED_MODEL_ASSET_EXTS`** at serve time. *Corrected during reconciliation (audit M11/D-6 wording):* serve-time validation re-checks containment + extension only; content (magic bytes, dimensions) was validated once at import staging, not re-validated at serve time.
   - An embedded tracking server (`vbridgerServer.cjs`) — loopback WS :8001 + UDP :21412 (VTube Studio Mobile) + UDP :49983 (iFacialMocap). **Port fallback chain `[8001, 8002, 8003, 8010]`** (main.cjs:1540) and **auto-approve defaults ON** (`autoApprove: true`, main.cjs:644; server-side `?? true`, vbridgerServer.cjs:241) — added during reconciliation (audit AUD-M9). See doc 07.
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
| `Ua` | 725 | **Corrected (audit AUD-L8):** angle-rig **keyframe channel track** class — fields `vals`, `yawSlopes`, `nYaw`, `nPitch`; constructor precomputes per-row yaw slopes via `qi` interpolation. It is *not* a sprite-sheet helper; the sprite-sheet normalizer is the function `Uo()` (2398) |
| `Ao` | 770 | **Angle rig** evaluator (`evalCh` channel interpolation at 1041, eye/sclera/iris/brow lattices at 1048–1067, `setLatticePoint` 1094, `evaluateEye/evaluateMouth/evaluateLayer`, yaw-scaled mouth 1119) |
| `Ha` | 1296 | Face-tracking **target state** + `computeIdleFallback` (1313) + expression blending (`setExpression`, presets table `Va` at 1122) |
| `ja` | 2240 | **Procedural mouth** renderer: large GLSL fragment (`qa` at 1865) with vowel viseme SDFs (uVisemeA/E/I/O/U at 1876–1880), tongue/teeth/lip-line, `uMouthX` asymmetry; uniform sync at 2373–2374 |
| `Za` | 2565 | Sprite-sheet **mouth** renderer (per-vowel sprites, `Uo()` manifest normalizer) |
| `en` | 3063 | Anime FX / expression overlay system (canvas-drawn symbols, blush glow/hatch at 3987–3996, toggles table `sn` at 3348) |
| `$e` | 3172 | **Spring** (damped oscillator): `constructor(stiffness=120, damping=12, maxAbs=2.2)`; `step(target, dt)` clamps `dt ≤ .033`, integrates `acc = (target−value)·stiffness − velocity·damping + s` (semi-implicit Euler), **reflects velocity `×−0.22` on `±maxAbs` overshoot**; `kick(v)` adds directly to velocity (3172–3186). *Third parameter is an **abs amplitude bound with bounce**, not "mass/scale" (audit AUD-H2 — original claim corrected; see doc 06 §1)* |
| `tn` | 3187 | **Physics system**: **35 named springs** (3189–3223; corrected during reconciliation — original said "~20", audit said 33, actual `new $e(` count is 35: ahoge X/Y, bhMid/TX/TY, bg mid/tip/Y, side-lock L/R mid+tip, tie, pigtail L/R/Y, irisJig X/Y, clJig X/Y, lashBnc L/R, ear L/R, wing L/R, capelet X/Y, pouch X/Y, skirt X/Y, bodyYaw, bodyRoll), wind gusts (`triggerGust` 3242, ambient gust scheduler 3265), jump impulses (`triggerJumpImpulse` 3247), ear twitch (`triggerEarTwitch` 3244), blink-driven lash/cloth jiggle kicks (3254–3263; doc 06 §2) |
| `xn` | 3734 | Face-attribute cache incl. `blushStrength` (3756) |
| `Ln` | 4452 | **Character rig container**: layer map, `headGroup`/`bodyGroup`/`rootGroup`, `walkX` (4511), jump state machine (`triggerJump` 4802, jump constants 4821–4827), walk (4848), angle-rig driven eye/mouth evaluation (4904–4908), pigtail deform (4972–4989), per-layer head-physics coupling (5743) |
| `Rn` | 5871 | **Tracking mapper**: `config` defaults (5880–5899), `calibrateCenter` (5913), `ingestRawBatch` (5934), `mapBrowsFromRaw`, `mapMouthFromRaw`, smoothing/update |
| `An` | 6294 | **Corrected (audit AUD-M1):** **street-backdrop / parallax scene manager** — loads the 5 `scenePlanes` textures (as sRGB, `Do`), `setBackdropMode`, `update(t, windStrength)` sway, `dispose`; instantiated at startup as `k = new An(3.68, -2, 4.78)` (7472) and updated in the frame loop (8997). The earlier note swapped `An`/`Yn` roles |
| `En` | 6426 | **Spout capture manager**: `captureAndSend(renderer, scene, camera, onCapture, onRestore)` at 6553; renders into **two internal targets** `rtPremul` / `rtStraight` with a straight-alpha blit pass (`includeScene` selects the premul target, character-only renders to the un-premultiplied one, 6563–6566); two readback paths — double-buffered PBO/WebGL2 (`this.pbos`) and direct `readRenderTargetPixels` (6575/6581); **drop-new-while-busy** IPC gate (`ipcInFlight && elapsed<250ms → skip`; stale bypass at ≥250 ms, 6557) with ack **also sent on main-process drops**, `sendSpoutFrame(width, height, true, pixelBuf)` (6578, 6581) — *backpressure wording corrected during reconciliation, audit AUD-H3/D-4; full protocol doc 09* |
| `Yn` | 6600 | **Corrected (audit AUD-M1):** **WebAudio engine** — AudioContext, one-shot SFX buffer cache (`clearCache()` 6688), looping SFX voices, `stopAll(fade)` (6786), master volume/mute; instantiated at startup as `L = new Yn` (7475). The earlier note swapped `An`/`Yn` roles |
| `In` | 6845 | **Webcam tracker**: MediaPipe `FaceLandmarker` loader with GPU→CPU delegate fallback (6905–6935), `getUserMedia` 640×480@30 ideal (6949–6966), rAF detect loop (6985+), blendshape→param mapping (6991–7086), head-pose extraction from `facialTransformationMatrixes` (7060–7078) |
| `zn` | 7176 | **Microphone lip-sync**: Web Audio `AnalyserNode` fftSize 2048, smoothing 0.52 (7233); `sample(dt)` computes RMS level, 5 formant-band energies, viseme classifier `Go` (7123) and temporal smoothing |
| `Ca`,`ds`,`Ra` | — | three.js Raycaster / Vector2 / Plane re-exports used for pointer→world picking |

Module-level constants (citations re-anchored during reconciliation, audit AUD-M8): default model `os = "queri_lilibit"` / `Ni = "Queri Lilibit"` (**7303**, not 7411); prototype-pollution-safe deep clone `Mi()` (**7322**, not 7427); import extension allowlist `Wn = {".json",".png",".jpg",".jpeg",".webp",".mp3",".wav",".ogg"}` (**7360**); hardcoded scene-plane fallback `Dn` (**7329**); camera preset table `ii` (**7361–7381**: `stage`/`vtuber`/`closeup`/`exploded` with pos/target/fov); ambient particle field factory `Un` (**7384+**, 36 points, radial-gradient sprite).

## 3. Frame loop and data flow (Verified, index.beauty.js:8960–9022)

`requestAnimationFrame(fo)` drives everything:

1. dt clamped to [0.001, 0.05] s (8971); if paused (`z`) the loop no-ops.
2. If not receiving live tracking, `Ha.computeIdleFallback(dt, pointerX, pointerY, cursorGaze, speechActive)` synthesizes idle gaze/head motion (8973; the 5th arg `speechActive` `H` drives the Demo-Speech pseudo-viseme cycle, 1356–1362 — see doc 12 #7).
3. Mic mode: `zn.sample(dt)` overrides mouth params (8976–8990).
4. `Rn.update(dt, fallback)` → smoothed tracking frame `W` (headYaw/Pitch/Roll, eyes, mouth, brows) (8985).
5. Keyboard walk input (`a/d/arrows` → `he`, `w/s` → `pe`, `q/e` → rotation `He`) (8987); camera look: when cursor-gaze toggle `G` is on and not in exploded view, yaw/pitch follow the pointer, otherwise slow Lissajous auto-sway (8992–8999).
6. `Ln.update(dt, W, walkVel, yaw, pitch, roll, headFromTracking, walkDepth)` → rig state `mt` (returns `windStrength` for the scene).
7. Scene update `An.update(t, mt.windStrength)` — instance `k`, the **street-backdrop** manager (8997); particle update.
8. Camera: exponential smoothing `1 - exp(-dt*7.5)` toward target `X`/`Z` (8998–8999); stage-mode parallax offset; FOV easing; `lookAt(Q)`.
9. Render `setClearColor(0,0,0,0)` + `renderer.render(scene, camera)` (9006).
10. If Spout active: copy camera pose into capture camera `B`, hide/show scene per `includeScene`, and `En.captureAndSend(...)` (9010–9014) — see doc 09.
11. Every ~95 ms, HUD readouts update (9016), including viseme label from `Cn(W)`.

## 4. Configuration and persistence

- **Renderer persistence** is `localStorage` only. Keys observed: `as_cutielab_active_model`, `as_cutielab_tracking_mode` (vbridger|vts_mobile|ifacial|webcam|mic; read 8209, written 8333), `as_cutielab_webcam_device`, `as_cutielab_mic_device`, `as_cutielab_mic_gain` (0.4–2.5; 8211–8212, 8406–8408), `as_cutielab_breathing` (7973), `as_cutielab_invert_gaze_x`, `as_cutielab_invert_pitch`, `as_cutielab_invert_roll` (7986), `as_cutielab_head_sens` (0.2–1.8), `as_cutielab_mouth_open_sens` (0–1.8), `as_cutielab_mouth_pos_sens` (0–1.8), `as_cutielab_frown_smile_bias` (−1..1), `as_cutielab_brow_furrow_sens` (0.2–2.5) (sensitivity block 8008–8022), `as_cutielab_blush_strength` (0–2), `as_cutielab_viseme_snap` (0–1), `as_cutielab_vts_mobile_ip/port`, `as_cutielab_ifacial_ip/port` (8213–8217), `as_cutielab_spout_compat`, plus master volume/mute `as_cutielab_master_volume`/`as_cutielab_master_muted` (constants `Xo`/`Hi`, 6588). **Corrected during reconciliation:** these are the actual anchor sites (earlier note cited 7880–7905/8163–8180, which predate the re-anchoring pass).
- **Main process persistence**: imported models live on disk at `userData/models/<id>` (main.cjs:982–986); no settings file was found for the main process (tracking/spout settings are per-session in-memory; spout compat is mirrored in renderer localStorage).
- **Bootstrapping via URL query**: `?model=`, `?cam=`, `?toggle=`, `?nosplash=1`, injected from env vars `ASCUTIELAB_MODEL`, `ASCUTIELAB_CAM`, `ASCUTIELAB_CUSTOM_TOGGLE`, `ASCUTIELAB_NOSPLASH` (main.cjs:957–962; consumed at index.beauty.js:7859). Splash hides after `max(250, 1650 - elapsedMs)` (7868–7876; progress steps via `a(percent,label)` at 7868 ff.).

## 5. QA/debug surface (Verified)

`window.__cutelabDebug` (aliased `window.asCutieLabRuntime`) is exported unconditionally in the production bundle (index.beauty.js:**8637–8944**, re-anchored during reconciliation): 41 QA hooks for deterministic stepping (`stepPhysics`, `setParams`, `setViseme`, `ingestRaw`, `setCustomToggle` with fixed-dt settle loops), state introspection (`getStats` 8921–8944, `getMemoryInfo`, `getMouthState`, `getToggleSchema`, `getRigTransforms`, `getCameraState`), and control (`switchModel`, `setCamera`, `setSpoutPreview`, `setPaused`, `loadCustomManifestForQa` 8787, `testMicClassifier`, `testWebcamLandmarker`). This indicates an automated QA harness was used against the shipped build; it is reachable from DevTools in production builds.

## 6. Failure and lifecycle handling

- `beforeunload` tears down webcam, mic, audio, Spout capture, scene, particles, and revokes all imported-model blob URLs (index.beauty.js:**8633–8634** teardown call `Ms.stop(), Gt.stop(), L.stopAll(0), L.clearCache(), g.dispose(y), k.dispose(), se(!1), p.dispose()`).
- Main process: `window-all-closed` → `app.quit()` (main.cjs:1554 area); Spout helper receives `quit` command, `kill()` after 400 ms grace (doc 09).
- Load race protection in model switching: monotonic token `Ai` (defined 7787, bumped at 7820) guards `Es()` (7788) so stale loads are discarded; manifest fetch failure surfaces via `Vt("Failed to load manifest for …", true)` (7817).