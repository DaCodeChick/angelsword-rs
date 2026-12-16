# 06 — Animation & Deformation

> Reconciled against `audit/`: spring semantics corrected (AUD-H2 — third parameter is an absolute bound with velocity bounce, not mass/scale), spring inventory corrected to 35 (AUD-L12; audit's own count of 33 was itself slightly off — actual `new $e(` count is 35), jump-polarity corrected (AUD-L3), `en` line anchor fixed (3063, not 3734), audio engine `Yn` identity fixed, hardcoded bundled-avatar constants documented (AUD-L16).

Citations: `work/beautified/index.beauty.js`. The avatar has **no skeletal animation and no keyframed clips**; all motion is procedural: spring physics, per-layer CPU vertex deformation, shader-level blending, and a keyframed *angle rig* evaluated per frame.

## 1. Spring primitives (class `$e`, line 3172–3186) — corrected during reconciliation (audit AUD-H2)

`constructor(stiffness = 120, damping = 12, maxAbs = 2.2)`. Stored fields: `value`, `velocity` (declared via `u(this, …)`) plus `stiffness`, `damping`, `maxAbs` (assigned in the constructor); **`target` is not a stored field** — it is the per-call first argument of `step(target, dt, s)` (corrected in the final correction pass, closure-audit REG-2). `step(target, dt, s)`:

```
dt  = min(dt, 0.033)                                  // dt clamp
acc = (target - value) * stiffness - velocity * damping + s   // s: optional external signal arg
velocity += acc * dt
value    += velocity * dt
if (|value| > maxAbs) { value = ±maxAbs; velocity *= -0.22 }  // hard stop + bounce
```

So the third parameter is a **hard amplitude bound with a −0.22 restitution factor** (overshoot clamps and the velocity reverses at 22%), *not* "mass/scale" as the earlier note claimed. `kick(v)` adds `v` directly to `velocity`. The integrator is semi-implicit (symplectic) Euler with a 33 ms dt clamp.

Instantiated in the physics class `tn` (3187) with per-body-part constants at 3189–3223 — **35 springs** (corrected count; the earlier "~20" was wrong and the audit's 33 was also slightly low). Examples: `ahogeX (148, 5.8, 2.4)`, `ahogeY (165, 6.4, 1.8)`, `pigtailL (86, 6.2, 2.1)` (3202), `pigtailR (84, 6.1, 2.1)` (3203 — exact per-line anchors verified in the final correction pass), `pigtailY (104, 7, 1.6)`, `tie (112, 7.2, 1.6)`, `irisJigX (260, 14, .45)`. Full set: ahoge X/Y; bunch-holder `bh` mid/tip X/Y; backdrop-group mid/tip/Y; side-lock L/R mid+tip; hair tie; pigtail L/R/Y; iris jiggle X/Y; cloth jiggle X/Y; lash bounce L/R; ears L/R; wings L/R; capelet X/Y; pouch X/Y; skirt X/Y; bodyYaw; bodyRoll.

## 2. Physics system (class `tn`, 3187–3347)

- **Ambient wind**: when `windEnabled` (default true, 3237), a gust scheduler fires every `3.6 + rand*4.2 s`, gust target `(rand-0.35)*0.65`, decaying `exp(-dt*0.85)`; wind signal `se = sin(t*0.92)*0.14 + sin(t*2.05+1.1)*0.065 + gustTarget` (3265).
- **triggerGust(v)** (3242): kicks ~8 springs with scaled impulses (e.g. `ahogeXSpring.kick(v*5.2)`, `pigtailL.kick(v*4.4)`); UI "gust" button fires `triggerGust(1.05)` + ear twitch (8377).
- **Ear twitch**: autonomous timer `4.8 + rand*5.8 s`, random ear, `kick(4.2)` (3265).
- **Jump impulses** `triggerJumpImpulse(t)` (3247): lands/kicks every spring with signed coefficients (bhMidY −4.5×, bhTipY −6.8×, bgY −5.2×, ahogeY −7.2×, pouchY −6.4×, etc.), plus random horizontal noise `(rand−.5)·|t|·2.5` on bhTipX. Ear twitch `triggerEarTwitch()` (3244): `earL.kick(6.5)`, `earR.kick(-5.8)`, ahoge kicks.
- **Blink-driven jiggle kicks** (added in the final correction pass, closure-audit REG-7 / D-8 residue): `tn.update` computes finite-difference rates of its motion inputs against per-channel previous-value state (3254–3262): head yaw/pitch/roll, `walkX`, root Y, gaze X/Y, and eye-open L/R — each `rate = (current − prev)/dt` with the prev-state refreshed at the end of the block. On a fast blink — per side, `eyeOpen > 0.72 && blinkRate > 3.5` (3263) — it kicks `lashBncL/R.kick(min(3.5, rate·0.28))` and `clJigY.kick(min(2.8, rate·0.22))` (cloth jiggle Y receives the impulse from both sides). So blinking produces visible lash/cloth jiggle impulses; the head/walk/gaze rates feed the same per-frame block as feedforward state.
- Physics output record includes `pigtailLX/pigtailRX/pigtailY`, `windStrength`, `bangsY`, `ahogeX/Y`, `earL/RAngle`, `breathPhase` etc. (3321–3323 + consumers at 5743).

## 3. Jump state machine (class `Ln`, 4802–4830)

States `grounded|crouch|air|land`. `triggerJump()` (Space, 4802): from grounded/land → `crouch`, timer 0, physics impulse −0.55. Squash constants (4821–4827): crouch scale `1+0.105*l / 1-0.115*l`; after 0.11 s → `air` with **`jumpVy = isFullAnime ? 1.36 : 1.62`** (corrected during reconciliation, audit AUD-L3 — the earlier note inverted the polarity: 1.36 applies in "full anime" mode, 1.62 is the default) and upward impulse 1.65; on descent, stretch `1-0.72a / 1+a`; landing at `jumpY <= 0` → `land` + impulse −1.95; gravity 7.8.

## 4. Walk / drag / rotate (4840–4870, 8420–8470)

- Keyboard `a/d` (and arrows) set walk velocity; `walkX` clamped ±4.6; `walkScale` evolves exponentially within `[0.32, 2.35]` from a depth-velocity channel (4848) — walking also changes apparent depth/size.
- Middle-drag sets `dragOffsetX/Y` (clamped ±5.5/±3.5 via world-plane raycast); `wheel` while holding left button rotates character: `userRotateZ -= deltaY*0.0014` and kicks physics (8571 region).
- Final character x = `walkX + dragOffsetX` (4861).

## 5. Per-layer head-coupled deformation (5743–5790)

Each frame, for head-group layers, position/rotation/scale offsets are computed **by layer id**:
- `neck`: y += `(breathPhase-0.5)*0.005` (breathing).
- `pointed_ear_left/right`: ∓`earAngle*0.14` rotation.
- `pigtail_left/right`: x += `pigtailY*0.024`, rot += `pigtailLX*0.14 - … ∓ pigtailY*0.16 - …` (5743); additional sway `pigtailL/R` mesh pass at 4972–4989 with quaternion-ish clamps `is(..., 1.85)` and CPU vertex deform: `P.x = U + O²·(pigtailLX*0.072 + windStrength*0.062) + …`, `P.y = N + O²·(pigtailY*0.088 + …)` where `O` is a normalized distance-from-pivot falloff — quadratic bend toward the tip.
- `front_bangs/hairpin`: y += `bangsY*0.012`; `cowlick_*`: x/rot from `bangsY` and `ahogeX`; `ahoge`: combined y/x spring offsets with scale gain `1 + ahogeY*0.1` (5743).
- Masked/hidden layers are skipped via a visibility predicate `M(id)` (4973 etc.).

`ji.deform(fn)` (doc 04 §2) applies these per-vertex; base positions are cached so deformation is stateless per frame (no drift).

## 6. Angle rig evaluation (class `Ao`, doc 04 §3)

Per frame, `Ln.update` evaluates `evaluateEye("left"/"right", yaw, pitch)`, `evaluateMouth(yaw, pitch)`, `evaluateLayer("cheek_blush", …)` (4904–4908) from keyframe tables indexed by head yaw/pitch; interpolation helper `qi` (630); channel interpolation `evalCh` (1041) supports per-vertex lattices (`lx/ly` arrays), tint, rim-light, and z-order tracks; eye parts get sclera/iris/lash/brow sub-lattices (1060–1067). When a rig with eye lattices is present, eye layer transforms are fully rig-driven (4744–4755); the procedural fallback offsets are disabled (4867).

## 7. Expressions & anime FX

- **Expression presets** table `Va` (1122): `neutral, mad, smug, despair, wink, …` — each preset is a bundle of face-target overrides applied through class `Ha` (`setExpression`, blending at 1382–1573 with per-key smoothing, viseme weights clamped 0..1, blush from `angleRig.cheekBlush` merged at 1546).
- **Basic toggles** (`sn`, 3348): `mad, starEyes, heartEyes, sweatdrop, blush, tears, smug, dizzy, despair, magicAura, wink, smirk, pout, surprised, sleepy, bleh`. Toggles are envelope-driven: each has on/off delay+duration and a blend value (`customState`, `customBlend`, QA `getToggleSchema` 8889). Hidden per-model via the disabled set (glasses hidden unless `hasGlasses`, plus `getDisabledBasicKeys()`; ~7823).
- **Custom toggles** are manifest-declared (`customToggles[]`) with optional hotkeys (hotkey map `Ee` incl. `SHIFT+` normalization; builder `Ki()` 7763–7800), exclusive groups, and trigger-vs-toggle semantics (`trigger` flag → momentary re-trigger without state flip).
- **Canvas-drawn FX** (class `en`, **3063** — corrected anchor; earlier note said 3734, which is class `xn`): anger vein, sweatdrop, despair shadow/lines, yandere shadow, stars/hearts, tears with beads + aging, dizzy orbit rings/stars, steam puffs, floating hearts, magic sparkles, plasma sparks, honey drops; blush rendered as paired glow+hatch meshes parented to head with stencil support (`hasFaceStencil`, sclera stencil bits — stencil setup incl. `stencilWrite/Func/Ref/Fail/ZFail/ZPass` at 4639, blending fields ~3987–3996).
- **Blush strength** user control 0..2 (`setBlushStrength`; blend at ~4339).

**Hardcoded bundled-avatar coupling (added during reconciliation, audit AUD-L16):** several constants are specific to *Queri Lilibit* rather than manifest-driven — the default iris average RGB `[86, 50, 38]` (3800, 4109), the eyebrow render-order offset `10 + 41.5` (4571), and a rim-light shader comment referencing `back_hair` (192). The renderer therefore contains implicit knowledge of the built-in model's palette/layer ordering.

## 8. Audio-reactive & speech animation

- Mic mode drives `mouthOpen/jawOpen/viseme*/browL/Y/headPitch` from FFT analysis (doc 07 §5); dominant-viseme chips update in the loop (8976–8990).
- **Toggle SFX**: manifest `standardToggleSfx` / `customToggles[].sfx` with `{startup, idle, end}` loops; the engine is **`Yn` (6600)** — instance `L` (7475) (corrected during reconciliation, audit AUD-M1; earlier note called it "`An`-adjacent") — with pitch-randomized one-shots, looped idle voices (`loopStart/loopEnd` trimming at 6750), on/off-delay scheduling (startup → idle handoff), `stopAll(fade)` (6786), `clearCache()` (6688), master volume slider + mute with emoji states, and preload on model load (`L.stopAll(.06), L.clearCache()` at 7792 on model switch).
- **Demo Speech** drives the idle-fallback pseudo-viseme cycle (1356–1362) via the `speechActive` flag `H` (button 8193; consumed 8973) — it animates the mouth *without audio*; see doc 12 #7 (corrected during reconciliation).

## 9. Idle behavior

When no live tracking (1.5 s packet timeout, doc 07), `computeIdleFallback(dt, pointerX, pointerY, cursorGazeOn, speechActive)` (1313) synthesizes gaze/head motion; with cursor-gaze enabled the head follows the pointer; otherwise slow Lissajous drift. When `speechActive` is set, a **pseudo-viseme cycle** runs (1356–1362): step `floor(t/0.52) % 6` cycling A/E/I/O/U/closed shapes, per-step envelope `pow(sin(π·frac), 0.55)`, plus head bob `sin(t·1.4)·0.14` (this is what the "Demo Speech" button drives — doc 12 #7). Breathing continues via `physics.breathingEnabled` (default on, persisted, 7973).