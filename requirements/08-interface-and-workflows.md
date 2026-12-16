# 08 — Interface and Workflows

Requirement family **REQ-UI**. These are functional workflow requirements: what the user can
accomplish and observe. Exact visual reproduction of the reference interface (layout, styling,
drawer placement, emoji usage) is **not** an authorized requirement (DEC-02 boundary; the render
fidelity standard is DEC-06). Workflow coverage mirrors research/10; first-release scope is
DEC-11 (complete applicable approved feature set on Apple Silicon macOS, including remappable
hotkeys and a user-facing pause control); interface quality bar includes standard desktop
accessibility (REQ-NFR-012, DEC-11).

All requirements: **approval status per `17-requirement-dispositions.md`**.

## Workflows

### REQ-UI-001 — Startup workflow
- **Statement**: On launch the application MUST: load the persisted (or default) model with visible
  progress indication; restore persisted tracking mode and start its server/device per that mode;
  fetch and display status of output and tracking subsystems; and support bootstrapping overrides
  (model id, camera preset, force-on toggles, splash suppression) via launch configuration
  (reference: URL query params fed from environment variables).
- **Classification**: Reference-derived (workflow); the query/env mechanism is one implementation —
  the obligation is documented non-UI bootstrapping.
- **Evidence**: research/10 §5 (query/env; main.cjs:957–962); research/11 §4 (startup sequence);
  splash timing 7868–7876 (`max(250, 1650−elapsed)`).
- **Dependencies**: REQ-AVATAR-011, REQ-TRACK-001, REQ-OUTPUT-009.
- **Acceptance**: Each override takes effect at boot; persisted state restores; startup failure is
  reported (contrast DEF-17: reference only console.errors — proposed improvement).
- **Verification**: WF.

### REQ-UI-002 — Primary broadcast workflow
- **Statement**: The primary workflow MUST support: select tracking source → avatar reacts live →
  enable frame output → configure output identity/resolution → external compositing app consumes
  the stream per documented guidance.
- **Classification**: Reference-derived.
- **Evidence**: research/10 §3.1.
- **Dependencies**: REQ-TRACK-001, REQ-OUTPUT-001..010.
- **Acceptance**: End-to-end workflow demonstrable (deferred to runtime phase).
- **Verification**: WF (future).

### REQ-UI-003 — Model import workflow
- **Statement**: The user MUST be able to import a model package, see validation outcomes, have the
  imported model auto-selected, hear its SFX preload, and have the selection persisted across
  restarts; imported models are distinguishable from built-ins and removable (REQ-MODEL-007).
- **Classification**: Reference-derived.
- **Evidence**: research/10 §3.2; research/04 §5.
- **Dependencies**: REQ-MODEL-001..007.
- **Acceptance**: Workflow completion observable end-to-end; failure paths per REQ-MODEL-010.
- **Verification**: WF (future).

### REQ-UI-004 — Avatar selection
- **Statement**: The user MUST be able to switch between built-in and imported models at runtime;
  switching reloads resources per REQ-AVATAR-011/012 and persists the active model.
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2 (model selects 7654–7666); persistence `as_cutielab_active_model`
  (research/03 §4).
- **Dependencies**: REQ-AVATAR-011.
- **Acceptance**: Switch completes with stale-load protection; persistence verified across restart.
- **Verification**: WF; STATE.

## Control surface (functional groups)

### REQ-UI-005 — Camera controls
- **Statement**: The interface MUST expose: the four camera presets; zoom; exploded-view orbit
  controls; and cursor-gaze camera toggle semantics (REQ-RENDER-008/009).
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2 (camera group; `hi(preset)`).
- **Dependencies**: REQ-RENDER-008/009.
- **Acceptance**: Each control produces its documented camera-state change.
- **Verification**: WF; STATE.

### REQ-UI-006 — Expression, toggle, and physics controls
- **Statement**: The interface MUST expose: expression preset chips; the 16 basic toggles (with
  per-model hiding and hotkey labels); manifest custom toggles (with styles, exclusive-group
  indicators, hotkey labels); Reset FX; a wind toggle; a breathing toggle (persisted); a
  manual gust + ear-twitch trigger button; and the **user-facing animation pause control**
  (DEC-11 item 8; simulation semantics per REQ-RUNTIME-001).
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2 (expressions/toggles/physics groups; gust handler 8377).
- **Dependencies**: REQ-ANIM-004/009, REQ-AVATAR-009, REQ-INPUT-004.
- **Dependencies**: REQ-ANIM-004/009, REQ-AVATAR-009, REQ-INPUT-004, REQ-RUNTIME-001.
- **Acceptance**: Every control actuates its subsystem; envelopes observable; hotkey labels match
  (remapped) bindings; pause freezes and resumes the simulation.
- **Verification**: WF.

### REQ-UI-007 — Manual posing workflow
- **Statement**: The interface MUST support tracker-free posing: 16 manual sliders with auto-enable
  semantics, viseme buttons with toggle semantics, Speech Animation Preview toggle
  (REQ-ANIM-012; label per Q-03), and Clear
  manual (REQ-INPUT-001/002).
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2–3.3 (manual drawer 8230–8340).
- **Dependencies**: REQ-INPUT-001/002, REQ-ANIM-012.
- **Acceptance**: A full manual pose is reproducible; clear restores defaults.
- **Verification**: WF.

### REQ-UI-008 — Tracking configuration workflow
- **Statement**: The interface MUST expose a tracking-mode selector and per-mode panels:
  VBridger (port, apply, connection approval, status), VTS Mobile (IP/port, connect/disconnect),
  iFacial (port, allowed IP, start/stop), webcam (device, show-video, start/stop), mic (device,
  gain, start/stop, level). Status surfaces must show per-source connection state (e.g. plugin
  name, packet rate, port; peer IP; face state). **Resolved (DEC-04)**: all three external-source
  panels exist; the VBridger panel reflects explicit-approval-by-default semantics (no
  auto-approve-by-default) and the network-restriction configuration (REQ-TRACK-018).
- **Classification**: Reference-derived with DEC-04 amendments.
- **Evidence**: research/10 §2 (tracking panel; `so()` 8258–8260); research/07 §1–3.
- **Dependencies**: REQ-TRACK-001..004, REQ-TRACK-018.
- **Acceptance**: Each source's panel configures, connects, and reports status; unapproved
  connections are visibly pending/rejected under default settings.
- **Verification**: WF (impl-test phase).

### REQ-UI-009 — Sensitivity and calibration controls
- **Statement**: The interface MUST expose persisted controls: head sensitivity (0.2–1.8), mouth
  open (0–1.8), mouth position/tilt (0–1.8), frown/smile bias (−1..1), brow furrow (0.2–2.5),
  blush (0..2), viseme snap (0..1); invert checkboxes (gaze X, pitch, roll); link-eyes and mirror
  toggles; head/brow tracking master checkboxes; Set-center and Reset-calibration buttons; mic gain
  (0.4–2.5).
- **Classification**: Reference-derived (ranges are reference-enforced).
- **Evidence**: research/10 §2 (slider group 8000–8090); research/03 §4 (persistence keys/ranges);
  research/07 §6.
- **Dependencies**: REQ-TRACK-012..016.
- **Acceptance**: Range clamps enforced; values persist; effects observable per REQ-TRACK formulas.
- **Verification**: WF; MAT.

### REQ-UI-010 — Output configuration workflow
- **Statement**: The interface MUST expose: output enable/disable; compatibility/CPU-share toggle
  (only where the selected Windows mechanism has an analog — DEC-05); stream/sender name with
  apply; resolution selection; include-scene checkbox; framing configuration (REQ-RENDER-014);
  status text with platform-appropriate consumer guidance (REQ-OUTPUT-010); and badge/status
  indicators for output and tracking subsystems. Controls are platform-appropriate per the
  selected mechanism (technology evaluation deferred).
- **Classification**: Reference-derived with DEC-05/DEC-08 amendments.
- **Evidence**: research/10 §2 (Spout panel); research/05 §5 (compat mode 8476–8484).
- **Dependencies**: REQ-OUTPUT-002/009/010/011, REQ-RENDER-014.
- **Acceptance**: Configuration changes take effect live and persist where the reference persists
  (compat flag persists in renderer storage).
- **Verification**: WF.

### REQ-UI-011 — Status and diagnostics surface
- **Statement**: The application MUST provide a live status surface including: a live tracking-HUD
  (reference refresh ≈95 ms: HeadX/Y/Z, Gaze, EyeL/R, MouthOpen, Form-Fun, MouthX, Brows, Viseme);
  subsystem status chips (scene mode, tracking, output, mic level); and a machine-readable state
  export covering model, camera, tracking frame, and subsystem status (reference analog: `getStats`).
- **Classification**: Reference-derived (HUD fields and cadence SHOULD-level); **amended (DEC-13)**:
  this surface is part of the production diagnostics obligation (REQ-NFR-015) — runtime
  statistics, tracking status, and output status are required in production builds; deep state
  inspection for QA belongs to development/test builds (REQ-NFR-010); diagnostics comply with
  privacy requirements.
- **Evidence**: research/10 §1/§4 (HUD 8940–8958/9017–9023; `getStats` 8921–8944); research/03 §3
  (95 ms cadence 9016).
- **Dependencies**: REQ-NFR-010.
- **Acceptance**: HUD fields update with live tracking; exported state matches internal state.
- **Verification**: STATE; WF.

### REQ-UI-012 — Settings persistence
- **Statement**: All user-tunable settings enumerated in REQ-UI-008/009/010 (plus volume/mute,
  breathing, invert flags, active model, tracking mode, device ids, output compat, hotkey
  remappings per REQ-INPUT-007, framing configuration per REQ-RENDER-014) MUST persist across
  restarts. **Resolved (Q-04)**: applicable server-side configuration — including tracking ports
  and output sender names — MUST also persist across restarts, replacing the reference's
  session-scoped behavior with persistent application configuration (intentional divergence).
  Persistence MUST NOT silently authorize external connections or weaken the DEC-04 network
  posture (REQ-TRACK-018); transient connection state, credentials, active broadcasting state,
  and authorization grants are not required to persist. Persistence mechanism, storage format,
  and storage location are deferred to architecture design.
- **Classification**: Reference-derived (renderer-side settings) with approved Q-04 amendment
  (server-side persistence).
- **Evidence**: research/03 §4 (localStorage keys; "no settings file for the main process"; tracking/
  spout settings in-memory).
- **Dependencies**: —
- **Acceptance**: Restart restores persisted values, including applicable server-side
  configuration (tracking ports, output sender name); restored configuration does not alter the
  restricted-by-default network policy or grant connection approvals.
- **Verification**: WF.

### REQ-UI-013 — Error handling and user feedback
- **Statement**: User-visible failures (manifest load, media permission denial, device errors,
  output/helper errors, import errors) MUST be surfaced in the interface with actionable text;
  permissions denial MUST NOT crash the application. Startup failure MUST be visible to the user
  (proposed improvement over reference behavior, DEF-17).
- **Classification**: Reference-derived (per-subsystem error surfacing) + Proposed (startup-failure
  visibility); **resolved (DEC-13)**: startup-failure visibility is approved as part of the
  production troubleshooting-information obligation (DEF-17 corrected; reference only logs —
  research/11 §5, research/12 #17).
- **Evidence**: research/11 §5 (failure modes); research/12 #17.
- **Dependencies**: REQ-MODEL-010, REQ-OUTPUT-009, REQ-TRACK-005/008.
- **Acceptance**: Each injected failure produces the documented user-visible message.
- **Verification**: WF (future).

### REQ-UI-014 — Audio output controls
- **Statement**: The interface MUST expose master volume (0–100%) and mute, with state feedback;
  mute semantics per REQ-ANIM-014.
- **Classification**: Reference-derived.
- **Evidence**: research/10 §2 (volume slider `V`, mute `Ne`, thresholds 7689).
- **Dependencies**: REQ-ANIM-014.
- **Acceptance**: Volume/mute affect SFX output and persist.
- **Verification**: WF.