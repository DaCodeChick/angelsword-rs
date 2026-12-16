# 05 — Rendering Pipeline

All citations: `work/beautified/index.beauty.js` (beautified `dist/assets_bundle/index-DvIjVhCJ.js`), three.js r172 from `three-vendor-Nwh9m0gS.js`.

## 1. Scene graph

- One `Scene` (`M`) rendered by one WebGL renderer (`y`); a second **capture camera** `B` (PerspectiveCamera) mirrors the main camera pose each frame before Spout capture (index.beauty.js:9005–9008).
- Renderer created with alpha (clear color set to `(0,0,0,0)` every frame before render, 9004) so the canvas is transparent over the CSS background; in "street" mode a parallax backdrop (`Yn` scene manager, class at 6600) becomes visible instead.
- Character hierarchy: `rootGroup` → `bodyGroup` / `headGroup` (+ face sub-groups); QA hook `getRigTransforms()` exposes `rootGroup.position`, `headGroup.position` (8757–8764), confirming group names.
- Ambient particle field (`Un`, 7463): 36-point `Points` cloud with a canvas-generated radial-gradient sprite, additive-ish blending, renderOrder −1, drifting update; visible only in street mode when included in capture (9011–9013).

## 2. Backdrop modes (Verified)

`$s(mode)` (index.beauty.js:7658–7665): `mode ∈ {"street","transparent"}`; toggles CSS class `transparent-mode` on the app shell, updates status chip text ("Scene: Cozy Street" / "Scene: Transparent (OBS)"), calls `se(mode==="street")` (scene visibility) and `Yn.setBackdropMode(mode)`. Manifest `defaultScene: "transparent"` forces transparent on model load (7917). Backdrop quads are the 5 `scenePlanes` (doc 04 §1.3) with `swayAmp` wind sway driven by `Yn.update(t, windStrength)` (9000 area call at 8998: `k.update(n*.001, mt.windStrength)`).

## 3. Layer materials & shaders

### 3.1 Base layer shader (class `ji`, doc 04 §2)

Vertex `Oa` (line 78) passes `vUv` and world position; fragment `Pa` (89) samples `uMap` with optional sprite-sheet sub-rect `uSheetRect`, applies `uTint`, `uOpacity`, alpha cut, wireframe overlay debug, rim-light term, and the mask stack (`uMask*`: center/size/angle/skewX/archY/lowerLift/feather .14/clipInvert). Blending uses explicit non-premultiplied factors with a separate alpha equation.

### 3.2 Multi-view (angle) atlas blending

When a part has an `atlasFile` and the rig reports `atlasCols/atlasRows` (defaults to yawKeys/pitchKeys length, pad .003), `setMultiViewAtlas` (index.beauty.js:387) enables `uUseMultiView`; per frame `updateMultiViewBlend(cell0, cell1, w0, w1)` interpolates **four** neighboring yaw×pitch cells in-shader (`uMvCell0/uMvCell1/uMvWeights`), i.e. bilinear keyframe blending across a 2-D view grid. Min filter is nearest to keep cells crisp (388).

### 3.3 Procedural mouth shader (class `ja`)

Fragment `qa` (1865–2230) is a full SDF mouth renderer: signed-distance lip curves evaluated by `evalLipCurves(...)` at three samples (`t`, `t−eps`, `t+eps`, 2078–2080) to derive per-side curvature; vowel target blending normalized so partial weights open smoothly (1978, 2022 comment); features: teeth (visible mainly for I/E), tongue (uTongue/blep ellipse test at 2196), lip line, mouth-corner asymmetry via `uMouthX` (2142, 2196), cat-smile, funnel/pucker shaping, nose-anchored geometry (`uNosePts01/23`). The mouth mesh is positioned at the manifest `mouthAnchor` and parented to the head group.

### 3.4 Sprite-sheet mouth (class `Za`)

Uses `ji.setSpriteSheetFrame` (0.2% cell inset, index.beauty.js:360–373) to display per-vowel sprites; state reported via `getActiveState()/getLoadedKeys()`.

## 4. Camera system (Verified)

Preset table `ii` (index.beauty.js:7444–7461):

| preset | pos | target | fov |
|---|---|---|---|
| stage | (0, 0.09, 3.82) | (0, 0.09, 0) | 42 |
| vtuber | (0, 0.29, 2.48) | (0, 0.29, 0) | 40 |
| closeup | (0, 0.4, 1.15) | (0, 0.4, 0) | 38 |
| exploded | (2.25, 0.35, 2.75) | (0, 0.06, 0) | 44 |

- User zoom `ge` multiplies only the preset's z: `X.z = preset.pos[2] * ge`, clamped `ge ∈ [0.22, 2.6]` (8583–8590, wheel handler 8454–8465).
- Pointer-look (toggle `G`, cursor gaze): target offsets `Te*.55` yaw, `Ze*.36` pitch, plus `Te*.22` character Z-rotation; when off, slow automatic sway: yaw `sin(t*7e-4)*.14`, pitch `cos(t*5e-4)*.08`, rot `sin(t*9e-4)*.06` (9000–9003).
- Smoothing: all camera/chase targets lerp with `k = 1 - exp(-dt*7.5)` (8999); stage mode adds parallax x-offset from walk + pointer (9009–9014 region).
- **Exploded view**: `setExplodedMode(true)` sets zoom/polar/azimuth defaults (`fe=.74, le=1.42, xe=3.55`), camera position from spherical coords around target `Z` (`Bi()`, 7655–7657); left-drag orbits (`fe -= dx*.008; le ∈ [0.35, 2.6]`, 8432–8437); wheel changes radius `xe ∈ [1.1, 8.5]` exponentially (8458).
- Pointer picking uses a Raycaster against a z=0 Plane (`Ca/ds/Ra` = Raycaster/Vector2/Plane; `uo()`, 8412–8416). Middle-drag moves the character with clamps `x ∈ [−5.5, 5.5]`, `y ∈ [−3.5, 3.5]` (8424–8429); quick double-middle-click (window < 360 ms, drag < 5 px) resets position and snaps zoom (`ge = 1`, 8440–8448).

## 5. Spout capture path (summary; full protocol in doc 09)

`En.captureAndSend(renderer, scene, cam, onHideScene, onRestore)` (6553):
1. Resizes internal render target/pixel buffer if needed (`resize(y, w, h)` from UI resolution dropdown; aspect synced at 8623–8627).
2. Renders scene with capture camera into target; reads pixels via WebGL2 async PBO path (`this.pbos`, `readRenderTargetPixels` at 6575) or synchronous fallback (6581).
3. Sends `window.cutelab.sendSpoutFrame(width, height, true /*invert*/, pixelBuf)` guarded by `ipcInFlight` — frames are **dropped (latest-wins)** while an IPC write is outstanding; ack via `onSpoutAck` → `onFrameAck()` (8388).
4. Scene/particles toggled off around capture unless `includeScene` checked (checkbox `At`, 8620; capture-time visibility swap 9009–9015).
- **Compat mode** (`setCompatMode`, persisted `as_cutielab_spout_compat`) also flips main-process `setSpoutCpuShare(true)` (8390–8396).
- Output is straight (non-premultiplied) RGBA8 with `invert=true` (matches Spout/OBS "Straight Alpha" instructions shown in the status text, 8333–8341).

## 6. Performance & resource management (renderer side)

- Textures: sRGB, mipmaps, anisotropy 4 default; multi-view atlases: nearest/min, no mipmaps (doc 04 §2).
- Disposal: `Ln.dispose()` disposes angle rig + animeFx (5802); `beforeunload` disposes capture manager, scene manager, particles, character, and revokes blob URLs (8631–8637).
- `getMemoryInfo()` exposes `renderer.info` (geometries/textures/programs/calls/triangles) and `performance.memory` heap (8917–8931) — indicating GPU-memory regression checks in QA.
- Pause support: `setPaused` freezes simulation but keeps rAF alive (8960–8964).