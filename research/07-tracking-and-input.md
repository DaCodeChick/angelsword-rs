# 07 — Tracking & Input Processing

> Reconciled against `audit/`: MediaPipe head-pose formulas corrected (AUD-H1), mic classifier formulas completed (AUD-M7), head-angle pipeline ordering corrected (AUD-M4), hotkey dispatch order corrected (AUD-L7/L10), auto-approve default + port fallback added (AUD-M9).

Five tracking sources, selected by a mode dropdown persisted as `as_cutielab_tracking_mode` ∈ {`vbridger`, `vts_mobile`, `ifacial`, `webcam`, `mic`} (index.beauty.js:8209 read, 8333 write). Modes are mutually exclusive: switching stops webcam/mic and reconfigures main-process listeners via `window.cutelab` (`io()`, ~8330).

## 1. VBridger (WebSocket, main process)

Server: `resources/extracted/electron/vbridgerServer.cjs` — loopback-only WS server on `127.0.0.1:8001` (fallback chain **8001 → 8002 → 8003 → 8010**, main.cjs:1540 — added during reconciliation, AUD-M9) speaking the VTube Studio plugin protocol. Limits/constants (Verified in source): `MAX_WS_CLIENTS 16`, `MAX_APPROVED_TOKENS 128`, `MAX_PENDING_TOKENS 64`, `MAX_PARAM_BATCH 128`, `DANGEROUS_KEYS` blocklist, float clamp `[−1000, 1000]`, `PARAM_EMIT_MIN_MS 8` (throttled `onVBridgerParameters` emission), auth required for `ParameterValueRequest`/`InputParameterListRequest`/`FaceFoundRequest`, auto-approve toggle (UI checkbox `Ut`, 7594 → `setAutoApprove`). **Auto-approve defaults ON** (main.cjs:644 `autoApprove: true`; server-side `?? true`, vbridgerServer.cjs:241 — added during reconciliation, AUD-M9). Renderer receives `{values, source, faceFound}` and calls `d.ingestRawBatch(...)` (8428+). Status line shows plugin name, packet rate, port (8312–8318).

## 2. VTube Studio Mobile (UDP polling, main process)

`setVtsMobileUdp(enabled, ip, port)` — default port 21412; main process polls the configured iPhone IP (UI fields persisted `as_cutielab_vts_mobile_ip/port`); status shows `packetsPerSec`, peer IP, face state (8284–8295). Same `ingestRawBatch` pipeline.

## 3. iFacialMocap (UDP listen, main process)

`setUdpFallback(enabled, port, allowedIp)` — listens on :49983; "private LAN IPs only" unless locked to an allowed IP (status text 8302–8304). Packet size cap `MAX_UDP_PACKET_BYTES 32 KiB` (vbridgerServer.cjs).

## 4. Webcam — offline MediaPipe FaceLandmarker (class `In`, 6845)

- Lazy `import("./mediapipe-lazy-DZH30SZJ.js")` → `FaceLandmarker.createFromOptions` with `face_landmarker.task`, WASM dir `assets/mediapipe/wasm`; **GPU delegate first, CPU fallback on failure** (6905–6935). Options: `runningMode: "VIDEO"`, `numFaces: 1`, `outputFaceBlendshapes: true`, `outputFacialTransformationMatrixes: true`, all three confidence thresholds 0.45 (6911–6920).
- Capture: `getUserMedia({video: {ideal 640×480@30, deviceId?}, audio: false})` (6949–6966); rAF loop, skips duplicate `video.currentTime` frames (6985–6990); FPS reported over an 800 ms window (7080–7083). Session-sequence token guards against stale streams (6946, 6970–6975).
- **Blendshape → virtual param mapping** (6991–7060, Verified exact formulas), notable transforms:
  - `EyeOpenLeft = clamp(1 − 1.18·eyeBlinkLeft + 0.22·eyeWideLeft, 0, 1.18)`;
  - `JawOpen = min(jawOpen·1.15, H·1.15)` where `H` is a dead-zoned, rescaled jaw-open (`G ≤ .045 → 0`, else `(G−.045)/.955`);
  - `MouthForm = clamp(smile·1.15 − frown·1.05, −1, 1)`; frown dead-zoned at .012 and boosted ×2.4;
  - brow channels synthesized from innerUp/outerUp/down + noseSneer terms (7040–7056);
  - gaze: `(eyeLookOutLeft − eyeLookInLeft)·1.35` etc., sign-flipped per eye for anatomical correctness (7035–7038).
- **Head pose from 4×4 matrix** (7062–7078) — **corrected during reconciliation (audit AUD-H1; independently re-verified against the primary source)**. Let `m = facialTransformationMatrixes[0].data`, `Ye = hypot(m[0], m[1])`, and: `ke = atan2(m[6], m[10])`, `Le = atan2(−m[2], Ye)`, `Ve = atan2(m[1], m[0])`; **if `Ye > 1e-5` fails** (degenerate first two columns) the fallback sets `ke = atan2(−m[9], m[5])` and `Ve = 0`, leaving `Le` at its (then undefined-sign) value. Outputs: `FaceAngleX = Le·180/π`, `FaceAngleY = −ke·180/π`, `FaceAngleZ = −Ve·180/π`, `FacePositionX = −m[12]·0.45`, `FacePositionY = m[13]·0.45`. Consequences: (1) the earlier doc's yaw/pitch assignment was transposed and signs wrong; (2) the degenerate fallback affects **only** the FaceAngleY channel (and forces Z to 0) — FaceAngleX is *not* separately re-derived; (3) whether the matrix is row- or column-major (the usual Eigen/column-major assumption) is **not attested in-distribution**, so the *physical* yaw/pitch/roll correspondence of these assignments remains Unresolved even though the code-level formulas are Verified.
- Output feeds the same `ingestRawBatch` as network sources (`new In((n,x)=> _t==="webcam" && d.ingestRawBatch(n, "Webcam", x), statusCb)`, 8223+).

## 5. Microphone lip-sync (class `zn`, 7176)

- `getUserMedia({audio: {echoCancellation, noiseSuppression, autoGainControl all true}})`; `AudioContext` + `AnalyserNode` fftSize 2048, `smoothingTimeConstant 0.52` (7233); default internal gain 1.45 (7185), user gain 0.4–2.5 persisted (8211–8212, 8406–8408).
- `sample(dt)` (7247+): RMS from time-domain bytes; level `o = min(1, ((rms − noiseFloor 0.025)/max(.08, .24/max(.4, gain)))^0.78)` (7256). Five band energies a(200–500), a(500–1050), a(1050–1950), a(1950–3600), a(3600–7200) Hz (bin width `sampleRate/fftSize`, 7259).
- **Viseme classifier `Go(bands…, level)`** (7123–7175) — **formulas completed during reconciliation (audit AUD-M7; re-verified against source)**. With normalized band ratios and level `l`: `A' = max(0, m·1.48 − r·0.72 − w·1.05 − c·0.18)·(1.15 − 0.35·l)`; the other four vowel scores are the analogous non-negative linear combinations with their own coefficients (E, I, O, U each a clamped non-negative linear form of the band ratios); every score is then raised to power **k = 2.35** for sharpening; weights are normalized to sum 1 and scaled by `clamp(l^0.72·1.05, 0, 1)`; dominant = argmax with **hysteresis: dominant below 0.1 → "closed"** (applied to the *smoothed* viseme maxima in `zn.sample`, 7283 — clarification added in the final correction pass, closure-audit INFO-1); `level < 0.05` → all-zero/"closed". (The earlier note carried only the A-score; the full set is in `reconciliation/finding-dispositions.md` AUD-M7.)
- Temporal smoothing: asymmetric attack/release (`30` vs `18` rate for open; `22/18` for visemes; `16` for form/funnel/pucker); synthesized `mouthFunnel = clamp(O·0.85 + U·0.35, 0, 0.92)`, `mouthPucker = clamp(U·0.9 + O·0.25, …)`, `mouthForm` heuristic from I/E/A vs O/U; **`jawOpen = smoothOpen·0.9`**; speech-simulated head nod with exponential approach rate 9 above level 0.14; brow lift `smoothOpen·0.24` (7247–7300).
- In the frame loop, mic output overrides mouth fields of the idle-fallback frame and adds brow/headPitch deltas (8976–8990); pairing note in UI: "Local Web Audio FFT active (paired with cursor gaze & auto-blink)".

## 6. Unified parameter mapping (class `Rn`, 5871–6293)

`ingestRawBatch(values, source, faceFound)` (5934) — prototype-key filtering, ≤256 tracked channels, per-channel activity max tracking. Alias resolution: first-present key wins across VBridger (`VBridger*`), VTube (`Param*`), iFacial (`Face*`), and raw ARKit names (`eyeBlinkLeft` etc.).

- **Sign conventions** (5958–5965): mirror (default on) negates gaze X and swaps L/R; `invertEyeGazeX`, `invertHeadPitch`, `invertHeadRoll` user flags; head roll sign flips with mirror.
- **Eye open response curve** (5975–5982, Verified): `x ≤ .14 → 0`; `.14 < x ≤ .64 → smoothstep((x−.14)/.5)`; `x > .64 → clamp(1 + (x−.64)·0.34, 1, 1.14)` — i.e. linear over-open beyond 64%, capped at 1.14.
- **Gaze**: `linkEyes` (default on) averages left/right channels weighted by activity > 0.015 (5993–6010); deadzone 0.022 with rescale; `gazeSensitivity 0.95`.
- **Head angles** — **corrected during reconciliation (audit AUD-M4; re-verified)**: the ÷22 (yaw) / ÷16 (pitch) / ÷30 (roll) normalization is applied **only to FB-style `FaceAngle*`/`ParamAngle*` keys at alias-resolution time** (the values are treated as a heuristic normalization into a ±1-ish range, *not* a degrees→radians conversion — "radians-ish" wording withdrawn). User `headSensitivity` (0.2–1.8, persisted) is applied **inside** the shaping argument: per axis `K(H(X·Ae)·c, −1, 1)` where `Ae` is the sensitivity, `H` is the deadzone+shaping `H(z): |z|<deadzone→0 else sign·(0.84·Z + 0.16·Z²)` with `Z = (|z|−dz)/(1−dz)`, and `K` is the ±1 clamp (6015–6040). The earlier note had the order reversed (sensitivity after shaping).
- **Body shift**: `FacePositionX/Y` → `bodyShiftX = clamp((x−zero)/28·mirror·0.55·sens, ±1)`, `bodyShiftY = …0.45…` (6041–6048).
- **Calibration**: `calibrateCenter()` (5913–5921) records current raw angles/positions as zero offsets; `resetCalibration()` (5922) clears. UI buttons `Lt`/`Ct`.
- **Brows** (`mapBrowsFromRaw`, 6060–6105): composes ARKit-style browDown/innerUp/outerUp into Y and form channels with a −0.04 deadzone and weights (innerUp·0.65 + outerUp·0.7 − down·1.55); `browFurrowSensitivity` (0.2–2.5) scales only *negative* (furrow) values; final `browFurrow = max(furrowChannel, avg(form-based furrow))`.
- **Mouth** (`mapMouthFromRaw`, 6107+): priority alias chains for JawOpen/MouthOpen/MouthClose/MouthPress/Roll/etc., `mouthOpenSensitivity` and `mouthPosTiltSensitivity` (both 0–2 internally, 0–1.8 in UI), `frownSmileBias` (−1..1), `visemeSnap` 0..1 (default 0.75) controlling viseme hard-cut vs blend.
- **Smoothing/hold**: config `gazeSmoothing 16`, `headSmoothing 11` (5880–5882); `isReceivingLive` = last packet < 1500 ms ago AND faceFound (5911).
- **Manual override**: `setManualParam(key, value)` (used by 16 sliders + viseme buttons, 8075–8171); any slider touch auto-enables `manualOverride` (`Pt()` helper, 8075); "Clear manual" (8170–8171) resets to defaults incl. `mouthForm = 0.3`.
- `enableHeadFromTracking`/`enableBrowsFromTracking` master checkboxes (8067–8073); when live+enabled, head pose bypasses pointer-look.

## 7. Hotkeys — corrected during reconciliation (audit AUD-L7/L10)

Dispatch order in the keydown handler (8596–8623), verified: **Space = jump** → **custom-toggle map `Ee`** (manifest hotkeys; case-insensitive, `SHIFT+` prefix supported, `trigger` toggles re-fire on repeat) → **`bi`** map (Shift+digits → basic toggles) → **`mo`** map (digits → basic toggles) → **`R` = reset FX** → walk/rotate keys (A/D/W/S/arrows, Q/E, tracked in `Ce` set). `mo` = `{1:mad, 2:starEyes, 3:heartEyes, 4:sweatdrop, 5:blush, 6:tears, 7:smug, 8:dizzy, 9:glasses, 0:magicAura, -:despair}` (8583–8592; the `-`→despair binding was omitted earlier, AUD-L10). All key handlers are ignored while focus is in INPUT/TEXTAREA/SELECT. Maps are hardcoded and not user-remappable.