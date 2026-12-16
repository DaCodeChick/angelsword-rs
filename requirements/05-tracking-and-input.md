# 05 — Tracking and Input

Requirement families **REQ-TRACK** (tracking sources, mapping, audio analysis) and **REQ-INPUT**
(user input: manual override, hotkeys, calibration controls).

External tracking interoperability is settled by DEC-04: local webcam and microphone retained;
**all three** external integrations supported (VBridger/VTS-plugin, VTube Studio Mobile,
iFacialMocap); network accessibility configurable and restricted by default; explicit connection
approval by default where supported (intentional divergence from the reference). Protocol-specific
authorization and source-validation behavior is defined during architecture planning.

All requirements: **approval status per `17-requirement-dispositions.md`**.

## Tracking sources

### REQ-TRACK-001 — Five mutually exclusive tracking sources
- **Statement**: The application MUST support five tracking sources selected by a persisted mode:
  VBridger (WebSocket), VTube Studio Mobile (UDP polling), iFacialMocap (UDP listen), Webcam
  (local inference), Microphone (lip-sync). Switching modes MUST stop the previously active source.
- **Classification**: Reference-derived; **resolved (DEC-04)**: all five sources required, with
  the DEC-04 network policy (REQ-TRACK-018) and explicit-approval defaults applied.
- **Evidence**: research/07 opening (mode persistence `as_cutielab_tracking_mode`; `io()` ~8330).
- **Dependencies**: REQ-UI-008.
- **Acceptance**: Mode switch tears down the old source's devices/servers and binds the new one;
  persisted mode restores on restart.
- **Verification**: STATE; WF.

### REQ-TRACK-002 — VBridger/VTS-protocol WebSocket server
- **Statement**: The application MUST run a loopback-bound WebSocket server speaking the VTube
  Studio plugin protocol with the reference's bounds: port fallback chain [8001, 8002, 8003,
  8010]; max 16 WS clients; 128 approved / 64 pending tokens; parameter batches ≤128;
  dangerous-key blocklist; float clamp ±1000; parameter emission throttle ≥8 ms; auth required
  for `ParameterValueRequest` / `InputParameterListRequest` / `FaceFoundRequest`. **Amended
  (DEC-04)**: connection approval is **explicit by default** (reference default ON is an
  intentional divergence, DEF-14 corrected); network bind scope is configurable per
  REQ-TRACK-018 (restricted by default). Protocol-specific authorization and source-validation
  behavior is defined during architecture planning.
- **Classification**: Reference-derived with approved DEC-04 amendments.
- **Evidence**: research/07 §1 (limits Verified in `vbridgerServer.cjs`); research/03 §1;
  research/11 §1 (auto-approve `main.cjs:644`, `?? true` 241; port chain 1540).
- **Dependencies**: REQ-TRACK-018.
- **Acceptance**: Protocol conformance tests against the reference parameter set; bounds enforced
  under adversarial input tests; new connections require explicit approval by default.
- **Verification**: PROTO (impl-test phase).

### REQ-TRACK-003 — VTube Studio Mobile UDP polling
- **Statement**: The application MUST poll a user-configured iPhone IP on UDP (default port 21412)
  and report packets-per-second, peer IP, and face state (required — DEC-04).
- **Classification**: Reference-derived; required per DEC-04; network policy per REQ-TRACK-018.
- **Evidence**: research/07 §2; persistence keys research/03 §4.
- **Dependencies**: REQ-TRACK-018.
- **Acceptance**: Conformance against recorded VTS-Mobile packet format (fixture acquisition is a
  deferred evidence task; format not further documented in the corpus).
- **Verification**: PROTO (impl-test phase; fixture-limited).

### REQ-TRACK-004 — iFacialMocap UDP listener
- **Statement**: The application MUST listen on UDP :49983, cap packets at 32 KiB, and restrict
  peers to private LAN IPs unless locked to an allowed IP (status-visible) — required per DEC-04;
  the restriction posture aligns with the DEC-04 restricted-by-default policy (DEF-13).
- **Classification**: Reference-derived; required per DEC-04. LAN-only enforcement was
  source-derived in the reference, never runtime-tested (research/12 #13); angelsword-rs's own
  enforcement is verified by implementation tests rather than inherited uncertainty.
- **Evidence**: research/07 §3; research/12 #13.
- **Dependencies**: REQ-TRACK-018.
- **Acceptance**: Packet cap enforced; allowlist behavior testable with synthetic packets.
- **Verification**: PROTO (impl-test phase).

### REQ-TRACK-005 — Webcam face tracking (MediaPipe class, technology-neutral)
- **Statement**: The application MUST provide local webcam face tracking producing, per frame: 52
  ARKit-style blendshape weights, a 4×4 facial transformation matrix (or equivalent), face-presence
  and confidence. Verified reference configuration: single face, VIDEO running mode, blendshapes
  and transformation matrices enabled, all three confidence thresholds 0.45, capture
  640×480@30 ideal, duplicate-frame skip by timestamp, GPU-first inference with automatic CPU
  fallback, FPS reported over an 800 ms window, session-token guards against stale streams.
- **Classification**: Reference-derived (behavior); inference engine choice is an architecture
  decision outside this phase. Landmarker model provenance is Unresolved (UL-04).
- **Evidence**: research/07 §4 (`In` 6845; options 6911–6920; delegate fallback 6905–6935; capture
  6949–6966; frame skip 6985–6990; FPS 7080–7083).
- **Dependencies**: REQ-TRACK-007 (mapping).
- **Acceptance**: Output parameter contract matches; CPU fallback engages on simulated GPU failure;
  stop/start cycles release devices fully.
- **Verification**: STATE; WF (future runtime).

### REQ-TRACK-006 — Head-pose extraction formulas (verified arithmetic)
- **Statement**: Head angles extracted from the 4×4 matrix data `m` MUST follow the verified
  arithmetic: `Ye = hypot(m[0], m[1])`; if `Ye > 1e-5`: `ke = atan2(m[6], m[10])`,
  `Le = atan2(−m[2], Ye)`, `Ve = atan2(m[1], m[0])`; else `ke = atan2(−m[9], m[5])`, `Ve = 0`
  (`Le` unchanged). Then `FaceAngleX = Le·180/π`, `FaceAngleY = −ke·180/π`, `FaceAngleZ = −Ve·180/π`,
  `FacePositionX = −m[12]·0.45`, `FacePositionY = m[13]·0.45`.
- **Classification**: **Evidence limited** — the index arithmetic is Verified, but the physical
  yaw/pitch/roll correspondence depends on the matrix row/column-major layout, which is not attested
  in-distribution (research/13 #9; UL-05). The reference's own physical axis labeling cannot be
  claimed correct or incorrect from static evidence.
- **Evidence**: research/07 §4 (7062–7078; corrected AUD-H1); reconciliation finding-dispositions
  AUD-H1.
- **Dependencies**: REQ-TRACK-005.
- **Acceptance**: Arithmetic reproduced for synthetic matrices; physical-axis assignment deferred
  until UL-05 resolves (upstream documentation or authorized controlled measurement); axis
  semantics must not be fabricated.
- **Verification**: MAT (arithmetic only); axis semantics blocked (UL-05).

### REQ-TRACK-007 — Blendshape → virtual-parameter mapping (verified formulas)
- **Statement**: Blendshape-to-parameter mapping MUST reproduce the verified transforms, including:
  `EyeOpenLeft = clamp(1 − 1.18·eyeBlinkLeft + 0.22·eyeWideLeft, 0, 1.18)`; **the 1.18 cap is an
  intentionally retained reference value in its verified context (Q-02; DEF-12 retained — not
  harmonized with the mapper cap)**;
  `JawOpen = min(jawOpen·1.15, H·1.15)` with dead-zoned rescaled jaw `H` (`G ≤ .045 → 0`, else
  `(G−.045)/.955`); `MouthForm = clamp(smile·1.15 − frown·1.05, −1, 1)` with frown deadzone .012
  and ×2.4 boost; synthesized brow channels from innerUp/outerUp/down + noseSneer terms; gaze
  `(eyeLookOut − eyeLookIn)·1.35` with per-eye sign flip.
- **Classification**: Reference-derived; 1.18 cap retained per Q-02.
- **Evidence**: research/07 §4 (6991–7060, "Verified exact formulas").
- **Dependencies**: REQ-TRACK-005.
- **Acceptance**: Deterministic blendshape vectors produce identical parameter vectors.
- **Verification**: MAT.

### REQ-TRACK-008 — Microphone viseme classification (verified formulas)
- **Statement**: Lip-sync MUST derive visemes from FFT analysis with the verified structure:
  AnalyserNode-class analysis, fftSize 2048, smoothing 0.52; RMS-based level
  `o = min(1, ((rms − 0.025)/max(.08, .24/max(.4, gain)))^0.78)`; five band energies at
  200–500, 500–1050, 1050–1950, 1950–3600, 3600–7200 Hz (bin width `sampleRate/fftSize`); vowel
  scores as clamped non-negative linear forms of normalized band ratios (A-score:
  `max(0, m·1.48 − r·0.72 − w·1.05 − c·0.18)·(1.15 − 0.35·l)`; E/I/O/U analogous), each raised to
  power 2.35, normalized to sum 1, scaled by `clamp(l^0.72·1.05, 0, 1)`; dominant = argmax with
  hysteresis (smoothed dominant < 0.1 → "closed"); `level < 0.05` → all-zero. Default internal
  gain 1.45; user gain 0.4–2.5 persisted.
- **Classification**: Reference-derived (this is a hand-tuned heuristic, not learned ML —
  research/08 §3).
- **Evidence**: research/07 §5 (`zn` 7176; `Go` 7123–7175 completed during reconciliation AUD-M7;
  hysteresis placement clarified INFO-1).
- **Dependencies**: —
- **Acceptance**: Deterministic band-energy inputs reproduce scores, dominant label, and hysteresis
  behavior.
- **Verification**: MAT.

### REQ-TRACK-009 — Lip-sync parameter synthesis and smoothing
- **Statement**: From viseme weights and level, the application MUST synthesize
  `mouthFunnel = clamp(O·0.85 + U·0.35, 0, 0.92)`, `mouthPucker = clamp(U·0.9 + O·0.25, …)`, a
  `mouthForm` heuristic from I/E/A vs O/U, `jawOpen = smoothOpen·0.9`, with asymmetric
  attack/release smoothing (30/18 open, 22/18 visemes, 16 form/funnel/pucker).
- **Classification**: Reference-derived.
- **Evidence**: research/07 §5 (7247–7300).
- **Dependencies**: REQ-TRACK-008.
- **Acceptance**: Smoothing curves and synthesis formulas match on step tests.
- **Verification**: MAT.

### REQ-TRACK-010 — Live-tracking determination and idle timeout
- **Statement**: "Receiving live" MUST be true only when the last packet arrived < 1500 ms ago AND
  faceFound is true; otherwise idle fallback (REQ-ANIM-011) engages.
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (`isReceivingLive` 5911); research/06 §9.
- **Dependencies**: —
- **Acceptance**: Timeout transition observable; faceFound=false forces non-live even with packets.
- **Verification**: STATE.

## Unified parameter mapping

### REQ-TRACK-011 — Alias resolution across protocols
- **Statement**: A unified mapper MUST accept first-present alias keys across VBridger (`VBridger*`),
  VTube (`Param*`), iFacial (`Face*`), and raw ARKit names, filter prototype-pollution keys, track
  ≤256 channels, and track per-channel activity maxima.
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (`ingestRawBatch` 5934; key filtering 5944).
- **Dependencies**: REQ-NFR-008 (input sanitization).
- **Acceptance**: Alias precedence testable; malicious keys rejected; channel cap enforced.
- **Verification**: I/O; STATE.

### REQ-TRACK-012 — Sign conventions, mirror, invert
- **Statement**: The mapper MUST implement: mirror (default on — negates gaze X and swaps L/R; head
  roll sign flips with mirror); user invert flags for gaze X, head pitch, head roll (persisted).
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (5958–5965); persistence research/03 §4.
- **Dependencies**: REQ-UI-009.
- **Acceptance**: Sign matrix testable across mirror × invert combinations.
- **Verification**: MAT.

### REQ-TRACK-013 — Eye-open response curve
- **Statement**: Eye-open parameter shaping MUST follow: `x ≤ .14 → 0`; `.14 < x ≤ .64 →
  smoothstep((x−.14)/.5)`; `x > .64 → clamp(1 + (x−.64)·0.34, 1, 1.14)` — the over-open cap
  1.14 is an **intentionally retained reference value** (Q-02; the asymmetry vs the webcam
  mapping's 1.18 — defect record 12 #12, DEF-12 retained — is deliberate numerical behavior,
  not an error to correct).
- **Classification**: Reference-derived; 1.14 cap retained per Q-02.
- **Evidence**: research/07 §6 (5975–5982); research/12 #12.
- **Dependencies**: REQ-TRACK-011.
- **Acceptance**: Curve breakpoints and cap reproducible via test vectors.
- **Verification**: MAT.

### REQ-TRACK-014 — Head-angle normalization, sensitivity ordering, shaping
- **Statement**: The pipeline MUST apply, in this order: (1) ÷22 (yaw) / ÷16 (pitch) / ÷30 (roll)
  heuristic normalization for FB-style `FaceAngle*`/`ParamAngle*` keys at alias resolution only;
  (2) user sensitivity `Ae ∈ [0.2, 1.8]` applied **inside** the shaping argument; (3) deadzone +
  shaping `H(z): |z|<dz → 0 else sign·(0.84·Z + 0.16·Z²)`, `Z = (|z|−dz)/(1−dz)`; (4) ±1 clamp.
  Ordering is behaviorally significant (audit AUD-M4).
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (6015–6040; corrected AUD-M4).
- **Dependencies**: REQ-TRACK-011.
- **Acceptance**: Composite function reproducible by test vectors including order-sensitivity cases.
- **Verification**: MAT.

### REQ-TRACK-015 — Body shift, brows, mouth mapping
- **Statement**: The mapper MUST implement: body shift
  `bodyShiftX = clamp((x−zero)/28·mirror·0.55·sens, ±1)` (Y analog 0.45); brow composition from
  browDown/innerUp/outerUp (innerUp·0.65 + outerUp·0.7 − down·1.55, deadzone −0.04;
  `browFurrowSensitivity` scales only negative furrow; final furrow = max of channel and form-based
  average); mouth priority alias chains for JawOpen/MouthOpen/MouthClose/MouthPress/Roll with
  `mouthOpenSensitivity`, position/tilt sensitivity, `frownSmileBias` (−1..1) and `visemeSnap`
  (0..1, default 0.75) controlling viseme hard-cut vs blend.
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (6041–6048, 6060–6105, 6107+).
- **Dependencies**: REQ-TRACK-011.
- **Acceptance**: Formula test vectors per channel.
- **Verification**: MAT.

### REQ-TRACK-016 — Calibration
- **Statement**: The application MUST provide center calibration (record current raw angles/positions
  as zero offsets) and calibration reset.
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (`calibrateCenter` 5913–5921, `resetCalibration` 5922; UI buttons).
- **Dependencies**: REQ-UI-009.
- **Acceptance**: Post-calibration output at the recorded pose is zero-offset.
- **Verification**: STATE.

### REQ-TRACK-017 — Smoothing defaults
- **Statement**: Gaze smoothing default 16 and head smoothing default 11 (per-second style rates as
  shipped) SHOULD be preserved as defaults; values are tunable under DEC-07 if visual feel diverges.
- **Classification**: Reference-derived (defaults, SHOULD level).
- **Evidence**: research/07 §6 (config 5880–5882).
- **Dependencies**: —
- **Acceptance**: Defaults match; smoothing behavior monotonic.
- **Verification**: MAT.

### REQ-TRACK-018 — Network exposure policy (new — DEC-04)
- **Statement**: All externally reachable tracking interfaces MUST be configurable and
  **restricted by default** (loopback/private-scope default). Where the applicable protocol
  supports connection approval, approval MUST be **explicit by default** — automatic approval by
  default is prohibited (intentional divergence from the reference, DEF-14 corrected).
  Connectionless protocols (UDP sources) are not assumed to possess connection-approval semantics
  identical to connection-oriented protocols; per-protocol authorization and source-validation
  behavior is defined during architecture planning within this policy.
- **Classification**: Owner-decision derived (DEC-04); the restriction/approval defaults are not
  reference-derived.
- **Evidence**: `16-owner-approval-record.md` DEC-04; reference contrast: research/11 §1
  (auto-approve default ON, main.cjs:644).
- **Dependencies**: REQ-TRACK-002/003/004, REQ-RUNTIME-006, REQ-NFR-009.
- **Acceptance**: Default configuration exposes no externally reachable listener beyond the
  approved scope; a fresh WS client is not approved without explicit user action; user
  reconfiguration is possible and persisted.
- **Verification**: PROTO/STATE (impl-test phase).

## User input

### REQ-INPUT-001 — Manual override sliders
- **Statement**: The application MUST provide manual parameter override via 16 sliders (head
  yaw/pitch/roll, eye L/R open, eye smile, gaze X/Y, mouth open, mouth form, brow Y, brow furrow,
  funnel, shrug, mouth X, tongue); touching any slider MUST auto-enable manual override; "Clear
  manual" resets all sliders to defaults (including `mouthForm = 0.3`).
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (`setManualParam`, 8075–8171); research/10 §2.
- **Dependencies**: REQ-TRACK-011.
- **Acceptance**: Override engages on touch; clear restores documented defaults.
- **Verification**: WF; STATE.

### REQ-INPUT-002 — Viseme buttons with toggle semantics
- **Statement**: Viseme buttons A/E/I/O/U MUST set one-hot viseme weights with derived
  `mouthOpen = T[v]·F`, `T = {closed:0, A:.85, E:.58, I:.34, O:.68, U:.32}`, `jawOpen =
  0.94·mouthOpen`, `mouthFunnel = W[v]·F`, `W = {O:.82, U:.25}`, `mouthPucker = {O:.18, U:.88}·F`;
  pressing the active vowel again closes it.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §4 (`Oi` 8110–8136, re-anchored).
- **Dependencies**: REQ-AVATAR-008.
- **Acceptance**: Button presses produce the documented parameter vectors; toggle-off works.
- **Verification**: MAT; WF.

### REQ-INPUT-003 — Tracking master toggles
- **Statement**: The application MUST provide master checkboxes enabling/disabling head-from-tracking
  and brows-from-tracking; when live and enabled, head pose bypasses pointer-look.
- **Classification**: Reference-derived.
- **Evidence**: research/07 §6 (8067–8073).
- **Dependencies**: REQ-RENDER-009, REQ-TRACK-010.
- **Acceptance**: Bypass behavior switches correctly at the live/enabled boundary.
- **Verification**: STATE.

### REQ-INPUT-004 — Hotkey dispatch
- **Statement**: Keyboard dispatch order MUST be: Space = jump → manifest custom-toggle map
  (case-insensitive, `SHIFT+` normalization; `trigger` entries re-fire on repeat) → Shift+digit
  basic-toggle map → digit basic-toggle map → R = reset FX → walk/rotate keys (A/D/W/S/arrows,
  Q/E). Digit map: `{1:mad, 2:starEyes, 3:heartEyes, 4:sweatdrop, 5:blush, 6:tears, 7:smug,
  8:dizzy, 9:glasses, 0:magicAura, -:despair}`. All key handlers are ignored while focus is in
  text-input controls.
- **Classification**: Reference-derived (order and maps Verified; the custom-map-before-built-in
  shadowing consequence — defect 12 #11, DEF-11 — is **resolved (Q-01)**: reference precedence is
  retained as the approved default, including manifest shadowing of built-in digit bindings.
  **Amended (DEC-11)**: all maps become user-remappable per REQ-INPUT-007. No built-in
  precedence or mandatory conflict-resolution behavior is a requirement.
- **Evidence**: research/07 §7 (8596–8623, 8583–8592; corrected AUD-L7/L10).
- **Dependencies**: REQ-AVATAR-009, REQ-ANIM-005.
- **Acceptance**: Dispatch-order test with conflicting bindings; input-focus suppression test.
- **Verification**: STATE; WF.

### REQ-INPUT-005 — Audio device configuration
- **Statement**: Microphone mode MUST expose device selection and a persisted gain control (0.4–2.5)
  plus a live level indicator.
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2 (mic panel); research/07 §5 (gain persistence 8211–8212).
- **Dependencies**: REQ-TRACK-008.
- **Acceptance**: Device switch and gain change take effect live; gain persists.
- **Verification**: WF.

### REQ-INPUT-006 — Webcam device configuration
- **Statement**: Webcam mode MUST expose device selection, a show-video toggle, and start/stop
  controls; stopping MUST fully release the camera and inference resources (reference closes and
  recreates the landmarker per session — cost observation DEF-19).
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2 (webcam panel); research/11 §2 (`In.stop()` 7109–7125); research/12 #19.
- **Dependencies**: REQ-TRACK-005.
- **Acceptance**: Device released on stop (OS-level indicator); restart succeeds.
- **Verification**: WF (future runtime).

### REQ-INPUT-007 — User-remappable hotkeys (new — DEC-11)
- **Statement**: All user-facing hotkey bindings — the built-in digit map, R (reset FX),
  walk/rotate keys, Space (jump where bound), and manifest custom-toggle hotkeys — MUST be
  user-remappable, and the user's mapping MUST persist across restarts. Remapping MUST NOT break
  text-input focus suppression (REQ-INPUT-004) or manifest custom-toggle semantics
  (REQ-AVATAR-009). First stable release scope (DEC-11 item 7).
- **Classification**: Owner-decision derived (DEC-11); not reference-derived (the reference's
  maps are hardcoded).
- **Evidence**: `16-owner-approval-record.md` DEC-11.
- **Dependencies**: REQ-INPUT-004, REQ-AVATAR-009, REQ-UI-012.
- **Acceptance**: Rebinding a built-in and a custom-toggle key takes effect live, survives
  restart, and dispatch follows the documented default order (REQ-INPUT-004; reference
  precedence retained per Q-01).
- **Verification**: STATE; WF.
