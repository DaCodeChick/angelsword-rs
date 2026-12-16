# 06 — Animation & Deformation

Citations: `work/beautified/index.beauty.js`. The avatar has **no skeletal animation and no keyframed clips**; all motion is procedural: spring physics, per-layer CPU vertex deformation, shader-level blending, and a keyframed *angle rig* evaluated per frame.

## 1. Spring primitives (class `$e`, line 3172)

Damped spring with `kick(impulse)` and `step(target, dt, ...)`; instantiated in the physics class `tn` (3187) with per-body-part constants, e.g. pigtail springs `new $e(86, 6.2, 2.1)` (stiffness 86, damping 6.2, mass/scale 2.1), pigtailY `(104, 7, 1.6)` (3202–3204). Named springs include ahoge X/Y, twin-tail/bunch-holder (bh) mid/tip, side locks, hair tie, ears L/R, wings L/R, capelet, skirt, pouch (visible in impulse code 3242–3249).

## 2. Physics system (class `tn`, 3187–3347)

- **Ambient wind**: when `windEnabled` (default true, 3237), a gust scheduler fires every `3.6 + rand*4.2 s`, gust target `(rand-0.35)*0.65`, decaying `exp(-dt*0.85)`; wind signal `se = sin(t*0.92)*0.14 + sin(t*2.05+1.1)*0.065 + gustTarget` (3265).
- **triggerGust(v)** (3242): kicks ~8 springs with scaled impulses (e.g. `ahogeXSpring.kick(v*5.2)`, `pigtailL.kick(v*4.4)`); UI "gust" button fires `triggerGust(1.05)` + ear twitch (8377).
- **Ear twitch**: autonomous timer `4.8 + rand*5.8 s`, random ear, `kick(4.2)` (3265).
- **Jump impulses** (3247–3249): landing/jump kicks every spring with signed coefficients (bhTipY −6.8×, ahogeY −7.2×, pouchY −6.4×, etc.), plus random horizontal noise on bhTipX.
- Physics output record includes `pigtailLX/pigtailRX/pigtailY`, `windStrength`, `bangsY`, `ahogeX/Y`, `earL/RAngle`, `breathPhase` etc. (3321–3323 + consumers at 5743).

## 3. Jump state machine (class `Ln`, 4802–4830)

States `grounded|crouch|air|land`. `triggerJump()` (Space, 4802): from grounded/land → `crouch`, timer 0, physics impulse −0.55. Squash constants: crouch scale `1+0.105*l / 1-0.115*l`; after 0.11 s → `air` with `jumpVy = 1.36` (or 1.62 for "full anime" mode) and upward impulse 1.65; on descent, stretch `1-0.72a / 1+a`; landing at `jumpY <= 0` → `land` + impulse −1.95 (4821–4827).

## 4. Walk / drag / rotate (4840–4870, 8420–8470)

- Keyboard `a/d` (and arrows) set walk velocity; `walkX` clamped ±4.6; `walkScale` evolves exponentially within `[0.32, 2.35]` from a depth-velocity channel (4848) — walking also changes apparent depth/size.
- Middle-drag sets `dragOffsetX/Y` (clamped ±5.5/±3.5 via world-plane raycast, 8424–8429); `wheel` while holding left button rotates character: `userRotateZ -= deltaY*0.0014` and kicks physics `triggerGust(-deltaY*0.0022)` (8455–8457).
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
- **Basic toggles** (`sn`, 3348): `mad, starEyes, heartEyes, sweatdrop, blush, tears, smug, dizzy, despair, magicAura, wink, smirk, pout, surprised, sleepy, bleh`. Toggles are envelope-driven: each has on/off delay+duration and a blend value (`customState`, `customBlend`, QA `getToggleSchema` 8900+). Hidden per-model via `$t` disabled set (glasses hidden unless `hasGlasses`, plus `getDisabledBasicKeys()`; 7906–7925).
- **Custom toggles** are manifest-declared (`customToggles[]`) with optional hotkeys (mapped through `Ee` map incl. `SHIFT+` normalization, 7726–7740), exclusive groups, and trigger-vs-toggle semantics (`trigger` flag → momentary re-trigger without state flip, `Ri()`, 7745–7800).
- **Canvas-drawn FX** (class `en`, 3734): anger vein, sweatdrop, despair shadow/lines, yandere shadow, stars/hearts, tears with beads + aging, dizzy orbit rings/stars, steam puffs, floating hearts, magic sparkles, plasma sparks, honey drops (field list at 4441); blush rendered as paired glow+hatch meshes parented to head with stencil support (`hasFaceStencil`, sclera stencil bits, 3987–3996, 4441).
- **Blush strength** user control 0..2 (`setBlushStrength`, 4777; blend at 4339–4340).

## 8. Audio-reactive & speech animation

- Mic mode drives `mouthOpen/jawOpen/viseme*/browL/Y/headPitch` from FFT analysis (doc 07 §5); dominant-viseme chips update in the loop (8985–8988).
- **Toggle SFX**: manifest `standardToggleSfx` / `customToggles[].sfx` with `{startup, idle, end}` loops; engine `L` (`An`-adjacent audio class) plays pitch-randomized one-shots, honors on/off delays via callbacks (`syncCustomAudioStart`, 7760–7780), master volume slider + mute with emoji states (7680–7686), and preloads on model load (7930–7936).

## 9. Idle behavior

When no live tracking (1.5 s packet timeout, doc 07), `computeIdleFallback(dt, pointerX, pointerY, cursorGazeOn, speechActive)` (1313) synthesizes gaze/head motion; with cursor-gaze enabled the head follows the pointer (`Te*.55`, `Ze*.36`, 9000–9003); otherwise slow Lissajous drift. Breathing continues via `physics.breathingEnabled` (default on, persisted, 8100–8110).