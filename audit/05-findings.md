# 05 — Findings

Severity per the audit rubric (impact on research reliability, not on the reference
implementation). Classification per the evidence taxonomy. All renderer line numbers refer to the
committed `work/beautified/index.beauty.js`; `main.cjs`/`spout_sender.py` citations are verbatim
source lines. No reference artifacts were modified.

---

## Critical

*None.* No finding invalidates a major conclusion of the research.

---

## High

### AUD-H1 — Head-pose extraction formulas mis-assigned in doc 07 §4
- **Severity:** High · **Classification:** Incorrect
- **Location:** `research/07-tracking-and-input.md` §4 ("Head pose from 4×4 matrix (7060–7078)"),
  marked "(Verified exact formulas)".
- **Claim:** `FaceAngleX = atan2(m[6], m[10])·180/π` (yaw); `FaceAngleY = −atan2(−m[2], hypot(m[0], m[1]))·180/π` (pitch).
- **Primary evidence:** `index.beauty.js:7060–7078`: `Le = atan2(−m[2], hypot(m[0],m[1]))` feeds
  `FaceAngleX`; `ke = atan2(m[6], m[10])` feeds `FaceAngleY` negated; `Ve = atan2(m[1], m[0])`
  feeds `FaceAngleZ` negated (doc's roll formula is correct). Fallback `atan2(−m[9], m[5])`
  replaces only `ke` (⇒ only FaceAngleY), zeroes FaceAngleZ and degenerates FaceAngleX toward
  ±90°·sign(m[2]) — none of this nuance is documented.
- **Verification:** direct reading; full recovery in `04-mathematical-verification.md` §8.
- **Corrected interpretation:** as in 04-math §8. The doc's "column-major entries" characterization
  is not attested in-distribution and cannot be settled statically (Ambiguous); upstream JS API
  docs are silent on order, third-party bindings describe Eigen column-major.
- **Downstream impact:** doc 00 "key verified facts" and doc 14 rely on doc 07's "recovered
  exactly" claim; any reimplementation from doc 07 would swap yaw/pitch and invert pitch sign.
- **Correction:** replace both formulas and the fallback description with 04-math §8; downgrade
  "Verified exact formulas" for this block.

### AUD-H2 — Spring third parameter misidentified as "mass/scale"; integrator undocumented
- **Severity:** High · **Classification:** Incorrect + Omitted
- **Location:** `research/06-animation-and-deformation.md` §1: "pigtail springs `new $e(86, 6.2, 2.1)`
  (stiffness 86, damping 6.2, mass/scale 2.1)"; §1 also states only "`step(target, dt, ...)`".
- **Primary evidence:** `index.beauty.js:3172–3186` — constructor stores
  `this.stiffness, this.damping, this.maxAbs`; `step` clamps `dt` to 0.033, integrates
  semi-implicitly (`velocity += a·h; value += velocity·h`), hard-clamps `|value| ≤ maxAbs` with
  `velocity *= −0.22` bounce; `kick` adds directly to velocity. There is no mass parameter.
- **Verification:** full equation recovery + worked test vector in 04-math §4.
- **Downstream impact:** the audit lead's ambiguity ("mass/scale") is resolved: it is an amplitude
  clamp. Doc 06's otherwise-accurate physics description lacks the clamp/bounce behavior that
  shapes all spring output; doc 00's "spring constants recovered" framing overstates.
- **Correction:** rename the parameter, document the integrator, dt clamp, clamp+bounce, and
  `kick` semantics per 04-math §4. Also record pigtailR = (84, 6.1, 2.1) and the full 33-spring
  table location (3189–3221).

### AUD-H3 — Frame-transport characterization: "zero-copy" incorrect; "latest-wins" backpressure
  mislabeled; three gating mechanisms undocumented
- **Severity:** High · **Classification:** Incorrect + Omitted
- **Locations:** `research/09-frame-output-and-spout.md` §5 and §7; `research/11-…` §1/§3;
  `research/12-…` #5; `research/14-…` ("drop-latest-wins frame pipeline").
- **Claims & evidence:**
  1. *"Single reusable packet buffer in main (spoutPacketBuf) — zero-copy per frame after first
     allocation"* — **Incorrect.** `main.cjs:1502–1507`: `spoutPacketBuf.writeUInt32LE(...)` ×4 +
     `buf.copy(spoutPacketBuf, 16)` copies **all pixel bytes every frame**; the buffer is reused,
     not zero-copy. Upstream of that, Electron IPC structured-clones the typed array
     renderer→main, and the renderer itself performs GPU→PBO (`getBufferSubData`) or
     `readRenderTargetPixels` copies per frame. The pipeline is copy-heavy by design.
  2. *"frames are dropped (latest-wins)"* — **mislabeled.** `main.cjs:1460–1463`: while
     `spoutWriteInFlight`, a newly arriving frame is discarded (**drop-new-while-busy**, i.e.
     first-wins), and notably an **ack is still sent** for every dropped/invalid frame
     (`ack()` on every early-return path, 1461–1494). No pending frame is ever retained or
     replaced, so "latest-wins" inverts the actual policy semantics.
  3. **Undocumented renderer-side gating** (`index.beauty.js:6553–6560`): (a) capture is skipped
     while `ipcInFlight` **and** `now − ipcSentTs < 250 ms` — a stale-gate bypass that allows
     sending even with an outstanding in-flight flag after 250 ms; (b) an explicit target-FPS cap
     `targetFps = 60` (constructor 6441) with interval `1000/max(15,targetFps)·0.92` ≈ 15.3 ms,
     bounding capture to ≈65 fps regardless of load — contradicting doc 12 #5's implication that
     FPS is bounded only by helper consumption; (c) `onFrameAck` only clears `ipcInFlight` (6538).
- **Verification:** main.cjs:1453–1512 and bundle 6426–6590 read in full; flags ownership:
  renderer owns `ipcInFlight` (set on send at 6578/6581, cleared only via `spout:ack`), main owns
  `spoutWriteInFlight` (set before `stdin.write`, cleared in the write callback, then emits
  `spout:ack` to `e.sender`).
- **Downstream impact:** performance/backpressure conclusions in docs 09/11/12/14 need rewording;
  the 250 ms bypass and 60 fps cap are behaviorally observable.
- **Correction:** restate as: "drop-new-while-busy with ack-on-drop; renderer skips while an ack
  is outstanding (<250 ms stale bypass) and caps at targetFps 60; pixel data is copied at GPU
  readback, IPC and packet-assembly stages — buffer reuse only avoids reallocation."

---

## Medium

### AUD-M1 — `An`/`Yn` roles swapped across docs 03/05/06/11
- **Severity:** Medium · **Classification:** Incorrect
- **Evidence:** `index.beauty.js:6294` `class An` — constructor builds `group.name =
  "ParallaxStage"`, `streetGroup.name = "CozyStreetBackdrop"`, `setBackdropMode`,
  `ensureStreetLoaded` (backdrop planes with `colorSpace: "srgb"` at 6325); startup `k = new
  An(3.68, -2, 4.78)` (7472), frame loop calls `k.update(n*.001, mt.windStrength)` (9000).
  `index.beauty.js:6600` `class Yn` — `ctx/masterGain/bufferCache/activeVoices/masterVolume`,
  `AudioContext` at 6623; startup `L = new Yn` (7475).
- **Impact:** doc 03 §2 table (An = "audio/SFX engine helpers", Yn = "scene/backdrop manager"),
  doc 03 §3 step 8, doc 05 §1/§2 ("Yn scene manager … Yn.setBackdropMode"), doc 06 §8 ("engine L
  (An-adjacent audio class)"), doc 11 §2 ("Yn.dispose()") are all mislabeled. Symbol-level
  traceability of two subsystems is broken.
- **Correction:** swap the two rows/labels; frame-loop step 8 is `An.update`.

### AUD-M2 — Avatar part textures characterized as sRGB; actually NoColorSpace
- **Severity:** Medium · **Classification:** Incorrect
- **Evidence:** bundle imports `N as fs`; vendor export `dh as N` with `dh = ""`
  (`three.beauty.js:19`) = three.js NoColorSpace. `ji` constructor sets
  `e.texture.colorSpace = fs` (242); multi-view atlases likewise (374). Only backdrop planes use
  `Do` = `"srgb"` (6325) and the renderer sets `outputColorSpace = Do` (7466). Decoding table in
  04-math §1.
- **Impact:** doc 04 §2 ("texture set to sRGB color space (fs)") and §6 ("All parts are RGBA PNGs
  consumed as sRGB textures") contradict primary evidence; color-space handling is an explicit
  audit target and affects any rendering-equivalence analysis.
- **Correction:** part/atlases/mouth textures: NoColorSpace (raw sampling, no decode); backdrop:
  sRGB; canvas output: sRGB with premultipliedAlpha:true.

### AUD-M3 — "Demo Speech" behavior: docs 10/12 claim it animates nothing; it drives a fixed
  pseudo-viseme cycle (and doc 08 contradicts both)
- **Severity:** Medium · **Classification:** Incorrect + Omitted (and cross-doc inconsistency)
- **Evidence:** button handler `index.beauty.js:8193`: `H = !H, H && (d.manualOverride = !1,
  Dt.checked = !1), li.textContent = H ? "Stop Speech" : "Demo Speech"`. `H` is the 5th argument
  (`speechActive`) of `computeIdleFallback` (frame loop 8974). In `Ha.computeIdleFallback`
  (1358–1362): `if (o) { Ee = floor(l/0.52) % 6; … }` cycles a fixed 6-step pattern setting
  `visemeA/E/I/O…` and `mouthOpen` (~0.52 s per step, `pow(sin, 0.55)` envelope).
- **Impact:** doc 12 #7 ([V]) "contains no speech synthesis or audio playback; it merely toggles
  … The label implies functionality that does not exist" and doc 10 §3.3 "animates nothing by
  itself" are wrong about animation (right about audio). Doc 08 §3 "demo speech button drives
  fixed viseme tables" conflates this with the `Oi` viseme-button tables (8110–8136) but is
  closer to the truth. Note the effect is visible only when no live tracking is active (the
  fallback frame exists) and mic override additionally requires `!manualOverride`.
- **Correction:** rewrite #7/§3.3 around the speechActive→idle-fallback pseudo-viseme cycle;
  align doc 08.

### AUD-M4 — Head-angle pipeline: sensitivity ordering wrong; "radians-ish" imprecise
- **Severity:** Medium · **Classification:** Partially Confirmed / Incorrect (ordering)
- **Evidence:** `index.beauty.js:6032–6040`: `target.headYaw = clamp(H(X·Ae)·c, −1, 1)` —
  `headSensitivity` multiplies the normalized angle **inside** `H` (before deadzone/shaping), and
  mirror/invert signs apply after shaping. Doc 07 presents shaping first, then sensitivity, then
  clamp. Also ÷22/16/30 applies **only** to `FaceAngle*`/`ParamAngle*` keys (set `Ee`, 6029);
  `HeadYaw/HeadPitch/HeadRoll` aliases are not divided.
- **Correction:** adopt 04-math §9 ordering; replace "degrees→radians-ish" with "heuristic
  per-axis normalization constants (22/16/30); not a radian conversion (÷57.3)".

### AUD-M5 — Spout capture alpha architecture undocumented; "straight RGBA8" only partly true
- **Severity:** Medium · **Classification:** Omitted + Partially Confirmed
- **Evidence:** `En` maintains two render targets: `rtPremul` and (character-only mode)
  `rtStraight` plus a blit pass (6426–6510): blit fragment `Tn` (6413–6424) computes
  `straightRgb = clamp(rgb/a)` — an explicit premultiplied→straight un-premultiply. Capture
  selects `r = includeScene ? rtPremul : rtStraight ?? rtPremul` (6563) and clears with
  `setClearColor(0, includeScene ? 1 : 0)` (6562). Layer blending accumulates premultiplied RGB
  (04-math §2). Therefore: include-scene frames are **fully opaque (alpha=1)** from the premul
  buffer; character-only frames are un-premultiplied to straight alpha. Doc 05 §5/doc 09 §7 state
  "straight (non-premultiplied) RGBA8" unconditionally and never mention rtPremul/rtStraight/blit.
  (In include-scene mode alpha≡1 makes premul-vs-straight moot, so the docs' claim is harmless
  there — but the opaque-background behavior and the blit pass are real, observable, undocumented.)
- **Correction:** document the two-target architecture, the include-scene opaque frame, and the
  un-premultiply blit.

### AUD-M6 — Frame orientation wording self-contradictory; SpoutGL flag semantics unverifiable
- **Severity:** Medium · **Classification:** Partially Confirmed + Unresolved (sub-claim)
- **Evidence:** doc 09 §2: "top-left origin with invert=true … so the helper receives bottom-up
  rows" — contradictory. `readRenderTargetPixels`/`glReadPixels` return bottom-left-origin rows,
  so the packet **is** bottom-up (not top-left origin). The `sendImage` call
  (`spout_sender.py:224`) passes `invert` as the 6th positional arg; the SpoutGL Python wrapper is
  a compiled pybind11 extension (`_spoutgl.cp312-win_amd64.pyd`; `_internal/SpoutGL/__init__.py`
  is a delvewheel shim ending `from ._spoutgl import *`), and its embedded signature strings show
  an unnamed `bool` in that slot. The flag's semantic name (bottomUp vs flip vs invert) cannot be
  established statically from the distribution.
- **Correction:** state packet rows are bottom-up; mark the helper-side flag semantics Unresolved.

### AUD-M7 — Mic viseme classifier documented incompletely despite "Complete" status
- **Severity:** Medium · **Classification:** Omitted
- **Evidence:** doc 07 §5 gives the A-score as an example and omits E/I/O/U coefficients, the
  5th-band ratio term `ff`, both edge cases (`level<0.05`, `q<1e-6 → A=level·0.85`), the argmax
  tie order, `jawOpen = smoothOpen·0.9`, nod smoothing rate 9 and the dominant-viseme hysteresis
  (`<0.1 → closed`). Full recovery in 04-math §7. Doc 00 marks doc 07 "Complete".
- **Correction:** incorporate 04-math §7 or downgrade the completeness claim.

### AUD-M8 — Renderer-bundle line citations unreliable beyond ≈ line 7300
- **Severity:** Medium · **Classification:** Incorrect (evidence traceability)
- **Evidence:** sample table in `01-evidence-integrity.md` §5 (12 off-target citations, offsets
  −127…+94; early-file and main.cjs citations exact). The committed beautified file is
  whitespace-verified, so the citations do not correspond to any consistent revision of it.
- **Impact:** reproducibility of doc verification; several "[V]" line-level citations cannot be
  located as cited.
- **Correction:** re-anchor renderer citations to the committed `index.beauty.js`.

### AUD-M9 — Tracking server: default auto-approve ON and port fallback chain undocumented
- **Severity:** Medium · **Classification:** Omitted
- **Evidence:** `main.cjs:644` `new VBridgerServer({ port: 8001, autoApprove: true })`;
  `vbridgerServer.cjs:241` `autoApprove ?? true`; `main.cjs` whenReady tries ports
  `[8001, 8002, 8003, 8010]` in order. Docs describe the toggle and ":8001" only.
- **Impact:** security-relevant default state and listen-port behavior missing from docs 07/11.
- **Correction:** record both.

### AUD-M10 — `inventory_full.txt` is not a full listing (locales omitted)
- **Severity:** Medium (evidence-coverage claim) · **Classification:** Incorrect
- **Evidence:** file has 132 entries; the distribution has 187 files; `grep locales` → 0 hits;
  the 55 `locales/*.pak` files are absent. Docs 00 ("Asset inventory: full tree with sizes") and
  01 ("Full byte-level listing") overstate.
- **Correction:** regenerate or rescoped-rename the artifact; the omission is benign (third-party
  locale packs) but the completeness claim is false.

### AUD-M11 — "TOCTOU-safe" import characterization overstates a defensive measure
- **Severity:** Medium · **Classification:** Partially Confirmed
- **Evidence:** confirmed: `copyFileBounded` (main.cjs:984–1010) opens the source, `fstat`s it,
  writes to a `'wx'`-opened staging file with a bounded loop, and magic/dimension validation runs
  on the **staged** copy (`hasValidMagicBytesAndBounds`, 305–320; call sites in the staging copy
  path) — the classic validate-then-copy swap race on the source is eliminated, matching the
  in-code comment. However: (a) installed files under `userData/models/` remain mutable by any
  same-user process after install; (b) `cutielab-model://` re-validates path containment and
  extension only (1081–1131), **not** content; (c) folder import copies user-chosen files whose
  content was never validated before staging (only after). The docs' absolute "TOCTOU-safe /
  eliminates TOCTOU" phrasing (docs 08 §2, 11 §3) converts an observed mitigation into a
  guarantee beyond the evidence.
- **Correction:** restate as "eliminates the check-then-use race on the import source; post-install
  integrity relies on user-directory permissions and extension-only serve-time checks."

---

## Low

### AUD-L1 — Command-magic byte representation wrong in doc 09; ASCII labels inconsistent with doc 00
Doc 09's command row says `0x4354434D` is "BLTC"+1 with bytes `4D 43 54 42`. Actually
`0x4354434D ≠ 0x43544C42+1` (=0x43544C43) and LE bytes are `4D 43 54 43`. Doc 00 labels the same
constants "CTLB"/"CTCM" (big-endian readings), inconsistent with doc 09's LE byte labels.
Numeric constants themselves are correct everywhere. (Frame row of doc 09 is correct.)
Classification: Incorrect (localized). Evidence: main.cjs:74–75, 1503, 824; spout_sender.py:41–42;
byte vectors in 04-math §10.

### AUD-L2 — Multi-view atlas "minFilter nearest" is LinearFilter
`It` = 1006 = LinearFilter (04-math §1); `setMultiViewAtlas` sets `minFilter = magFilter = It,
generateMipmaps = false` (374). Docs 04 §2/05 §3.2's "nearest … to keep cells crisp" is wrong on
the filter (right on no-mipmaps). Classification: Incorrect (localized).

### AUD-L3 — Jump velocity polarity inverted
Doc 06 §3: "jumpVy = 1.36 (or 1.62 for 'full anime' mode)". Code: `this.jumpVy = this.isFullAnime
? 1.36 : 1.62` (4821) — 1.36 **is** the full-anime value. Classification: Incorrect (localized).

### AUD-L4 — "spout_sender entry present in the embedded PYZ TOC" is wrong
`spout_sender` is a CArchive entry (typeFlag `'s'`, compressed 6,179 B); the PYZ contains
`SpoutGL`, `SpoutGL.enums`, `SpoutGL.helpers` + 109 stdlib/bootloader modules (112 total). Docs
00 and 09 §1. Conclusion ("frozen build of the same module") unaffected. Classification:
Incorrect (evidence attribution). Evidence: audit CArchive/PYZ parse (01-evidence §4/§6).

### AUD-L5 — ".pyd count 10" in doc 01
`_internal` contains 8 stdlib `.pyd` (the 8 named) + `_spoutgl.cp312-win_amd64.pyd` = 9 total;
no tenth exists. Classification: Incorrect (count).

### AUD-L6 — Stray file characterization
The 0-byte file under `resources/` is named with the single byte `\x1b` (ESC), not a
"newline/whitespace sequence". Presence/size confirmed; origin remains Unresolved.
Classification: Incorrect (characterization), Unresolved (origin).

### AUD-L7 — Defect #11 hotkey-order claim wrong
Doc 12 #11 says the dispatcher checks `bi`/`mo` before the custom-toggle map. Code (8596–8623):
Space → custom-toggle map `Ee` (incl. SHIFT+ variants) → `bi` (Shift+digit basics) → `mo`
(digit basics) → `R` → walk keys. "Custom-toggle hotkeys win over basic toggles" ✓, but the
stated check order is inverted and self-contradictory. Classification: Incorrect (localized).

### AUD-L8 — `Ua` role description wrong (doc 03 §2)
`Ua` (725) is the keyframe channel-track class (`vals`, `yawSlopes`, yaw/pitch interpolation
storage) used by the angle rig — not a "sprite-sheet/mouth-sprite helper". `Uo` (2398) is the
mouthSprites manifest normalizer ✓. Classification: Incorrect (localized).

### AUD-L9 — Exploded-view defaults attributed to the wrong function
`fe=.74, le=1.42, xe=3.55` are set in `hi("exploded")` (7654); `Ln.setExplodedMode` (4796) only
sets the rig's exploded target and wireframe visibility. Doc 05 §4. Classification: Incorrect
(localized).

### AUD-L10 — Hotkey map incomplete
`mo` includes `"-": "despair"` (8592), omitted from doc 07 §7. Classification: Omitted (minor).

### AUD-L11 — Pigtail spring constants imprecise
Doc 06 §1 implies both pigtail springs are (86, 6.2, 2.1); pigtailR is (84, 6.1, 2.1) (3203).
Classification: Incorrect (localized).

### AUD-L12 — "~20 spring-driven physics channels" (doc 14)
`tn` instantiates 33 springs (3189–3221). Classification: Incorrect (count).

### AUD-L13 — Manifest key `cameraPresets` missing from schema docs
`js(n)` (7645) reads `currentManifest.cameraPresets[n] ?? ii[n]` — per-model camera preset
override. Absent from docs 04/05. Classification: Omitted.

### AUD-L14 — Layer field `baseOpacity` missing from doc 04 schema
`e.baseOpacity ?? 1` (ji constructor, 242); `setOpacity` interplays with `baseOpacity` (e.g.
sprite mouth 5332). Classification: Omitted.

### AUD-L15 — PBO readback latency and self-healing undocumented
Double-buffered PBOs mean the sent frame lags the PBO capture by one frame (read into `pbo[f]`,
retrieve `pbo[y]`, 6569–6577); a 15-consecutive-zero-frame detector permanently disables PBO
(`pboBroken`) and falls back to synchronous readback (6571–6576); a 7×7-sample
`hasVisiblePixels` heuristic gates the detector. Docs mention only "async PBO path".
Classification: Omitted.

### AUD-L16 — Bundled-avatar hardcoded behavior only partially documented
Per-layer-id coupling (`neck`, `pointed_ear_*`, `pigtail_*`, `front_bangs`, `cowlick_*`, `ahoge`,
`cat_tail`…) is acknowledged in doc 06 §5 ✓, and the 48-id vocabulary `Bn` (4446) ✓. Undocumented
hardcodings tied to the bundled avatar: default iris average RGB `[86, 50, 38]` (4109);
eyebrow render-order special-case `10 + 41.5` (4571); rim-light comment targeting `back_hair`
(192); hardcoded `Dn` scene-plane fallback (7341+, doc 04 §1.3 does note this one ✓).
Classification: Omitted (minor cluster).

---

## Informational

- **AUD-I1** — bundled `ws` version is 8.23.1 (satisfies declared ^8.18.0); docs record only the
  declaration.
- **AUD-I2** — unsigned launcher independently confirmed (PE certificate directory empty); docs
  cited the README.
- **AUD-I3** — beautification artifacts verified semantics-preserving and `.orig` files
  byte-identical (supports citation traceability apart from AUD-M8).
- **AUD-I4** — doc 13 numbering skips item 8 (cosmetic).
- **AUD-I5** — 39/39 layer↔texture correspondence independently re-confirmed (SHA/size-level
  set difference), closing the previously corrected count issue definitively.
- **AUD-I6** — doc 02's first-/third-party classifications and bundled-vs-upstream license
  distinction are accurate as far as statically determinable.
- **AUD-I7** — procedural mouth SDF: docs are an accurate descriptive summary; equation-level
  coverage was never claimed in the body text, though doc 00's "Complete (shaders)" status
  overstates it relative to the mouth shader.