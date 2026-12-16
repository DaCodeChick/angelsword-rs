# 07 — Tracking & Input Processing

Five tracking sources, selected by a mode dropdown persisted as `as_cutielab_tracking_mode` ∈ {`vbridger`, `vts_mobile`, `ifacial`, `webcam`, `mic`} (index.beauty.js:7868–7871). Modes are mutually exclusive: switching stops webcam/mic and reconfigures main-process listeners via `window.cutelab` (`io()`, 8262–8296).

## 1. VBridger (WebSocket, main process)

Server: `resources/extracted/electron/vbridgerServer.cjs` — loopback-only WS server on `127.0.0.1:8001` speaking the VTube Studio plugin protocol. Limits/constants (Verified in source): `MAX_WS_CLIENTS 16`, `MAX_APPROVED_TOKENS 128`, `MAX_PENDING_TOKENS 64`, `MAX_PARAM_BATCH 128`, `DANGEROUS_KEYS` blocklist, float clamp `[−1000, 1000]`, `PARAM_EMIT_MIN_MS 8` (throttled `onVBridgerParameters` emission), auth required for `ParameterValueRequest`/`InputParameterListRequest`/`FaceFoundRequest`, optional auto-approve toggle (UI checkbox `Ut` → `setAutoApprove`). Renderer receives `{values, source, faceFound}` and calls `d.ingestRawBatch(...)` (8382–8386). Status line shows plugin name, packet rate, port (8344–8360).

## 2. VTube Studio Mobile (UDP polling, main process)

`setVtsMobileUdp(enabled, ip, port)` — default port 21412; main process polls the configured iPhone IP (UI fields persisted `as_cutielab_vts_mobile_ip/port`); status shows `packetsPerSec`, peer IP, face state (8320–8330). Same `ingestRawBatch` pipeline.

## 3. iFacialMocap (UDP listen, main process)

`setUdpFallback(enabled, port, allowedIp)` — listens on :49983; "private LAN IPs only" unless locked to an allowed IP (status text 8331–8341). Packet size cap `MAX_UDP_PACKET_BYTES 32 KiB` (vbridgerServer.cjs).

## 4. Webcam — offline MediaPipe FaceLandmarker (class `In`, 6845)

- Lazy `import("./mediapipe-lazy-DZH30SZJ.js")` → `FaceLandmarker.createFromOptions` with `face_landmarker.task`, WASM dir `assets/mediapipe/wasm`; **GPU delegate first, CPU fallback on failure** (6905–6935). Options: `runningMode: "VIDEO"`, `numFaces: 1`, `outputFaceBlendshapes: true`, `outputFacialTransformationMatrixes: true`, all three confidence thresholds 0.45 (6911–6920).
- Capture: `getUserMedia({video: {ideal 640×480@30, deviceId?}, audio: false})` (6949–6966); rAF loop, skips duplicate `video.currentTime` frames (6985–6990); FPS reported over an 800 ms window (7080–7083). Session-sequence token guards against stale streams (6946, 6970–6975).
- **Blendshape → virtual param mapping** (6991–7060, Verified exact formulas), notable transforms:
  - `EyeOpenLeft = clamp(1 − 1.18·eyeBlinkLeft + 0.22·eyeWideLeft, 0, 1.18)`;
  - `JawOpen = min(jawOpen·1.15, H·1.15)` where `H` is a dead-zoned, rescaled jaw-open (`G ≤ .045 → 0`, else `(G−.045)/.955`);
  - `MouthForm = clamp(smile·1.15 − frown·1.05, −1, 1)`; frown dead-zoned at .012 and boosted ×2.4;
  - brow channels synthesized from innerUp/outerUp/down + noseSneer terms (7040–7056);
  - gaze: `(eyeLookOutLeft − eyeLookInLeft)·1.35` etc., sign-flipped per eye for anatomical correctness (7035–7038).
- **Head pose from 4×4 matrix** (7060–7078): uses `facialTransformationMatrixes[0].data` column-major entries; `FaceAngleX = atan2(m[6], m[10])·180/π` (yaw), `FaceAngleY = −atan2(−m[2], hypot(m[0], m[1]))·180/π` (pitch), `FaceAngleZ = −atan2(m[1], m[0])·180/π` (roll) with fallback `atan2(−m[9], m[5])` when the first two columns degenerate; `FacePositionX = −m[12]·0.45`, `FacePositionY = m[13]·0.45`.
- Output feeds the same `ingestRawBatch` as network sources (`new In((n,x)=> _t==="webcam" && d.ingestRawBatch(n, "Webcam", x), statusCb)`, 7873–7876).

## 5. Microphone lip-sync (class `zn`, 7176)

- `getUserMedia({audio: {echoCancellation, noiseSuppression, autoGainControl all true}})`; `AudioContext` + `AnalyserNode` fftSize 2048, `smoothingTimeConstant 0.52` (7223–7236).
- `sample(dt)` (7252–7330): RMS from time-domain bytes; level `o = min(1, ((rms − noiseFloor 0.025)/max(.08, .24/max(.4, gain)))^0.78)` with user gain 0.4–2.5 (persisted). Five band energies a(200–500), a(500–1050), a(1050–1950), a(1950–3600), a(3600–7200) Hz.
- **Viseme classifier `Go(bands…, level)`** (7123–7175, Verified): computes normalized band ratios; vowel scores are non-negative linear combinations with level-dependent coefficients (e.g. A-score `max(0, m·1.48 − r·0.72 − w·1.05 − c·0.18)·(1.15 − 0.35·level)`); each score raised to power `k=2.35` for sharpening; weights normalized to sum 1 and scaled by `clamp(level^0.72·1.05, 0, 1)`; dominant = argmax. Below level 0.05 → all zeros/"closed".
- Temporal smoothing: asymmetric attack/release (`30` vs `18` rate for open; `22/18` for visemes; `16` for form/funnel/pucker); synthesized `mouthFunnel = clamp(O·0.85 + U·0.35, 0, 0.92)`, `mouthPucker = clamp(U·0.9 + O·0.25, …)`, `mouthForm` heuristic from I/E/A vs O/U; speech-simulated head nod `sin(t·5.2)·0.11·level` above level 0.14; brow lift `smoothOpen·0.24` (7300–7330).
- In the frame loop, mic output overrides mouth fields of the idle-fallback frame and adds brow/headPitch deltas (8973–8990); pairing note in UI: "Local Web Audio FFT active (paired with cursor gaze & auto-blink)" (8210–8216).

## 6. Unified parameter mapping (class `Rn`, 5871–6293)

`ingestRawBatch(values, source, faceFound)` (5934) — prototype-key filtering, ≤256 tracked channels, per-channel activity max tracking. Alias resolution: first-present key wins across VBridger (`VBridger*`), VTube (`Param*`), iFacial (`Face*`), and raw ARKit names (`eyeBlinkLeft` etc.).

- **Sign conventions** (5958–5965): mirror (default on) negates gaze X and swaps L/R; `invertEyeGazeX`, `invertHeadPitch`, `invertHeadRoll` user flags; head roll sign flips with mirror.
- **Eye open response curve** (5975–5982, Verified): `x ≤ .14 → 0`; `.14 < x ≤ .64 → smoothstep((x−.14)/.5)`; `x > .64 → clamp(1 + (x−.64)·0.34, 1, 1.14)` — i.e. linear over-open beyond 64%, capped at 1.14.
- **Gaze**: `linkEyes` (default on) averages left/right channels weighted by activity > 0.015 (5993–6010); deadzone 0.022 with rescale; `gazeSensitivity 0.95`.
- **Head angles**: FB-style keys (`FaceAngle*`/`ParamAngle*`) are divided by 22 (yaw), 16 (pitch), 30 (roll) to normalize degrees→radians-ish range (6015–6040, Verified); then per-axis shaping `H(z): |z|<deadzone→0 else sign·(0.84·Z + 0.16·Z²)` with `Z = (|z|−dz)/(1−dz)`, scaled by `headSensitivity 0.85` (persisted, 0.2–1.8) and clamped ±1.
- **Body shift**: `FacePositionX/Y` → `bodyShiftX = clamp((x−zero)/28·mirror·0.55·sens, ±1)`, `bodyShiftY = …0.45…` (6041–6048).
- **Calibration**: `calibrateCenter()` records current raw angles/positions as zero offsets (5913–5928); `resetCalibration()` clears. UI buttons `Lt`/`Ct` (8150–8154).
- **Brows** (`mapBrowsFromRaw`, 6060–6105): composes ARKit-style browDown/innerUp/outerUp into Y and form channels with a −0.04 deadzone and weights (innerUp·0.65 + outerUp·0.7 − down·1.55); `browFurrowSensitivity` (0.2–2.5) scales only *negative* (furrow) values; final `browFurrow = max(furrowChannel, avg(form-based furrow))`.
- **Mouth** (`mapMouthFromRaw`, 6107+): priority alias chains for JawOpen/MouthOpen/MouthClose/MouthPress/Roll/etc., `mouthOpenSensitivity` and `mouthPosTiltSensitivity` (both 0–2 internally, 0–1.8 in UI), `frownSmileBias` (−1..1), `visemeSnap` 0..1 (default 0.75) controlling viseme hard-cut vs blend.
- **Smoothing/hold**: config `gazeSmoothing 16`, `headSmoothing 11` (5880–5882); `isReceivingLive` = last packet < 1500 ms ago AND faceFound (5911).
- **Manual override**: `setManualParam(key, value)` (used by 16 sliders + viseme buttons + demo speech, 8230–8330); any slider touch auto-enables `manualOverride` (`Pt()` helper, 8232–8244); "Clear manual" resets to defaults incl. `mouthForm = 0.3` (8322–8340).
- `enableHeadFromTracking`/`enableBrowsFromTracking` master checkboxes (8145–8149); when live+enabled, head pose bypasses pointer-look (`Qt` flag, 9004).

## 7. Hotkeys (Verified, 8470–8530)

Space = jump; digits 1–0 map to toggles `{1:mad, 2:starEyes, 3:heartEyes, 4:sweatdrop, 5:blush, 6:tears, 7:smug, 8:dizzy, 9:glasses, 0:magicAura}` (`mo`); Shift+digit via `bi` map; `R` = reset FX; manifest custom-toggle hotkeys (case-insensitive, SHIFT+ prefix supported, `trigger` toggles re-fire on repeat); A/D/W/S/arrows = walk; Q/E = rotate; held keys tracked in `Ce` set. All ignored while focus is in INPUT/TEXTAREA/SELECT.