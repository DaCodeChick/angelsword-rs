# 05 — Rendering Pipeline

> Reconciled against `audit/`: `An`/`Yn` identities corrected (AUD-M1), texture colorSpace/filtering corrected (AUD-M2/L2), blending factors decoded, exploded-view defaults attributed to startup `hi()` (AUD-L9), `cameraPresets` manifest key added (AUD-L13), PBO latency/self-heal documented (AUD-L15), capture path rewritten (AUD-H3/M5).

All citations: `work/beautified/index.beauty.js` (beautified `dist/assets_bundle/index-DvIjVhCJ.js`), three.js r172 from `three-vendor-Nwh9m0gS.js`.

## 1. Scene graph

- One `Scene` (`M`) rendered by one WebGL renderer (`y`); a second **capture camera** `B` (PerspectiveCamera) mirrors the main camera pose each frame before Spout capture (index.beauty.js:9006–9009). The renderer is created with `alpha: true`, `antialias: true`, `stencil: true`, `premultipliedAlpha: true` context attributes (7455–7465 region) and `outputColorSpace = "srgb"` (7465).
- Canvas clear color set to `(0,0,0,0)` every frame before render (9006) so the canvas is transparent over the CSS background; in "street" mode a parallax backdrop managed by **`An` (6294)** becomes visible instead (corrected — audit AUD-M1; earlier note attributed the backdrop to `Yn`, which is the WebAudio engine).
- Character hierarchy: `rootGroup` → `bodyGroup` / `headGroup` (+ face sub-groups); QA hook `getRigTransforms()` (8753) exposes `rootGroup.position`, `headGroup.position`, confirming group names.
- Ambient particle field (`Un`, 7384): 36-point `Points` cloud with a canvas-generated radial-gradient sprite, additive-ish blending, renderOrder −1, drifting update; visible only in street mode when included in capture (9011–9013).

## 2. Backdrop modes (Verified)

`$s(mode)` (index.beauty.js:7660): `mode ∈ {"street","transparent"}`; toggles CSS class `transparent-mode` on the app shell, updates status chip text ("Scene: Cozy Street" / "Scene: Transparent (OBS)"), calls `se(mode==="street")` (scene visibility) and `An.setBackdropMode(mode)`. Manifest `defaultScene: "transparent"` forces transparent on model load (7821). Backdrop quads are the 5 `scenePlanes` (doc 04 §1.3) with `swayAmp` wind sway driven by `An.update(t, windStrength)` (frame-loop call at 8997: `k.update(n*.001, mt.windStrength)`). Backdrop textures are loaded as **sRGB** (`Do` = `"srgb"`, 6325) — unlike the avatar part textures, which are NoColorSpace (doc 04 §2).

## 3. Layer materials & shaders

### 3.1 Base layer shader (class `ji`, doc 04 §2)

Vertex `Oa` (line 78) passes `vUv` and world position; fragment `Pa` (89) samples `uMap` with optional sprite-sheet sub-rect `uSheetRect`, applies `uTint`, `uOpacity`, alpha cut, wireframe overlay debug, rim-light term, and the mask stack (`uMask*`: center/size/angle/skewX/archY/lowerLift/feather .14/clipInvert; the mask **shape** is texture-driven via `uMaskMap`, doc 04 §2). Blending (decoded exactly, doc 04 §2): color `SRC_ALPHA / ONE_MINUS_SRC_ALPHA` (straight src-over), alpha channel `ONE / ONE_MINUS_SRC_ALPHA` (standard alpha-over accumulation). Textures are NoColorSpace raw data (audit AUD-M2).

### 3.2 Multi-view (angle) atlas blending

When a part has an `atlasFile` and the rig reports `atlasCols/atlasRows` (defaults to yawKeys/pitchKeys length, pad .003), `setMultiViewAtlas` (index.beauty.js:372) enables `uUseMultiView`; per frame `updateMultiViewBlend(cell0, cell1, w0, w1)` (376) interpolates neighboring yaw×pitch cells in-shader (`uMvCell0/uMvCell1/uMvWeights`), i.e. bilinear keyframe blending across a 2-D view grid. Atlas filtering is `minFilter = magFilter =` **LinearFilter (1006), no mipmaps** (372; corrected during reconciliation, audit AUD-L2 — the earlier "nearest" claim was a constant-decoding error).

### 3.3 Procedural mouth shader (class `ja`)

Fragment `qa` (1865–2230) is a full SDF mouth renderer: signed-distance lip curves evaluated by `evalLipCurves(...)` at three samples (`t`, `t−eps`, `t+eps`, 2078–2080) to derive per-side curvature; vowel target blending normalized so partial weights open smoothly (1978, 2022 comment); features: teeth (visible mainly for I/E), tongue (uTongue/blep ellipse test at 2196), lip line, mouth-corner asymmetry via `uMouthX` (2142, 2196), cat-smile, funnel/pucker shaping, nose-anchored geometry (`uNosePts01/23`). The mouth mesh is positioned at the manifest `mouthAnchor` and parented to the head group.

### 3.4 Sprite-sheet mouth (class `Za`)

Uses `ji.setSpriteSheetFrame` (0.2% cell inset, index.beauty.js:345–357) to display per-vowel sprites; state reported via the `getMouthState` QA hook (8877).

## 4. Camera system (Verified)

Preset table `ii` (index.beauty.js:7361–7381, re-anchored):

| preset | pos | target | fov |
|---|---|---|---|
| stage | (0, 0.09, 3.82) | (0, 0.09, 0) | 42 |
| vtuber | (0, 0.29, 2.48) | (0, 0.29, 0) | 40 |
| closeup | (0, 0.4, 1.15) | (0, 0.4, 0) | 38 |
| exploded | (2.25, 0.35, 2.75) | (0, 0.06, 0) | 44 |

A manifest may override/extend presets via the **`cameraPresets`** key; accessor `js(n)` (7644–7646) resolves model presets over this table (added during reconciliation, audit AUD-L13).

- User zoom `ge` multiplies only the preset's z: `X.z = preset.pos[2] * ge`, clamped `ge ∈ [0.22, 2.6]` (wheel handler 8567–8578; QA hook `setCameraZoom` re-clamps identically, 8692).
- Pointer-look (toggle `G`, cursor gaze): target offsets from pointer deltas; when off, slow automatic Lissajous sway (frame loop 8992–8999).
- Smoothing: all camera/chase targets lerp with `k = 1 - exp(-dt*7.5)` (8998–8999); stage mode adds parallax x-offset from walk + pointer.
- **Exploded view**: *corrected during reconciliation (audit AUD-L9)* — the exploded-view defaults `fe=.74, le=1.42, xe=3.55` are set at **startup by `hi(preset)`** (7649–7656) whenever the `exploded` preset is selected (and on preset clicks); `setExplodedMode` (`Ln.setExplodedMode`, 4795) sets the rig explode target + wireframe visibility only. Camera position derives from spherical coords around target `Z` via `Bi()` (7657); left-drag orbits in exploded mode (`fe -= dx*.008; le = clamp(.35, 2.6)` — pointermove handler 8533–8545); wheel changes radius `xe = clamp(1.1, 8.5)` exponentially (8574); middle double-click within 360 ms resets position and snaps `ge = 1` (8555–8558).
- Pointer picking uses a Raycaster against a z=0 Plane (`Ca/ds/Ra` = Raycaster/Vector2/Plane; `uo()`, ~8510–8513); middle-drag moves the character with clamps `x ∈ [−5.5, 5.5]`, `y ∈ [−3.5, 3.5]`; `userRotateZ` rotation via wheel-while-dragging (8571).

## 5. Spout capture path (summary; full protocol in doc 09)

`En.captureAndSend(renderer, scene, cam, onHideScene, onRestore)` (6553–6585), rewritten during reconciliation (audit AUD-H3/M5/L15):
1. **Gates** (6554–6559): inactive → skip; `ipcInFlight && now−ipcSentTs < 250 ms` → skip (stale bypass: an in-flight frame older than 250 ms does *not* block, so a lost ack cannot wedge the pipeline); frame-rate cap `now−lastSendTs ≥ (1000/max(15,targetFps))·0.92` with `targetFps = 60` (6442) → ≈16.7 ms nominal.
2. **Two-target render** (6560–6566): renders into `rtPremul` with clear color `(0,0,0, includeScene ? 1 : 0)`; when `includeScene` is off and `rtStraight` exists, a second blit pass renders the blit-quad scene through a shader (`Tn`) that **un-premultiplies** each texel (`straightRgb = clamp(rgb/a, 0, 1)`) into `rtStraight`. Selection: `rt = includeScene ? rtPremul : rtStraight ?? rtPremul` (6565) — so **scene-inclusive captures leave the framebuffer premultiplied (alpha≈1 where scene draws), character-only captures are true straight alpha**.
3. **Readback** (6567–6583): WebGL2 double-buffered **PBO path** — `readPixels` into `pbo[f]`, `getBufferSubData` from the *previous* frame's `pbo[y]` (**one-frame latency**, intentional overlap); self-heal: if 15 consecutive retrievals are all-zero, `pboBroken` latches, PBOs are deleted, and the manager permanently falls back to synchronous `readRenderTargetPixels(r, …)` (6573–6577); compat mode also forces the sync path. 7×7 `hasVisiblePixels` sampling gates the zero-check.
4. **Send**: `window.cutelab.sendSpoutFrame(width, height, true /*invert*/, pixelBuf)` (6578, 6581 — invert hardcoded `!0` at both call sites) with `ipcInFlight = true`; ack via `onSpoutAck` → `onFrameAck()` (8428) clears the flag; **main also acks frames it drops** (doc 09 §5), so "latest-wins" is not the operative policy — the policy is *drop-new-while-busy with ack-on-drop*.
5. Scene/particles toggled off around capture unless `includeScene` checked (checkbox handler 8495; capture-time visibility swap in the frame loop 9010–9014). Capture resolution changes (`g.resize`) mutate the **capture camera aspect only** (8496–8498) — see doc 12 #6.
- **Compat mode** (`setCompatMode`, persisted `as_cutielab_spout_compat`) also flips main-process `setSpoutCpuShare(true)` (8476–8484).
- Output: RGBA8; the *character-only* path is straight alpha (matches the OBS "Straight Alpha" instruction in the status text); the *scene-inclusive* path is an opaque premultiplied composite (alpha≈1). `invert=true` matches the bottom-up row order `glReadPixels` produces (doc 09 §2).

## 6. Performance & resource management (renderer side)

- Textures: avatar parts NoColorSpace, mipmaps (min 1008), anisotropy 4; multi-view atlases: LinearFilter, no mipmaps (doc 04 §2); backdrop sRGB.
- Disposal: `Ln.dispose()` disposes angle rig + animeFx (5802); `beforeunload` (8633–8634) disposes capture manager (`g.dispose(y)`), backdrop (`k.dispose()`), particles, character, and revokes blob URLs.
- `getMemoryInfo()` (8906–8919) exposes `renderer.info` (geometries/textures/programs/calls/triangles) and `performance.memory` heap — indicating GPU-memory regression checks in QA.
- Pause support: `setPaused` freezes simulation but keeps rAF alive (8966–8971).