# 03 — Claim Verification and Coverage Matrix (per document)

Classifications: **C** = Confirmed, **PC** = Partially Confirmed, **I** = Incorrect,
**U** = Unsupported, **A** = Ambiguous, **X** = Unresolved, **O** = Omitted (relevant material
absent from research). Only substantive claims are listed; unremarkable descriptive text is elided.

## Doc 00 — Index

| Claim | Class | Evidence |
|---|---|---|
| extracted/ ≡ app.asar byte-for-byte (79 files) | C | audit SHA-256 comparison, 79/79 |
| Electron 45.7.0 / Chromium 156.0.8078.129 | C | exe strings |
| three r172 | C | vendor chunk |
| PyInstaller cookie values; python312.dll | C | audit cookie parse (exact) |
| "PYZ module table contains entry module spout_sender" | I | `spout_sender` is a CArchive entry, not PYZ (AUD-L4) |
| Magic "0x43544C42 (\"CTLB\" frame), 0x4354434D (\"CTCM\" command)" | PC | constants correct; ASCII labels are big-endian readings inconsistent with doc 09's little-endian byte labels (AUD-L1) |
| Renderer read "end-to-end (9,026 lines)" | A | line count confirmed; end-to-end reading is unverifiable from artifacts. Audit found behavior the docs missed (AUD-M5, AUD-L15, AUD-M9, AUD-L13/14) — reading coverage does not equal documentation coverage |
| 39-layer/39-texture 1:1 | C | audit set-difference |
| 7 open / 1 closed unresolved | C | doc 13 contents match |

## Doc 01 — Distribution inventory

| Claim | Class | Evidence |
|---|---|---|
| Top-level sizes/roles; locales 55 files; electron_wer 425,472 B | C | audit listing |
| Unsigned (README SmartScreen) | C | PE certificate directory empty (independently verified) |
| "Full byte-level listing: inventory_full.txt" | I | file omits all 55 `locales/` files (132 of 187) (AUD-M10) |
| "_internal: 10 CPython .pyd (8 named)" | I | 8 stdlib + 1 Spout pyd = 9 (AUD-L5) |
| Stray 0-byte file "newline-ish name" | PC | 0 bytes ✓; name is `\x1b` ESC (AUD-L6) |
| PyInstaller evidence block | C | exact re-parse |
| 79-file tree; package.json verbatim | C | asar header + file |
| three/tasks-vision bundled at build time, only ws in node_modules | C | inventory |
| Entry points & spawn line | C | main.cjs |
| `.DS_Store` = macOS repackaging residue | A (reasonable Inferred) | consistent with observed ESC-file + .DS_Store; origin not provable |

## Doc 02 — Dependencies & licensing

| Claim | Class | Evidence |
|---|---|---|
| First-party evidence (headers, audit tags [H-1]…[L-4]) | C | tags present in main.cjs/spout_sender.py; audit doc not shipped (confirmed) |
| Dependency table (versions, licenses, bundling) | C/PC | all confirmed; ws exact version 8.23.1 unrecorded (I1); tasks-vision "version not located" superseded (AUD-L14) |
| Bundled vs not-bundled license texts; no NOTICE | C | find |
| Relationship map (spawn/import graph) | C | source |
| Python 3.10–3.13 candidates, env var, exclusions | C | main.cjs:130–208 (Python313…310, LOCALAPPDATA/ProgramFiles, ASCUTIELAB_PYTHON, addIfTrusted) |
| PowerShell 5.1 absolute path fallback | C | main.cjs:36 POWERSHELL_EXE + extractor block |

## Doc 03 — Architecture

| Claim | Class | Evidence |
|---|---|---|
| Process topology; window options 1360×860/920×640/#0e1320; contextIsolation/sandbox | C | main.cjs:931–978 |
| DevTools gating (209–210) | C | main.cjs:210 |
| cutielab-model:// handler re-checks extension allowlist | C | main.cjs:1081–1131 (realpath containment + ext check; **no** content re-validation — doc 03 accurate, doc 08's "re-validation" wording looser) |
| Import IPC 1161–1341; staging+atomic rename | C | exact |
| isTrustedIpcEvent on all handlers (238; 1139–1460) | C | 14 handlers + spout:frame |
| Preload channel inventory | C | preload.cjs verbatim match |
| Renderer module map: class start lines (ji 213 … zn 7176) | C | all exact |
| **An@6294 = "audio/SFX engine helpers"; Yn@6600 = "scene/backdrop manager"** | **I** | roles are swapped: `An` = ParallaxStage/backdrop manager (`group.name="ParallaxStage"`, `setBackdropMode`, `ensureStreetLoaded`, sRGB backdrop planes); `Yn` = audio engine (AudioContext/masterGain/bufferCache). Startup: `k = new An(3.68,-2,4.78)`, `L = new Yn` (AUD-M1) |
| Frame loop steps 1–11 | C (except step-8 label) | verified line-by-line (index.beauty.js:8966–9026); step 8's `Yn.update(t, windStrength)` is actually `An.update` (`k.update`, 9000) |
| localStorage key list; URL/env bootstrapping; splash clamp | C | 7839–7886 region |
| QA surface ~40 hooks, ungated | C | 41 hooks at 8637–8944 (3 missed by naive indent scan are `async` methods) |
| beforeunload teardown; load-race token Ai | C | 8633–8637; 7891-region token |
| Vtuber server port: "loopback WS :8001" | PC | 8001 with fallback chain 8002/8003/8010 (main.cjs whenReady) undocumented (AUD-M9); server constructed `autoApprove: true` by default (undocumented, AUD-M9) |

## Doc 04 — Avatar representation

| Claim | Class | Evidence |
|---|---|---|
| Manifest schema; built-in keys; layer entry example (fairy_wings_left verbatim); neckPivot/mouthAnchor/faceTiltRad; canvas 960×1280; scenePlanes z/swayAmp | C | manifest.json parsed; all values exact |
| segX/segY defaults 16/20; baseRenderOrder/baseZOrder formulas; pivot translate | C | ji constructor (242–249); citations off by ~20 lines (M8) |
| **"texture set to sRGB color space (fs)"** | **I** | `fs` decodes to `""` (NoColorSpace) via vendor export table; part textures get **no** sRGB decode. Backdrop planes get `"srgb"` (`Do`); renderer `outputColorSpace="srgb"` (AUD-M2) |
| Blending "premultiplied-style (blendSrc xi, blendDst xs, alpha Si/xs)" | PC→C | decoded: blendSrc=204→GL SRC_ALPHA, blendDst=205→ONE_MINUS_SRC_ALPHA, blendSrcAlpha=201→ONE, equation FUNC_ADD; matches shader comment at 201–202 |
| Uniform surface list (uMask* set, uMvGrid (5,3), pad .003, feather .14) | C | ji uniforms (282–336) |
| setOpacity hide < 0.004; sprite inset 0.2%; wireframe +1000 | C | 345–378 region (inset = 0.002 of cell) |
| Multi-view: "minFilter nearest It" | **I** | `It` decodes to 1006 = **LinearFilter** (no mipmaps ✓) (AUD-L2) |
| computeDeformedWorldBounds/deform | C | 398–410 region |
| Angle rig: evalCh fields, eye sub-lattices, mouth sx≥.25, qi@630, atlas defaults = yaw/pitchKeys lengths | C | 630, 1041–1070, 4755–4770 |
| Mouth: three mechanisms; Oi viseme tables T/W/pucker; jawOpen=0.94·open | C | 8110–8136 (citation off) |
| Import formats + web limits (300/4MB/3..120/200MB/sanitization/≤48-char id) | C | 7906–7934; main.cjs |
| **"depth ≤4" (Electron copy path)** | C | main.cjs:380–382, 1014–1015 (distinct from extractor's ≤6 — not a contradiction) |
| 39 PNG parts = 39 manifest layers | C | re-verified |
| `baseOpacity` layer field | O | `e.baseOpacity ?? 1` in ji constructor; absent from doc schema (AUD-L14) |
| `cameraPresets` manifest override key | O | `js(n)` reads `currentManifest.cameraPresets[n] ?? ii[n]` (7645); absent from docs (AUD-L13) |

## Doc 05 — Rendering pipeline

| Claim | Class | Evidence |
|---|---|---|
| Scene/renderer setup; alpha canvas; clear (0,0,0,0) per frame | C | 7456–7467, 9004; also `antialias:!0, stencil:!0, premultipliedAlpha:!0` (unrecorded, benign) |
| Capture camera mirrors pose each frame | C | 9018–9020 |
| Backdrop `$s(mode)`; scene chip text | C | 7659+ |
| Base shader description (sprite rect, tint, alpha cut, rim, mask stack) | C | Pa fragment 89–207; rim formula and mask math recovered in 04-math |
| Multi-view bilinear 4-cell blend | C (filter label I) | 138–152; cells blended in premultiplied space then un-premultiplied (undocumented detail, benign) |
| Mouth shader description | C (descriptive) | 1865–2230; comment at 2029 verbatim; evalLipCurves ×3 at 2078–2080; equations not documented (see 04-math §6) |
| Camera preset table values | C | 7361–7381 (citation off); exploded defaults set in `hi()`, not `setExplodedMode` (AUD-L9) |
| Zoom clamp ge∈[0.22,2.6]; orbit clamps; drag clamps; double-middle reset | C | 8576, 8692, 8432–8448 region |
| Smoothing k=1−exp(−dt·7.5); auto-sway formulas | C | 9000–9007 (exact coefficients sin(t·7e-4)·.14 etc.) |
| **Capture: "Output is straight (non-premultiplied) RGBA8" unconditionally** | **PC** | two-target architecture (rtPremul/rtStraight + blit un-premultiply shader `Tn`) undocumented; include-scene path sends opaque (alpha=1) premultiplied-buffer frame; straight-alpha output only meaningful in character-only mode (AUD-M5) |
| PBO path / sync fallback; ipcInFlight gate; ack | C (incomplete) | 6553–6590; double-buffered PBO latency, pboBroken self-heal, 250 ms gate bypass, targetFps=60 cap all undocumented (AUD-H3/L15) |
| Compat mode ↔ setSpoutCpuShare | C | 8390-region |
| getMemoryInfo/getRigTransforms QA | C | 8637+ |

## Doc 06 — Animation & deformation

| Claim | Class | Evidence |
|---|---|---|
| **"pigtail springs new $e(86, 6.2, 2.1) (stiffness 86, damping 6.2, mass/scale 2.1)"** | **I** | third ctor param is `maxAbs` amplitude clamp (bounce velocity×−0.22); no "mass/scale" exists; integrator (semi-implicit Euler, dt clamp 0.033), clamp+bounce and `kick`=velocity-add all undocumented (AUD-H2). Values: pigtailL (86,6.2,2.1) ✓, pigtailR (84,6.1,2.1) (unrecorded), pigtailY (104,7,1.6) ✓ |
| Wind: gust scheduler 3.6+rand·4.2 s; target (rand−0.35)·0.65; decay exp(−dt·0.85); se formula | C | 3265 (exact) |
| triggerGust kicks (~7–8 springs) with cited coefficients; UI button 1.05+twitch | C | 3241–3243, 8194–8195 |
| Autonomous ear twitch 4.8+rand·5.8 s, random ear, kick(4.2) | C | 3265 (UI-button variant kicks both ears ±6.5/−5.8 + ahoge — distinct path, unrecorded) |
| Jump impulses coefficients (−6.8, −7.2, −6.4, bhTipX noise) | C | 3247–3249 |
| Jump state machine constants; **"jumpVy = 1.36 (or 1.62 for full anime)"** | **I (polarity)** | code: `isFullAnime ? 1.36 : 1.62` — 1.36 IS the full-anime value (AUD-L3); crouch/squash/stretch constants ✓ (4821–4827) |
| walkX ±4.6; walkScale [0.32,2.35]; rotate 0.0014; gust −0.0022 | C | 4848, 8571 |
| Per-id coupling: neck breath 0.005; ears ∓0.14; pigtail formulas (0.072/0.062/0.088, O² falloff) | C | 5743, 4972–4989 (exact) |
| Expressions/toggles: 16 basic toggle names; custom toggle schema; FX field list | C | sn@3348 (exact list); 7700–7740 region |
| Audio: pitch-randomized one-shots, volume/mute emoji | C | Yn class 6600+ (doc labels it "An-adjacent" — see AUD-M1) |
| Idle fallback 1.5 s timeout | C | isReceivingLive 1500 ms |
| "~20 spring-driven physics channels" (doc 14) | I | 33 spring instances in `tn` (AUD-L12) |
| Undocumented: blink-driven lash/catchlight jiggle kicks; body-follow yaw/roll springs; wing flutter frequency channels | O | 3260–3287 |

## Doc 07 — Tracking & input

| Claim | Class | Evidence |
|---|---|---|
| VBridger constants (16/128/64/128/32KiB/8ms/±1000/DANGEROUS_KEYS); auth endpoints | C | vbridgerServer.cjs:22–28, 121, 737/790/834 |
| Ports 8001/21412/49983; loopback-only; VTS-Mobile polling (1 s keepalive) | C | 240–249, 498–556; port fallback chain unrecorded |
| Auto-approve "optional toggle" | PC | ships **default ON** (`autoApprove: true`, main.cjs:644; vbridgerServer.cjs:241) — default state undocumented (AUD-M9) |
| MediaPipe options (VIDEO, 1 face, 0.45×3, GPU→CPU fallback, lazy import) | C | 6895–6935 |
| getUserMedia 640×480@30 ideal; dup-frame skip; 800 ms FPS window; sessionSeq guard | C | 6940–6990, 7080–7083 |
| Blendshape formulas: EyeOpen (1−1.18·blink+0.22·wide, clamp 0..1.18); JawOpen min(ne, H·1.15) with H deadzone .045/.955; MouthForm clamp(smile·1.15−frown·1.05); frown deadzone .012, ×2.4; brow synthesis; gaze ±1.35 with per-eye sign flip | C | 6991–7060 (exact; frown chain additionally includes shrug/smile terms Je/lt and second deadzone .05 — doc summary incomplete but directionally right) |
| **Head-pose formulas: "FaceAngleX = atan2(m[6], m[10]) (yaw), FaceAngleY = −atan2(−m[2], hypot(m[0],m[1])) (pitch)"** | **I** | code (7060–7078): `FaceAngleX = +atan2(−m[2], hypot(m[0],m[1]))·180/π`; `FaceAngleY = −atan2(m[6], m[10])·180/π`; `FaceAngleZ = −atan2(m[1], m[0])·180/π` ✓; fallback `atan2(−m[9], m[5])` feeds only FaceAngleY (and forces FaceAngleZ=0, FaceAngleX→±90°) — field assignment swapped + sign error in doc (AUD-H1) |
| "column-major entries" | A | not attested in-distribution; third-party Rust bindings describe Eigen column-major; JS API doc silent. Code's indexing convention can't be semantically validated statically (part of AUD-H1) |
| FacePositionX=−m[12]·0.45, Y=+m[13]·0.45 | C | 7077 |
| Mic: constraints, fft 2048, smoothing .52; RMS/level formula (noiseFloor .025, 0.78 exponent, gain denominator); bands 200–500/500–1050/1050–1950/1950–3600/3600–7200; Go() A-score example, k=2.35, normalization ×clamp(level^0.72·1.05); <0.05→closed; smoothing 30/18, 22/18, 16; funnel/pucker/form formulas; nod sin(t·5.2)·0.11·level >0.14; brow 0.24 | C | 7176–7335 (all exact) |
| Full classifier coefficient set (E/I/O/U) | O | only A given as "e.g."; recovered in 04-math §7 (AUD-M7) |
| Rn config defaults (gaze 16, head 11, deadzone .022, gazeSens .95, headSens .85, visemeSnap .75, linkEyes, mirror) | C | 5877–5899 |
| Eye response curve (0.14/0.64 smoothstep, +0.34/unit cap 1.14) | C (incomplete) | 5975–5982 exact; input pre-clamp to 1.25 unrecorded |
| Gaze link/activity 0.015; deadzone rescale | C | 5993–6010 |
| **Head angles ÷22/16/30 "degrees→radians-ish"; "shaped then scaled by headSensitivity"** | **PC/I** | division ✓ but only for FaceAngle*/ParamAngle* keys; "radians-ish" is not a unit characterization (÷57.3 would be radians); sensitivity is applied **inside** H's argument (`H(X·Ae)`), i.e. before deadzone/shaping, not after (AUD-M4) |
| H(z) shaping formula | C | 6032–6037 exact |
| Body shift /28·0.55/0.45 | C | 6041–6048 |
| Calibration; isReceivingLive | C | 5913–5928; 1500 ms |
| Brows composition (0.65/0.7/1.55, deadzone .04, negative-only sensitivity, furrow max) | C | 6060–6105 |
| Mouth alias chains; sensitivity clamps 0–2 | C | 6107+ |
| mouthSensitivity duplication (defect #8) | C | 6110, 8011, 8032, 8765 |
| Hotkeys: Space, digits map, R, walk, Q/E, focus guard | C (incomplete) | 8583–8630; `"-": "despair"` key unrecorded (AUD-L10) |

## Doc 08 — Model creation & AI

| Claim | Class | Evidence |
|---|---|---|
| No generative AI; only ML is MediaPipe FaceLandmarker; no AI network endpoints | C | exhaustive fetch/endpoint scan of bundle (all fetch targets local: registry, manifests, blob/audio); CSP + egress firewall (main.cjs configureSessionSecurity); no generation code found in any first-party file |
| Import formats; extractor limits (300/25MB/200MB/allowlist/symlink/ADS/reserved/Zip-Slip/depth ≤6/__MACOSX); Python `-I` preferred, PowerShell fallback, fail-closed | C | main.cjs:1161–1276 (both extractors read in full) |
| **"TOCTOU-safe" bounded copy** | PC | copy-then-validate on staged copy is real (main.cjs:984–1010: open, fstat, `'wx'` dst, bounded read; validation at 305–320 on staged file); the specific check-then-use race on the source is eliminated. But: installed files remain mutable by any same-user process; `cutielab-model://` re-checks containment+extension only, not content; folder-import source files are user-controlled at copy time. "TOCTOU-safe" is an observed defensive measure, not a demonstrated guarantee (see 05-findings AUD-M11) |
| Sanitizers (manifest, angleRig, magicAuraColors, mouthSprites keys) | C | 434–608 |
| QA hook as authoring proxy | C | loadCustomManifestForQa@8787 (citation off) |
| "Demo speech button drives fixed viseme tables" | PC | the viseme **buttons** (Oi) drive fixed tables; the Demo Speech button drives the idle-fallback pseudo-viseme cycle — doc 08 conflates; see AUD-M3 |

## Doc 09 — Frame output & Spout

| Claim | Class | Evidence |
|---|---|---|
| Preference order exe→python; args; cwd; symlink/regular-file check; PYTHONSAFEPATH | C | main.cjs:676–727 |
| IPC validation chain; 1..3840×1..2160; exact length; Buffer/ArrayBuffer.isView | C | main.cjs:1453–1500 |
| **Header table: frame magic bytes `42 4C 54 43` ("BLTC")** | C | `writeUInt32LE(0x43544C42)` → 42 4C 54 43 |
| **Command magic "0x4354434D (\"BLTC\"+1 ⇒ \"BLCM\" bytes 4D 43 54 42)"** | **I** | 0x4354434D ≠ 0x43544C42+1 (=0x43544C43); LE bytes are `4D 43 54 43` ("MCTC"), not `4D 43 54 42` (AUD-L1) |
| Command JSON payloads; ≤4096 enforced helper-side | C | main.cjs sendSpoutCommand (no main-side cap — doc correctly attributes to helper); spout_sender.py MAX_CMD_BYTES |
| stdout type table; warn/closed unhandled | C | main.cjs:733–786 vs py emit sites |
| Helper behavior (sanitize, GL query, CPU-share auto-fallback, first-frame mode re-apply, frame_buf reuse, stats ≥1 s, type-name-only errors) | C | spout_sender.py read in full — all confirmed |
| Restart ≤2 @1500 ms; reset on ready; stdin-error latches spoutWriteInFlight | C | main.cjs:799–812, 729–731 |
| quit→kill after 400 ms | C | stopSpoutProcess |
| **"zero-copy per frame after first allocation"** | **I** | `buf.copy(spoutPacketBuf, 16)` copies all pixel bytes every frame; plus IPC structured-clone copy renderer→main and GPU→PBO→pixelBuf copies (AUD-H3) |
| **"frames dropped (latest-wins)"** | **I** | drop-new-while-busy with ack-on-drop; renderer additionally skips while ipcInFlight <250 ms since last send (stale bypass) and caps at targetFps 60 (×0.92 interval) — none documented (AUD-H3) |
| **"top-left origin … invert=true … bottom-up rows"** | **PC/A** | readRenderTargetPixels/glReadPixels yields bottom-up rows (FBO origin bottom-left); packet is bottom-up, not top-left-origin; the bool's semantic name in SpoutGL is not statically determinable from the distribution (pybind11 signature has unnamed bool; classes are in the compiled pyd) (AUD-M6) |
| Resolution options; default 1280×720; Straight Alpha OBS guidance | C | index.html:337–342; README |
| No audio over Spout | C | frame payload schema |
| Frozen exe = "same program" | C (upgraded) | audit constant/name/structure comparison (01-evidence §6); bytecode identity still unproven but no divergence evidence |

## Doc 10 — Interface & workflows

| Claim | Class | Evidence |
|---|---|---|
| Layout, control groups, slider ranges, persistence | C | spot-verified across 7600–8600 (volume emoji thresholds, gain 0.4–2.5, etc.) |
| Splash progress strings | C | 7846–7887 region |
| **"Demo Speech … does not animate anything by itself"** | **I** | enables `speechActive` in `computeIdleFallback`, which cycles a fixed 6-step pseudo-viseme pattern (~0.52 s/step) while no live tracking is active (1358–1362) (AUD-M3) |
| Web-fallback "Desktop Only" messaging; import "(Web session)!" | C | 8237 region / 7906+ |
| getStats shape | C | 8933-region hooks |

## Doc 11 — Runtime & resources

| Claim | Class | Evidence |
|---|---|---|
| backgroundThrottling false; single window; spout lifecycle summary | C | main.cjs:951 region; doc 09 cross-check |
| Import safety summary; scheme re-validation (extension) | C | accurate wording here |
| rAF dt clamp; pause keeps loop; PBO pool reuse | C | 8966–8971, 8960–8964 |
| Media teardown; sessionSeq guards (model/webcam/mic) | C | 7110–7125, 7208, 7891 |
| Three-layer prototype-pollution defense | C | Mi@7333, ingestRawBatch@5937, DANGEROUS_KEYS/sanitizeManifest |
| **"Race-safe import: copy-then-validate eliminates TOCTOU"** | PC | see doc 08 row (AUD-M11) |
| Startup sequence; failure modes; console.error-only boot failure | C | 9024–9026 |
| "Yn.dispose()" in disposal list | I | disposal belongs to `An` (backdrop) / audio engine `Yn` has no such disposal path in the cited sense (AUD-M1 family) |

## Doc 12 — Observed defects

Item-by-item reassessment: `07-unresolved-and-defect-reassessment.md`. Summary: 15 confirmed,
2 partially confirmed/incorrect in detail (#5, #7), 1 incorrect (#11), 1 characterization fix (#1),
count corrections elsewhere.

## Docs 13/14 — Unresolved findings & summary

See `07-unresolved-and-defect-reassessment.md` and `08-reliability-assessment.md`.
Doc 14's "Everything classified Verified was confirmed by two independent artifacts" is
**overstated**: several [V]/Verified items rest on single-artifact reading and at least two are
incorrect (AUD-H1 head-pose formulas; AUD-M2 color space). See 08.