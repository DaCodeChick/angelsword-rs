# 04 — Animation and Deformation

Requirement family **REQ-ANIM**. The reference has **no skeletal animation and no keyframed clips**;
all motion is procedural (springs, per-layer vertex deformation, shader blending, keyframed angle
rig). Verified equations and constants are preserved below as behavioral-compatibility anchors.
Compatibility degree is settled by DEC-07: **numerical fidelity with deliberate corrections** —
the mathematics stated here is the approved default behavioral contract, verified by deterministic
mathematical regression; documented corrections and explicitly approved improvements permitted;
approximation for implementation convenience is not. Numerical tolerances and individually
unresolved defect dispositions (DEF-12) remain subject to review.

All requirements: **approval status per `17-requirement-dispositions.md`**.

## Spring dynamics (behavioral core)

### REQ-ANIM-001 — Bounded damped spring integrator
- **Statement**: Each spring MUST implement the verified integrator:

  ```
  dt       = min(dt, 0.033)
  acc      = (target − value) · stiffness − velocity · damping + s     // s = external signal
  velocity = velocity + acc · dt
  value    = value + velocity · dt
  if |value| > maxAbs: value = ±maxAbs; velocity = velocity · (−0.22)  // clamp + bounce
  kick(v): velocity = velocity + v
  ```

  Defaults `stiffness=120, damping=12, maxAbs=2.2`; constructor signature
  `(stiffness, damping, maxAbs)`; target is a per-call argument, not stored state. Integrator is
  semi-implicit (symplectic) Euler.
- **Classification**: Reference-derived.
- **Evidence**: research/06 §1 (class `$e` 3172–3186, corrected AUD-H2/REG-2); acceptance
  checklist item 2.
- **Dependencies**: —
- **Acceptance**: Deterministic test vectors: for fixed (target, dt sequence, s) the value/velocity
  series matches step-by-step, including a bounce event at ±maxAbs and dt clamping above 33 ms.
- **Verification**: MAT.

### REQ-ANIM-002 — Spring channel inventory and constants
- **Statement**: The physics system MUST provide the reference's **35 named spring channels**
  (ahoge X/Y; bunch-holder bh mid/tip X/Y; backdrop-group mid/tip/Y; side-lock L/R mid+tip; hair
  tie; pigtail L/R/Y; irisJig X/Y; clothJig X/Y; lashBnc L/R; ears L/R; wings L/R; capelet X/Y;
  pouch X/Y; skirt X/Y; bodyYaw; bodyRoll) with the reference per-channel constants, including
  verified examples: `ahogeX (148, 5.8, 2.4)`, `ahogeY (165, 6.4, 1.8)`, `pigtailL (86, 6.2, 2.1)`
  (bundle 3202), `pigtailR (84, 6.1, 2.1)` (3203), `pigtailY (104, 7, 1.6)`, `tie (112, 7.2, 1.6)`,
  `irisJigX (260, 14, 0.45)`.
- **Classification**: Reference-derived; **resolved (DEC-07)**: exact per-channel constant
  preservation is binding; the full constant table must be transcribed from bundle
  3189–3223 in the implementation phase.
- **Evidence**: research/06 §1 (count 35 verified; anchors 3189–3223).
- **Dependencies**: REQ-ANIM-001.
- **Acceptance**: Channel count = 35; each channel's (stiffness, damping, maxAbs) equals the
  transcribed reference table.
- **Verification**: INS; MAT (table comparison).

### REQ-ANIM-003 — Blink-driven jiggle impulses
- **Statement**: The physics update MUST compute finite-difference rates `(current − prev)/dt` for
  head yaw/pitch/roll, walkX, root Y, gaze X/Y, and eye-open L/R (prev-state refreshed each frame),
  and on a fast blink per side — `eyeOpen > 0.72 && blinkRate > 3.5` — MUST kick
  `lashBncL/R.kick(min(3.5, rate·0.28))` and `clJigY.kick(min(2.8, rate·0.22))` (cloth-jiggle Y
  receives impulses from both sides).
- **Classification**: Reference-derived.
- **Evidence**: research/06 §2 (3254–3263; verified verbatim, final-acceptance condition 4).
- **Dependencies**: REQ-ANIM-001, REQ-TRACK-007 (eye-open signal).
- **Acceptance**: Synthetic blink-rate input above threshold produces the exact kick magnitudes;
  below threshold produces none.
- **Verification**: MAT; STATE.

## Physics environment

### REQ-ANIM-004 — Ambient wind and gusts
- **Statement**: When wind is enabled (default on): a gust scheduler fires every `3.6 + rand·4.2 s`
  with gust target `(rand−0.35)·0.65` decaying `exp(−dt·0.85)`; wind signal
  `w(t) = sin(t·0.92)·0.14 + sin(t·2.05+1.1)·0.065 + gustTarget`; a manual gust command kicks ~8
  springs with scaled impulses (e.g. `ahogeX.kick(v·5.2)`, `pigtailL.kick(v·4.4)`; UI gust button
  fires `triggerGust(1.05)` plus an ear twitch); an autonomous ear twitch fires every
  `4.8 + rand·5.8 s` (`earL.kick(6.5)`, `earR.kick(−5.8)`, ahoge kicks). Wind strength output feeds
  backdrop sway (REQ-RENDER-011) and per-layer deformation.
- **Classification**: Reference-derived; under DEC-07 (numerical fidelity) the scheduler
  constants and wind-signal form are preserved as verified reference mathematics; corrections
  require documented review, not convenience.
- **Evidence**: research/06 §2 (3237, 3242, 3244, 3265; gust button 8377).
- **Dependencies**: REQ-ANIM-001/002.
- **Acceptance**: Signal formula reproducible; gust/twitch events observable as velocity kicks with
  the documented coefficients.
- **Verification**: MAT; STATE.

## Motion states

### REQ-ANIM-005 — Jump state machine
- **Statement**: Jumping MUST implement states `grounded → crouch → air → land` with verified
  constants: trigger impulse −0.55 on entry to crouch; crouch duration 0.11 s with squash
  `x-scale 1+0.105·l, y-scale 1−0.115·l`; takeoff velocity `jumpVy = 1.62` (default) or 1.36 in
  "full anime" mode, plus upward impulse 1.65; descent stretch `1−0.72·a / 1+a`; gravity 7.8;
  landing at `jumpY ≤ 0` applies impulse −1.95.
- **Classification**: Reference-derived.
- **Evidence**: research/06 §3 (4802–4830; polarity corrected AUD-L3: 1.36 is full-anime, 1.62
  default).
- **Dependencies**: REQ-INPUT-004 (Space trigger).
- **Acceptance**: State sequence and transition timings reproducible; velocities/impulses match
  constants; jump-impulse coefficients into all springs per reference table (3247).
- **Verification**: MAT; STATE.

### REQ-ANIM-006 — Per-layer head-coupled deformation
- **Statement**: Head-group layers MUST receive per-frame position/rotation/scale offsets keyed by
  layer id from rig/physics state, including the verified couplings: `neck` breathing
  `(breathPhase−0.5)·0.005` y-offset; `pointed_ear_*` rotation `∓earAngle·0.14`; pigtail
  x/rotation couplings (`pigtailY·0.024`, `pigtailLX·0.14`, `pigtailY·0.16` terms) and quadratic
  tip-bend vertex deformation with pivot-distance falloff `O²` (`P.x += O²·(pigtailLX·0.072 +
  windStrength·0.062)`, `P.y += O²·(pigtailY·0.088 + …)`); `front_bangs` `bangsY·0.012`; ahoge
  combined spring offsets with scale gain `1 + ahogeY·0.1`. Hidden/masked layers are skipped.
- **Classification**: Reference-derived.
- **Evidence**: research/06 §5 (5743–5790, 4972–4989); stateless-per-frame via REQ-RENDER-005.
- **Dependencies**: REQ-AVATAR-005, REQ-ANIM-002.
- **Acceptance**: With frozen physics inputs, per-layer transforms equal reference computation
  (transcribed table).
- **Verification**: MAT; VIS (deferred).

### REQ-ANIM-007 — Walk and body motion
- **Statement**: Keyboard walk input MUST set a horizontal walk velocity; `walkX` clamps to ±4.6;
  walking modulates apparent depth via `walkScale` evolving exponentially within [0.32, 2.35] from a
  depth-velocity channel; final character x = `walkX + dragOffsetX`; walkX rate feeds the
  blink/jiggle rate block (REQ-ANIM-003).
- **Classification**: Reference-derived.
- **Evidence**: research/06 §4 (4840–4870, 8420–8470; clamps 4861).
- **Dependencies**: REQ-INPUT-004 (walk keys).
- **Acceptance**: Clamp boundaries hold; walkScale bounds hold under synthetic input.
- **Verification**: MAT; STATE.

## Angle rig and expressions

### REQ-ANIM-008 — Per-frame angle-rig evaluation
- **Statement**: When an angle rig exists, the application MUST evaluate eye (left/right), mouth,
  and designated layer (e.g. `cheek_blush`) channels per frame from head yaw/pitch via the key
  interpolation helper (yaw-slope precomputed tracks), and MUST suppress the procedural eye/mouth
  fallback offsets when rig eye records are present.
- **Classification**: Reference-derived.
- **Evidence**: research/04 §3, research/06 §6 (evaluations 4904–4908; suppression 4867;
  helper `qi` 630; `evalCh` 1041).
- **Dependencies**: REQ-AVATAR-007.
- **Acceptance**: Channel values at key and mid-key yaw/pitch match interpolation test vectors;
  suppression toggle observable via state introspection.
- **Verification**: MAT; STATE.

### REQ-ANIM-009 — Expression presets and toggles
- **Statement**: The application MUST support (a) an expression-preset bundle system (reference
  presets include neutral, mad, smug, despair, wink, …) applied with per-key smoothing, viseme
  weights clamped 0..1, and rig blush merge; and (b) 16 basic envelope-driven toggles (`mad,
  starEyes, heartEyes, sweatdrop, blush, tears, smug, dizzy, despair, magicAura, wink, smirk, pout,
  surprised, sleepy, bleh`) each with on/off delay+duration envelopes and per-model hiding; plus
  (c) manifest custom toggles (REQ-AVATAR-009) and a reset-FX command.
- **Classification**: Reference-derived.
- **Evidence**: research/06 §7 (presets `Va` 1122; blending 1382–1573; toggle table `sn` 3348;
  reset button 8126–8131).
- **Dependencies**: REQ-AVATAR-009.
- **Acceptance**: Toggling a basic toggle ramps blend over its envelope and returns to baseline;
  preset application changes the face-target bundle; per-model hiding honored.
- **Verification**: STATE; WF.

### REQ-ANIM-010 — Canvas-drawn FX overlay set
- **Statement**: The application SHOULD provide the reference FX overlay set (anger vein, sweatdrop,
  despair shadow/lines, stars/hearts eyes, tears with aging, dizzy rings, steam, floating hearts,
  magic sparkles, plasma sparks, honey drops) and paired glow+hatch blush meshes with strength
  control 0..2.
- **Classification**: Reference-derived; **resolved (DEC-06/DEC-11)**: the FX overlay set is in
  first stable release scope (DEC-11 item 6 — original decorative effects); visual acceptance
  deferred to controlled baselines.
- **Evidence**: research/06 §7 (`en` 3063; blush blend ~4339; strength control).
- **Dependencies**: REQ-RENDER-007.
- **Acceptance**: Each enabled FX renders and ages per its envelope; blush strength observable.
- **Verification**: VIS (deferred).

## Idle, breathing, audio-reactive behavior

### REQ-ANIM-011 — Idle fallback
- **Statement**: When no live tracking is active (packet timeout 1.5 s — REQ-TRACK-010), the
  application MUST synthesize idle gaze/head motion: pointer-following when cursor-gaze is enabled,
  otherwise slow Lissajous drift; breathing continues per a persisted toggle (default on).
- **Classification**: Reference-derived.
- **Evidence**: research/06 §9 (`computeIdleFallback` 1313; frame loop 8973); research/03 §3.
- **Dependencies**: REQ-TRACK-010.
- **Acceptance**: Idle synthesis activates exactly when live-tracking flag clears; pointer-follow
  mode tracks pointer.
- **Verification**: STATE; WF.

### REQ-ANIM-012 — Speech Animation Preview pseudo-viseme cycle
- **Statement**: A **"Speech Animation Preview"** mode MUST drive a procedural mouth cycle
  without audio: step `floor(t/0.52) % 6` cycling A/E/I/O/U/closed, per-step envelope
  `pow(sin(π·frac), 0.55)`, plus head bob `sin(t·1.4)·0.14`; activating it disables manual
  override and relabels the control. The user-facing label replaces the reference label
  "Demo Speech" — an **approved intentional divergence (Q-03; DEF-07 corrected)**; the underlying
  simulation behavior is preserved and no synthesized speech or audio is produced. Historical
  research descriptions retain the original reference terminology.
- **Classification**: Reference-derived (behavior) with approved DEC/CLAR label amendment.
- **Evidence**: research/06 §9 (1356–1362); research/10 §3.3 (handler 8193; corrected AUD-M3);
  `16-owner-approval-record.md` CLAR (Q-03).
- **Dependencies**: REQ-UI-006.
- **Acceptance**: Cycle steps and envelopes match; no audio is produced (verified absence,
  research/08 §3).
- **Verification**: MAT; STATE.

### REQ-ANIM-013 — Microphone-driven facial animation
- **Statement**: In microphone mode, mouth parameters (`mouthOpen`, `jawOpen`, viseme weights,
  `mouthForm`, `mouthFunnel`, `mouthPucker`), a speech-simulated head nod (exponential approach
  rate 9 above level 0.14) and brow lift (`smoothOpen·0.24`) MUST be derived from the audio analysis
  (REQ-TRACK-008/009) and override the idle-fallback mouth fields.
- **Classification**: Reference-derived.
- **Evidence**: research/06 §8; research/07 §5 (7247–7300); frame-loop override 8976–8990.
- **Dependencies**: REQ-TRACK-008, REQ-TRACK-009.
- **Acceptance**: With deterministic FFT-band input, derived parameters match reference formulas.
- **Verification**: MAT; I/O.

### REQ-ANIM-014 — Audio (SFX) engine behavior
- **Statement**: Toggle SFX MUST support one-shot pitch-randomized sounds and looping idle voices
  with startup→idle handoff per `{startup, idle, end}` definitions, on/off-delay scheduling, stop-all
  with fade, buffer-cache clearing on model switch, and master volume/mute with the reference emoji
  thresholds (muted or 0 → 🔇, <45% → 🔉, else 🔊).
- **Classification**: Reference-derived.
- **Evidence**: research/06 §8 (`Yn` 6600; loop trimming 6750; `stopAll` 6786; `clearCache` 6688;
  model-switch preload 7792); research/10 §2 (mute thresholds 7689).
- **Dependencies**: REQ-AVATAR-009 (SFX fields).
- **Acceptance**: SFX lifecycle events observable (start/idle/stop) under toggle envelopes; volume/
  mute state applied to output.
- **Verification**: STATE; WF.

### REQ-ANIM-015 — Hardcoded model-specific coupling is a divergence risk
- **Statement**: The reference contains constants coupled to the bundled avatar (default iris average
  RGB `[86,50,38]` at 3800/4109; eyebrow render-order offset `10+41.5` at 4571). angelsword-rs
  SHOULD derive such values from manifest/rig data rather than hardcode; retaining the hardcoded
  behavior for reference-model parity MUST be an explicit, documented decision.
- **Classification**: Proposed (derivation) with reference-derived facts; **resolved (DEC-03)**:
  data-derived values are the SHOULD-level default so imported user packages render
  palette-independently; retaining the hardcoded behavior for reference-model parity requires an
  explicit documented decision.
- **Evidence**: research/06 §7 (AUD-L16).
- **Dependencies**: REQ-AVATAR-002.
- **Acceptance**: Imported models with different palettes render without reference-model
  palette artifacts.
- **Verification**: VIS (deferred); INS.