# 04 — Avatar Representation

> Reconciled against `audit/`: texture colorSpace corrected (AUD-M2 — part textures are **NoColorSpace**, not sRGB), base texture filtering corrected (AUD-L2 — `It` = **LinearFilter**), blending factors decoded exactly, `baseOpacity`/`cameraPresets` added, all renderer citations past 7300 re-anchored.

Avatar = a declarative **manifest** (JSON) + N **part textures** (PNG) + optional **angle rig** (JSON) + optional **mouth sprite sheet**. Everything is consumed by the renderer bundle (`work/beautified/index.beauty.js` line refs).

## 1. Manifest schema (Verified from shipped data + code)

Built-in model: `resources/extracted/dist/assets/models/queri_lilibit/manifest.json` (13,823 B). Top-level keys actually present: `id, name, subtitle, accentColor, canvasWidth, canvasHeight, neckPivot, mouthAnchor, faceTiltRad, hasGlasses, customToggles, layers (39 entries), scenePlanes (5 entries)`.

Additional keys recognized by code but absent from the built-in manifest (recovered from renderer + main-process sanitizers):
`defaultScene` ("transparent" honored at index.beauty.js:7821, re-anchored), `worldHeight` (default 2.55, index.beauty.js:4547), `angleRig` (inline rig object) / `angleRigFile` (external JSON, sanitized on import by `sanitizeAngleRigObject`, main.cjs:434, 497, 1319), `mouthSprites` (normalized by `Uo()` at 2398; resolved through the model's `fileUrls` map with `parts/` fallback at ~7795–7805), `standardToggleSfx`, `hasGlasses` (suppresses the glasses toggle, ~7823), `customToggles[]` (id/label/icon/hotkey/style∈{mad,pink,blue,purple,cyan,gold}/exclusiveGroup/trigger/sfx/onDelaySec/onDurationSec/offDelaySec/offDurationSec, builder `Ki()` 7763–7800), and **`cameraPresets`** (per-model camera preset overrides — added during reconciliation, audit AUD-L13; preset accessor `js(n)` 7644–7646 merges model presets over the built-in table `ii`).

### 1.1 Layer entry

```json
{ "id": "fairy_wings_left", "file": "fairy_wings_left.png", "group": "body",
  "zOrder": 1, "cx": 0.278646, "cy": 0.531641, "w": 0.423958, "h": 0.382031,
  "pivotX": 0.9238, "pivotY": 0.4806, "segX": 16, "segY": 16, "opacity": 1.0 }
```

- `cx, cy, w, h` — center + size in **normalized canvas units** (canvas is 960×1280, so 1 unit = 0.96 px horizontally… precisely: normalized by canvasWidth/canvasHeight respectively; e.g. `back_hair` w=0.6625 → 636 px).
- `pivotX, pivotY` — pivot within the part, normalized 0..1.
- `segX, segY` — mesh subdivision; defaults 16/20 when absent (class `ji` constructor, index.beauty.js:242).
- `baseOpacity` — per-layer base opacity (`baseOpacity ?? 1`, 242; added during reconciliation, audit AUD-L14 — the field exists in the layer schema and is consumed at construction, though the built-in manifest does not set it).
- `group` — `"body"` | `"head"` (attaches layer to bodyGroup vs headGroup).
- `zOrder` — stacking; the renderer derives `baseRenderOrder = renderOrder ?? 0` and `baseZOrder = (renderOrder ?? 10) - 10` (255–256) and `baseZ = zDepth`.
- Known layer ids include a 48-name semantic vocabulary (`Bn` set, index.beauty.js:4446): fairy_wings_left/right, cape_back, coat_back, cat_tail, back_hair, pigtail_left/right, neck, torso_skirt, capelet(+_back), collar_front/back, necktie_ribbon, potion_pouch, arm/forearm/upper_arm L+R, pauldron L/R, rifle_with_hands, leg L/R, face_base, honey_face_overlay, nose_dot, pointed/bunny/cat_ear L/R, horn L/R, hair_ribbon_bow, bandana_eyepatch/tails, beard, glasses_frame, glasses_lens_glint, side_lock L/R, front_bangs, ahoge, hat_beret, hat. Eye-specific ids used by the rig: `eye_sclera_left/right, iris_left/right, catchlight_left/right, cheek_blush` (4636, 4708).

### 1.2 Anchors

- `neckPivot: [0.48854, 0.49375]`, `mouthAnchor: [0.47083, 0.44922]` — normalized canvas coords for head-body hinge and mouth placement.
- `faceTiltRad: 0.14835` (≈8.5°) — static face tilt applied to head group.

### 1.3 scenePlanes

Five parallax quads (`bg_01_sky_horizon` … `bg_05_fg_botanicals`) each with `z` (−5.0 … −0.55), `opaque` flag, `swayAmp` (0, 0, 0, 0.016, 0.024). Duplicated as hardcoded fallback `Dn` in the bundle (index.beauty.js:7329, re-anchored). Textures live at `dist/assets/scene/`.

## 2. Layer mesh construction (class `ji`, index.beauty.js:213–403)

For each layer: `PlaneGeometry(width, height, segX, segY)` where width/height are world units derived from canvas-normalized `w,h`; geometry is **translated by −pivot offset**: `tx = (pivotX-0.5)*width`, `ty = (pivotY-0.5)*height`, `geometry.translate(-tx, -ty, 0)` (246). Original positions and UVs are cached as `basePositions`/`uvs` Float32Arrays for CPU deformation.

Material: custom `ShaderMaterial` with vertex shader `Oa` (index.beauty.js:78) and fragment `Pa` (89); `transparent: true, depthWrite: false, depthTest: true` (249–255). **Blending (decoded exactly during reconciliation, vendor constant table `three.beauty.js:12826–12841`):** `blendEquation/blendEquationAlpha = 100 (FUNC_ADD)`, `blendSrc = 204 (SRC_ALPHA)`, `blendDst = 205 (ONE_MINUS_SRC_ALPHA)`, `blendSrcAlpha = 201 (ONE)`, `blendDstAlpha = 205 (ONE_MINUS_SRC_ALPHA)` (257–262) — i.e. **straight (non-premultiplied) src-over for color** and a **standard alpha-over alpha accumulation**; the earlier "premultiplied-style blending" note was wrong. Texture setup (242, corrected — audit AUD-M2/L2): `texture.colorSpace = fs`, where `fs` decodes to **`""` (three.js NoColorSpace)** — part textures are treated as raw data, *not* sRGB-decoded; `minFilter = wi` (1008 LinearMipmapLinear), `magFilter = It` (**1006 LinearFilter** — not nearest), mipmaps on, anisotropy default 4, wrap `ls` (ClampToEdge). Backdrop textures instead use `Do` = `"srgb"` (6325) and the renderer's `outputColorSpace = "srgb"` (7465).

Uniform surface (282–336): `uMap, uSheetRect (sprite-sheet sub-rect), uOpacity, uTint, uUseMultiView/uMvAtlas/uMvGrid(5,3 default)/uMvCell0/uMvCell1/uMvWeights/uMvPad(.003), uUseMask/uMaskMap/uMaskCenter/uMaskSize/uMaskAngle/uMaskSkewX/uMaskArchY/uMaskLowerLift/uMaskFeather(.14)/uMaskClipInvert, uRimColor/uRimDir, uWireOverlay, uAlphaCut`.

Key methods (line anchors re-verified):
- `setOpacity(v)` (342–344) — clamps 0..1, hides mesh below 0.004.
- `setSpriteSheetFrame(frame, cols, rows)` (345–357) — computes `uSheetRect` with 0.2%-of-cell inset padding to avoid bleeding.
- `setWireframeVisible` (360–362) — adds child wireframe mesh (renderOrder +1000) and sets `uWireOverlay`.
- `setMask(maskTex, feather = .14)` (363–365) + `updateMaskBounds(cx, cy, w, h, angle, skewX, archY, lowerLift)` (366–368) — **texture-driven mask**: the shape itself comes from `uMaskMap` (a mask texture sampled in the fragment); `uMaskCenter/Size/Angle/SkewX/ArchY/LowerLift` are placement/shape-deform parameters, not an independent analytic "ellipse/barn-door" SDF (wording corrected during reconciliation). Used so overlays (blush, eye parts) track deformed geometry (bounds feed at ~4895).
- `setRimLight(...)` (369–371).
- `setMultiViewAtlas(tex, cols, rows, padU, padV)` (372–375) / `updateMultiViewBlend(cell0, cell1, weights)` (376–378) — **yaw/pitch keyframe atlas blending in-shader**. Atlas texture filtering (372, corrected — audit AUD-L2): `minFilter = magFilter = It` = **LinearFilter (1006), no mipmaps**, colorSpace `""` — the earlier "minFilter nearest" claim was wrong (the vendor minifier makes constant identity hard to read by eye; decoded against `three.beauty.js` export table 15057 and GL factor table 12820–12841).
- `computeDeformedWorldBounds(out)` (379–397) — CPU AABB over current (deformed) positions transformed by matrixWorld; scale from matrix column norms; `angle = atan2(m[1], m[0])`.
- `deform(fn)` (400+) — per-vertex callback against `basePositions`, writes into position attribute (needsUpdate).

## 3. Angle rig (class `Ao`, index.beauty.js:770–1121)

External JSON (`.angleRigFile`, `version >= 1`, keys `layers/eyes/mouth` required, 4740) or inline `angleRig`. Structure: `yawKeys[]`, `pitchKeys[]` grids (atlas dims default `atlasCols = yawKeys.length`, `atlasRows = pitchKeys.length`, pad .003, 4767), and per-part channel keyframes.

Channel evaluation `evalCh(channel, t, s)` (1041) interpolates scalar tracks; per-part record fields (1048): `dx, dy, sx, sy, rot, op (clamped 0..1)`, optional `zOrd`, tint (`tintR/G/B`), rim light (`rimR/G/B, rimStr, rimDx, rimDy`), nose points (`nosePts[8]` via `nosePtsCh`), and per-vertex lattice tracks `lx[a], ly[a]` (1051).

Eye records (1060–1067) add: `skewX, archY, irisDx/irisDy/irisSx/irisSy (min .25), lashDx/lashDy/lashSx/lashSy, browDx/browDy/browSx/browSy/browRot/browOp` and optional lattices `scleraLxCh/scleraLyCh`, `lashLxCh/…`, `irisLxCh/…`, `browLxCh/…`. Mouth records (1119): `dx, dy, sx (≥.25), sy, rot, yawSkew, formBias`.

`setLatticePoint` (1094) mutates rig lattice control points (used by QA hook and potential editor flows). `qi(h,e,t)` (630) performs the yaw/pitch key interpolation; `evaluateEye("left"|"right", yaw, pitch)`, `evaluateMouth`, `evaluateLayer("cheek_blush", …)` are called each frame from `Ln.update` (4904–4908). When an angle rig exists, procedural eye/mouth layer offsets are suppressed (`Ae = Y || this.angleRig ? 0 : p*.026`, 4867) and parts may switch to **multi-view atlas** textures when `atlasFile` is present (4755–4767).

## 4. Mouth representation — three coexisting mechanisms

1. **Procedural GLSL mouth** (class `ja`, 2240; fragment `qa` 1865–2230): SDF-drawn mouth with vowel targets uVisemeA/E/I/O/U ("A=wide open arch, E=wide trapezoid, I=wide teeth grin, O=tall oval, U=tiny pursed circle", 2029 comment), tongue, teeth, lip-line curvature via `evalLipCurves` evaluated at t, t±eps for asymmetry (2078–2080), params `uOpen, uJaw, uForm, uFunnel, uPucker, uShrug, uMouthX (−1..1 smirk), uTongue, uCatSmile, uNosePts01/23, uWireOverlay` (1870–1880). Uniform sync at 2373–2374.
2. **Sprite-sheet mouth** (class `Za`, 2565): per-vowel sprite sets from `mouthSprites` manifest key, resolved through the model's `fileUrls` map with `parts/` fallback (7896–7906).
3. **Live opacity mixing**: `getMouthState()` QA hook (8877) reports `hasSpriteMouth`, `loadedKeys`, `spriteState`, `proceduralOpacity` (uOpacity of `liveMouth`), `proceduralVisible` — sprite and procedural mouths coexist with opacity blending.

Viseme→param mapping for manual viseme buttons (Verified, `Oi` helper, index.beauty.js:8110–8136, re-anchored — earlier citation 8298–8320 was stale): each vowel sets one-hot viseme weights plus derived `mouthOpen = T[v]*F` with table `T = {closed:0, A:.85, E:.58, I:.34, O:.68, U:.32}`, `jawOpen = 0.94*mouthOpen`, `mouthFunnel = W[v]*F` with `W = {O:.82, U:.25}`, `mouthPucker = {O:.18, U:.88}*F`. Pressing the active vowel again closes it (toggle).

## 5. Model import formats (Verified, doc 03 §1)

- **ZIP bundle** or **folder** via native dialog (Electron), or **`<input webkitdirectory>`** web fallback (index.beauty.js:7904–7960, re-anchored — `de.files` processing 7904, model-id sanitization 7925, `be` map set at 7944).
- Web-fallback limits: ≤300 files, manifest ≤4 MB, layers 3..120, total ≤200 MB, extensions from `Wn`, `..` paths skipped, model id sanitized `[^a-z0-9_-]+ → _`, ≤48 chars; files held as `URL.createObjectURL` blob URLs (`Ei()` revoker defined at 7893; revoked on model switch/removal and at `beforeunload` 8633–8634).
- Electron path additionally: sanitized manifest (`sanitizeManifest`, main.cjs:460), magic-byte + dimension validation of every staged asset (`hasValidMagicBytesAndBounds`, main.cjs:305), staging-copy depth cap, `__MACOSX` skipped, per-file 25 MB / total 200 MB / 300-file caps, angle rig sanitized (main.cjs:1319), install to `userData/models/<id>` via staging dir + atomic rename. *Depth limits clarified during reconciliation (D-5):* the **extractor** rejects entries deeper than 6 path segments; the **bounded-copy/staging walk** caps at ≤4 — two different limits, both real.
- `registry.json` lists built-in models (`queri_lilibit`, accent `#7ec894`); imported models are merged into the picker UI with an "(Imported)" suffix and a Remove button (`jo()` 7675, remove wiring 7900–7903; web-session success message "(Web session)!" at 7948).

## 6. Texture/part facts

39 PNG parts in `queri_lilibit/parts/`, exactly matching the 39 manifest layers (Verified by set-difference of manifest `file` values vs directory listing; an earlier working note claiming 40 parts was a miscount and is corrected here; doc 01 §4 now carries the corrected file list). All parts are RGBA PNGs consumed as **NoColorSpace (raw) textures** under straight-alpha blending (corrected during reconciliation, audit AUD-M2 — earlier note said sRGB); no compressed formats, no Draco/mesh files, no skeletal meshes — deformation is plane-lattice + shader only (Verified by full asset inventory, doc 01).