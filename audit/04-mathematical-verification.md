# 04 — Mathematical and Binary-Format Verification Records

All renderer references: `work/beautified/index.beauty.js` (committed). Vendor constant decoding
uses the export table of `three.beauty.js:15057–15058` mapped against three.js r172 semantics and
the WebGLState factor table at `three.beauty.js:12820–12841`.

## 1. Three.js constant decoding (used to falsify color-space/filter claims)

Vendor export aliases used by the bundle decode as:

| Bundle import | Vendor local | Value | Meaning |
|---|---|---|---|
| `N as fs` | `dh` | `""` | **NoColorSpace** |
| `k as Do` | `Rt` | `"srgb"` | SRGBColorSpace |
| `L as wi` | `ch` | 1008 | LinearMipmapLinearFilter |
| `a as It` | `lh` | 1006 | **LinearFilter** (not Nearest) |
| `C as ls` | `oh` | 1001 | ClampToEdgeWrapping |
| `f as ki` | `nh` | 5 | CustomBlending |
| `A as ks` | `ih` | 100 | AddEquation → GL_FUNC_ADD |
| `e as xi` | `sh` | 204 | factor table → GL_SRC_ALPHA |
| `O as xs` | `ah` | 205 | factor table → GL_ONE_MINUS_SRC_ALPHA |
| `d as Si` | `rh` | 201 | factor table → GL_ONE |
| `D as Fi` | `eh` | 2 | DoubleSide |

Consequences: part textures are uploaded/sampled with **no sRGB decode** (`colorSpace = ""`);
only backdrop planes use `"srgb"` (7325–7329); renderer `outputColorSpace = "srgb"` (7466).
Docs 04 §2/§6 ("sRGB color space (fs)") are incorrect (AUD-M2); "minFilter nearest It" is
incorrect (AUD-L2).

## 2. Layer blending (recovered exactly)

Material (ji, 268–286): `transparent:true, depthWrite:false, depthTest:true, side:DoubleSide,
blending:CustomBlending, blendEquation:FUNC_ADD, blendSrc:SRC_ALPHA, blendDst:ONE_MINUS_SRC_ALPHA,
blendSrcAlpha:ONE, blendDstAlpha:ONE_MINUS_SRC_ALPHA`.

With fragment output `vec4(col, alpha)` (straight alpha, 204), the per-fragment contribution is:

```
Cdst' = SrcAlpha·Csrc + (1 − SrcAlpha)·Cdst        (premultiplied-style RGB accumulation)
Adst' = 1·Asrc  + (1 − SrcAlpha)·Adst              (coverage accumulation; exact at Asrc=0)
```

This matches the shader comment at 201–202. The canvas is created with
`premultipliedAlpha: true` (7461). Doc 05 §3.1's "explicit non-premultiplied factors" is loose:
the *source* is straight alpha, but the accumulation is premultiplied.

## 3. Base-layer fragment shader `Pa` (89–207) — mask stack recovered

Multi-view atlas morph (uUseMultiView): bilinear over 4 cells (cell0/cell1 corners × weights wx,wy),
each cell sampled inside its padded sub-rect
(`innerMin = cell·cellSize + uMvPad`, `innerMax = (cell+1)·cellSize − uMvPad`), blended in
**premultiplied** space (`s.rgb*s.a`), then un-premultiplied: `tex = pm.rgb / max(pm.a, 1e-4)`.
Per-cell taps gated at weight > 0.0005. (Docs describe the 4-cell bilinear blend ✓; premultiplied
intermediate undocumented but behavior-preserving.)

Sprite-sheet path: `texture2D(uMap, vUv·uSheetRect.zw + uSheetRect.xy)`; sheet rect computed with
inset `0.002` of cell width/height (345–357) — "0.2% inset" ✓.

Alpha: `alpha = tex.a · uOpacity`; discard if `alpha < max(0.004, uAlphaCut)` (185).

World-space mask (uUseMask, 158–183), with `rel = vWorldPos.xy − uMaskCenter`:

```
rotRel  = R(−uMaskAngle)·rel
maskUv  = rotRel / max(uMaskSize, 1e-4) + 0.5
skew:   maskUv.x −= (maskUv.y − 0.5)·uMaskSkewX·(size.y/size.x)
arch:   maskUv.y −= uMaskArchY·(sin(π·clamp(maskUv.x,0,1)) − 0.35)
lift:   lift = uMaskLowerLift·sin(π·clamp(maskUv.x,0,1));
        maskUv.y = (maskUv.y − lift) / max(1 − lift, 0.25)
outside [0,1]² → discard unless uMaskClipInvert
inside:   m = smoothstep(0.08, 0.08 + uMaskFeather, texture2D(uMaskMap, maskUv).a)
          alpha *= uMaskClipInvert ? (1 − m) : m
```

Default `uMaskFeather = 0.14` ✓. Doc 04's "elliptical/barn-door mask" phrasing is imprecise: the
mask is a **texture-driven** alpha clip in world space with rotation/skew/arch/lower-lift warps.

Rim light (187–194): `edgeBand = smoothstep(0.76,0.92,r)·(1−smoothstep(0.97,1.02,r))·dirDot^2.8·smoothstep(0.45,0.90,tex.a)`;
`col = mix(col, uRimColor.rgb, clamp(edgeBand·uRimColor.a·0.78, 0, 0.48))` where r = radial UV
distance, dirDot = dot of normalized radial and rim directions. Wireframe overlay: mix toward
(0.42,0.92,0.72) by 0.14.

## 4. Spring physics (class `$e`, 3172–3186) — recovered exactly

```
constructor(stiffness = 120, damping = 12, maxAbs = 2.2)
step(target, dt, force = 0):
    h    = min(dt, 0.033)                          # timestep clamp
    a    = (target − value)·stiffness − velocity·damping + force
    velocity += a·h                                # semi-implicit (symplectic) Euler
    value    += velocity·h
    if |value| > maxAbs: value = ±maxAbs; velocity *= −0.22    # hard stop w/ bounce
kick(impulse): velocity += impulse                 # impulse = Δvelocity directly
```

**The third constructor parameter is `maxAbs` (amplitude clamp), not "mass/scale"** (doc 06 §1 is
incorrect — AUD-H2). There is no mass term; stiffness/damping are per-unit-mass accelerations.
Example test vector: `$e(86, 6.2, 2.1)`, step(0, 0.016, 0) from rest → a=0, unchanged;
kick(4.4) then step(0, 0.016): v=4.4 → a = −4.4·6.2 = −27.28 → v=3.9635, x=0.0634 (first step).

Physics system `tn` (3187–3346): 33 spring instances (list at 3189–3221). Wind signal
`se = sin(t·0.92)·0.14 + sin(t·2.05+1.1)·0.065 + gustTarget`, gust scheduler
`gustTimer = 3.6 + U(0,1)·4.2`, `gustTarget = (U(0,1) − 0.35)·0.65`, decay `×exp(−h·0.85)`;
autonomous ear twitch `4.8 + U(0,1)·5.8` s kicking one ear by +4.2. All spring targets combine
head/walk/gaze/eye-rate feedthrough terms with head angular velocities computed as finite
differences `(x − prev)/h` (3255–3262). Blink-velocity kicks: `eyeOpen > 0.72 && rate > 3.5` →
`lashBnc.kick(min(3.5, rate·0.28))`, `clJigY.kick(min(2.8, rate·0.22))` (3263) — undocumented.
Outputs clamped by `is(x, cap)` (clamp) with per-channel caps (e.g. pigtail 1.85, ahogeX 2.1,
backHairTipX 2). Doc 06 §2 formulas confirmed exactly; doc 14's "~20 channels" understates (33).

## 5. Camera system (verified values)

Presets (7361–7381): stage (0,0.09,3.82)/fov42; vtuber (0,0.29,2.48)/fov40; closeup
(0,0.4,1.15)/fov38; exploded (2.25,0.35,2.75)→(0,0.06,0)/fov44 — matches doc 05 table exactly.
Zoom `ge ∈ [0.22, 2.6]` (8576, 8692); exploded orbit defaults `fe=0.74, le=1.42, xe=3.55` set in
`hi("exploded")` (7654), spherical placement `Bi()` (7657–7659):
`X = Z + xe·(sin(le)sin(fe), cos(le), sin(le)cos(fe))`. Smoothing `k = 1 − exp(−dt·7.5)`.
Pointer-look/auto-sway coefficients exact as documented. Manifest key `cameraPresets` can override
any preset per model (`js(n)`, 7645) — undocumented (AUD-L13).

## 6. Procedural mouth shader `qa` (1865–2230)

Docs provide an accurate **descriptive** summary; no equations are documented anywhere in the
corpus. Structural verification: uniforms uOpen/uJaw/uForm/uFunnel/uPucker/uShrug/uMouthX(−1..1)/
uTongue/uCatSmile/uNosePts01/23/uWireOverlay present (1870–1880 with the cited vowel comments);
`evalLipCurves` evaluated at `t`, `t−eps`, `t+eps` (2078–2080) for per-side asymmetry; vowel
targets blended with per-vowel height weights, e.g. `vDnH = wA·0.565 + wE·0.365 + wI·0.195 +
wO·0.455 + wU·0.185` (2032); comment at 2029 matches doc quote verbatim. Full SDF recovery was
not attempted by the research and is not attempted here beyond structure; the absence is an
inherent, declared-scope documentation limitation rather than an error (docs never claim the SDF
equations). The audit records that "Complete (shaders…)" status in doc 00 overstates equation-level
coverage for this shader.

## 7. Microphone FFT viseme classifier `Go(bands…, level)` (7123–7175) — complete recovery

Inputs: band energies `a(f0,f1)` = mean of AnalyserNode bytes over [f0,f1] Hz / 255, bands
(200,500), (500,1050), (1050,1950), (1950,3600), (3600,7200) → `h,c,r,w,f`… precisely
`h=a(200,500), c=a(500,1050), r=a(1050,1950), w=a(1950,3600), f=a(3600,7200)`, level `l`.

```
l < 0.05 → all zero, dominant "closed"
den = h+c+r+w+1e-5
m = h/den;  cc = c/den;  rr = r/den;  ww = w/den        # top-4 band ratios
ff = f/(den + f)                                        # 5th-band ratio (doc omits)
A' = max(0, m·1.48 − rr·0.72 − ww·1.05 − cc·0.18)·(1.15 − 0.35·l)
E' = max(0, m·0.58 + cc·1.24 − ww·1.15 − rr·0.20)·(0.72 + 0.38·l)
I' = max(0, cc·0.88 + rr·1.18 − m·0.42 − ww·0.32)·(0.62 + 0.62·l)
O' = max(0, rr·0.96 + ww·0.96 − m·0.34)·(0.65 + 0.55·min(1,(cc+rr)·1.65))
U' = max(0, ww·1.42 + m·0.48 − cc·0.82 − rr·0.25) + ff·0.42
k = 2.35;  Sx = max(X',0)^k
q = SA+SE+SI+SO+SU
q < 1e-6 → A = l·0.85, others 0, dominant "A"           # edge case (doc omits)
J = clamp(l^0.72·1.05, 0, 1)
X = SX/q·J   for each vowel;  dominant = argmax with tie order A>E>I>O>U (strict >)
```

Doc 07 §5's A-score example, k=2.35, normalization and scaling are exact; the remaining
coefficient set, the ff term, both edge cases and the tie order are **omitted** (AUD-M7).

Level estimator (7252–7258): `rms = sqrt(mean(((byte−128)/128)²))`;
`level = min(1, max(0, (rms − 0.025) / max(0.08, 0.24/max(0.4, gain)))^0.78)` — exact as documented.

Post-smoothing (7276–7300): open attack/release `exp(−dt·30)/exp(−dt·18)` switching on
`level > smoothOpen`; visemes on `level > 0.08 ? 22 : 18`; funnel/pucker/form rate 16; nod rate 9
(undocumented); `funnel = clamp(O·0.85 + U·0.35, 0, 0.92)`; `pucker = clamp(U·0.9 + O·0.25, 0, 0.92)`;
`form = level>0.07 ? clamp(0.28 + I·0.55 + E·0.35 + A·0.15 − O·0.18 − U·0.2, −0.15, 0.92) : 0.3`;
nod `= level>0.14 ? sin(t·5.2)·0.11·level : 0`; outputs `jawOpen = smoothOpen·0.9` (undocumented),
brow L/R `= smoothOpen·0.24`, dominant hysteresis `< 0.1 → closed`.

## 8. MediaPipe webcam mapping (6991–7086) — verified; head pose corrected

Blendshape transforms confirmed exactly as documented (see 03-matrix doc-07 rows), including:
`EyeOpenX = clamp0..1.18(1 − 1.18·blink + 0.22·wide)`; gaze `(lookOut−lookIn)·1.35` (left) /
`(lookIn−lookOut)·1.35` (right); `JawOpen = min(min(1, jaw·1.15), H·1.15)` with
`G = max(0, jawOpen' − (close·1.15 + pressAvg·0.55 + rollAvg·0.5))`, `H = G≤0.045 ? 0 : min(1,(G−0.045)/0.955)`;
frown chain `ae = max(0, frownAvg−0.012)/0.988`, shrug-coupled terms, `at = ae·2.4 + Je + lt − smile·0.45`,
second deadzone 0.05.

**Head pose (7060–7078), recovered:**

```
m = facialTransformationMatrixes[0].data  (16 floats)
Ye = hypot(m[0], m[1])
if Ye > 1e-5:
    ke = atan2(m[6], m[10])          # used for FaceAngleY
    Le = atan2(−m[2], Ye)            # used for FaceAngleX
    Ve = atan2(m[1], m[0])           # used for FaceAngleZ
else:
    ke = atan2(−m[9], m[5]); Le = atan2(−m[2], Ye); Ve = 0
FaceAngleX =  Le · 180/π
FaceAngleY = −ke · 180/π
FaceAngleZ = −Ve · 180/π
FacePositionX = −m[12]·0.45 ;  FacePositionY = +m[13]·0.45
```

Doc 07 assigns `atan2(m[6],m[10])` to FaceAngleX and `−atan2(−m[2],hypot(m[0],m[1]))` to
FaceAngleY — the two field assignments are **swapped** and the pitch sign is inverted relative to
the code (AUD-H1). Doc's roll formula ✓. Fallback: affects only FaceAngleY; on degeneration
FaceAngleZ ≡ 0 and FaceAngleX → ±90°·sign(m[2]) (undocumented). Matrix layout ("column-major"):
not attested inside the distribution; upstream MediaPipe JS docs do not state the order, while
third-party bindings describe Eigen column-major delivery — classified Ambiguous; semantic
correctness of the app's extraction is Unresolved without execution.

## 9. Tracking mapper curves (class `Rn`) — verified with one ordering correction

Eye-open response `M(x)` (5975–5982), applied after input pre-clamp `clamp(x, 0, 1.25)`:

```
x ≤ 0.14 → 0 ;  0.14 < x ≤ 0.64 → smoothstep((x−0.14)/0.5) = t²(3−2t)
x > 0.64 → clamp(1 + (x−0.64)·0.34, 1, 1.14)
```

Head pipeline (6015–6040) — **corrected order**:

```
Z = raw − zeroOffset ;  if key ∈ {FaceAngle*, ParamAngle*}: Z /= {22,16,30} (yaw,pitch,roll)
headYaw = clamp( H(Z · headSensitivity) · signMirror , −1, 1 )
H(u): |u| < 0.022 → 0 ;  else sgn(u)·(0.84·V + 0.16·V²),  V = (|u|−0.022)/(1−0.022)
```

Sensitivity multiplies **before** deadzone/shaping (doc 07 implies after — AUD-M4). The ÷22/16/30
factors are heuristic normalizers mapping typical FB-style degree magnitudes into the ±1 shaping
domain; they are **not** a degree→radian conversion (that would be ÷57.2958). "radians-ish" should
be replaced by: "heuristic per-axis normalization constants (yaw 22, pitch 16, roll 30) applied
only to FaceAngle*/ParamAngle* sources; HeadYaw/HeadPitch/HeadRoll aliases pass through undivided."

Body shift: `bodyShiftX = clamp((posX−zero)/28 · mirror · 0.55 · sens, ±1)`,
`bodyShiftY = clamp((posY−zero)/28 · 0.45 · sens · invertPitch, ±1)` ✓ (both divide by 28).

## 10. Spout wire format (byte-exact)

Frame packet (16-byte header, all fields little-endian uint32; main.cjs:1503–1506):

```
off 0:  0x43544C42  → bytes 42 4C 54 43  ("BLTC" on the wire; "CTLB" read big-endian)
off 4:  width       (1..3840)
off 8:  height      (1..2160)
off 12: invert ? 1 : 0
off 16: width·height·4 bytes RGBA8
```

Command packet (main.cjs:823–827; helper parses `struct.Struct("<4I")`):

```
off 0:  0x4354434D  → bytes 4D 43 54 43  ("MCTC" on the wire; "CTCM" big-endian)
off 4:  payload length (≤ 4096 enforced helper-side)
off 8:  0 ; off 12: 0
off 16: UTF-8 JSON
```

Test vectors: `writeUInt32LE(0x43544C42)` ⇒ `<42 4C 54 43>`; `writeUInt32LE(0x4354434D)` ⇒
`<4D 43 54 43>`. Doc 09's frame row is correct; its command row (`4D 43 54 42`, "BLTC"+1) is
wrong on both the derivation and the last byte (AUD-L1). Doc 00's ASCII labels ("CTLB"/"CTCM")
are big-endian readings and conflict with doc 09's little-endian labels for the same constants.

Pixel orientation: `readRenderTargetPixels`/`glReadPixels` return rows starting at the framebuffer
bottom-left ⇒ packet rows are **bottom-up**; the renderer passes `invert = true` at both call
sites (6578, 6581). Doc 09's "top-left origin" phrasing is incorrect; the semantic name of the
SpoutGL `sendImage` bool parameter cannot be determined from the distribution (classes are inside
`_spoutgl.cp312-win_amd64.pyd`; pybind11 signature strings show an unnamed `bool` in slot 6 of 7)
(AUD-M6).

## 11. Frame loop order (8966–9026) — verified sequence

dt clamp [0.001, 0.05]; pause no-op (timestamp kept); idle fallback only when `!isReceivingLive`;
mic sample applied to the fallback frame only when `_t==="mic" && active && !manualOverride` and a
fallback frame exists; `Rn.update(dt, F)`; walk/rotate input (q/e ±0.75 with `Pe += (He−Pe)·min(1,dt·10)`
smoothing); camera-look/auto-sway; `Ln.update(dt, W, walk, yaw, pitch, roll, Qt, walkDepth)`;
`An.update(t·0.001, windStrength)` (doc labels this `Yn` — AUD-M1); particles; camera exponential
smoothing + stage parallax + FOV easing + lookAt; clear+render; Spout capture block (pose/FOV copy,
visibility swap via include-scene callbacks); HUD every >95 ms. Matches doc 03 §3 except the step-8
class label.