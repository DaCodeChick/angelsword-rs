# Correction Matrix

Every substantive correction applied to `research/` during reconciliation, with the trigger finding,
the corrected location, and the primary-evidence citation. Renderer citations are
`work/beautified/index.beauty.js` lines; main-process citations are `main.cjs.orig` /
`vbridgerServer.cjs.orig` lines; vendor citations are `work/beautified/three.beauty.js`.

| # | Doc(s) | Old claim | New claim | Finding | Evidence |
|---|---|---|---|---|---|
| 1 | 07 §4 | `FaceAngleX = atan2(m[6],m[10])` (yaw), `FaceAngleY = −atan2(−m[2], Ye)` (pitch); fallback re-derives pitch | `FaceAngleX = +atan2(−m[2], Ye)·180/π`, `FaceAngleY = −atan2(m[6],m[10])·180/π`, `FaceAngleZ = −atan2(m[1],m[0])·180/π`; fallback (`Ye ≤ 1e-5`) replaces **only** the FaceAngleY input (`atan2(−m[9], m[5])`) and zeroes FaceAngleZ | AUD-H1 | 7060–7078 |
| 2 | 06 §1 | Spring 3rd param = "mass/scale 2.1"; integrator undocumented | 3rd param = `maxAbs` hard bound with `velocity *= −0.22` bounce; `dt ≤ .033` clamp; semi-implicit Euler; `kick` adds to velocity | AUD-H2 | 3172–3186 |
| 3 | 03 §2, 06 §1, 14 | "~20" (research) / "33" (audit) spring channels | **35** springs, 3189–3223 (audit's 33 corrected) | AUD-L12 (partial) | `new $e(` count = 35 |
| 4 | 03 §2, 05 §5, 09 §5, 11 §1/§2, 12 #5, 14 | "latest-wins" backpressure; "zero-copy" | drop-new-while-busy **with ack-on-drop**; 250 ms stale bypass; `targetFps 60` cap ×0.92; buffer **reuse** with 3 copies, not zero-copy | AUD-H3, D-4 | main.cjs:1453–1512; 6553–6585 |
| 5 | 03 §2, 05 §1/§2, 06 §8, 11 §2/§4 | `An` = audio engine; `Yn` = backdrop | `An` (6294) = street-backdrop manager (`k`, 7472, updated 8997); `Yn` (6600) = WebAudio engine (`L`, 7475) | AUD-M1, D-1 | 6294–6380, 6600–6800, 7471–7475, 8634 |
| 6 | 04 §2/§6, 05 §1/§3.1/§6 | Part textures "sRGB" | Part textures **NoColorSpace** (`fs` = `""`); backdrops sRGB (`Do`, 6325); `outputColorSpace = "srgb"` (7465) | AUD-M2 | 242; three.beauty.js:20, 15057 |
| 7 | 04 §2, 05 §3.1 | "premultiplied-style blending" | Straight src-over: SRC_ALPHA/ONE_MINUS_SRC_ALPHA; alpha channel ONE/ONE_MINUS_SRC_ALPHA; FUNC_ADD both | AUD-M2 (expanded) | 257–262; three.beauty.js:12826–12841 |
| 8 | 04 §2, 05 §3.2 | Atlas "minFilter nearest" | `It` = **LinearFilter (1006)**; base minFilter `wi` = 1008 LinearMipmapLinear; atlas no-mipmaps stands | AUD-L2 | 242, 372; three.beauty.js:10–16 |
| 9 | 10 §3.3, 12 #7, 06 §8/§9, 08 §3 | Demo Speech "animates nothing" | Toggles flag `H` (8193) → `speechActive` into `computeIdleFallback` (8973) → pseudo-viseme cycle (1356–1362, 6×0.52 s, `pow(sin,0.55)`, bob `sin(t·1.4)·0.14`); still no audio/synthesis | AUD-M3, D-2 | 8193, 8973, 1356–1362 |
| 10 | 07 §6 | Sensitivity applied after shaping; "degrees→radians-ish" | ÷22/16/30 only for FB-style keys at alias time; sensitivity **inside** shaping (`K(H(X·Ae)·c)`); wording = heuristic normalizer | AUD-M4 | 6015–6040 |
| 11 | 05 §5, 09 §2/§7 | Capture output uniformly "straight RGBA8" | Dual targets: character-only → un-premultiply blit (`clamp(rgb/a)`, 6564–6565) = straight; scene-inclusive → opaque premultiplied composite (clear alpha 1, 6563) | AUD-M5 | 6553–6585 |
| 12 | 09 §2 | "top-left origin … helper receives bottom-up rows" (contradictory) | `glReadPixels` returns bottom-up; packet is bottom-up; `invert` hardcoded true; SpoutGL bool semantics Unresolved | AUD-M6 | 6578/6581; pyd not introspectable |
| 13 | 07 §5 | Classifier "e.g." A-score only; "Complete" status | Full formula set added: all five vowel forms, k=2.35, normalization, `clamp(l^.72·1.05)`, argmax with <0.1 hysteresis, `jawOpen = smoothOpen·0.9`, nod rate 9, gain default 1.45 | AUD-M7 | 7123–7175, 7185, 7256–7259 |
| 14 | 03–12 (all) | Stale citations past ~line 7300 | Full re-anchoring (see `citation-verification.md`); audit's own Mi/Un anchors also corrected (7322, 7384) | AUD-M8 | grep-verified anchors |
| 15 | 03 §1, 07 §1, 11 §1 | Auto-approve "optional toggle"; single port 8001 | Auto-approve **defaults ON** (main.cjs:644; server `?? true` vbridgerServer.cjs:241); port fallback chain 8001→8002→8003→8010 (main.cjs:1540) | AUD-M9 | as cited |
| 16 | 01 header | "Full byte-level listing" | Artifact was 132 lines, no `locales`; regenerated: 187 files / 452,242,169 B with provenance header | AUD-M10 | `inventory_full.txt` (regenerated) |
| 17 | 08 §2, 11 §1/§3 | "TOCTOU-safe" / "eliminates TOCTOU" | Bounded copy **mitigates** staged-copy validation design; characterization softened | AUD-M11 | main.cjs:984–1010 |
| 18 | 09 §2, 00 | Command magic "BLTC"+1 ⇒ `4D 43 54 42`; label mismatch | `0x4354434D` LE bytes = `4D 43 54 43` ("MCTC"); hex+LE canonical everywhere | AUD-L1, D-3 | main.cjs:74–75, 1503, 824 |
| 19 | 06 §3 | `jumpVy = 1.36` (or 1.62 full-anime) | `jumpVy = isFullAnime ? 1.36 : 1.62` — 1.36 **is** the full-anime value | AUD-L3 | 4821 |
| 20 | 00, 01 §2, 09 §1 | `spout_sender` in PYZ TOC | CArchive top-level entry (typeFlag `s`, 6,179 B); PYZ = 112 modules (SpoutGL×3 + ~109 stdlib/bootloader) | AUD-L4 | audit/artifacts/pyz_toc.txt |
| 21 | 01 §2 | "10 CPython .pyd" | 9 total: 8 stdlib + `_spoutgl.cp312-win_amd64.pyd` | AUD-L5 | `find` count |
| 22 | 01 §2, 12 #1, 13 #3 | Stray file "newline-ish name" | Name = single byte `0x1B` (ESC) | AUD-L6 | `cat -v` → `^[` |
| 23 | 07 §7, 12 #11 | `bi`/`mo` checked **before** custom map | Order: Space → `Ee` custom → `bi` → `mo` → R → walk; custom toggles can shadow digit hotkeys | AUD-L7 | 8596–8623 |
| 24 | 03 §2 | `Ua` = sprite-sheet helper | `Ua` (725) = angle-rig keyframe channel track; `Uo()` (2398) = mouthSprites normalizer | AUD-L8 | 725–745, 2398 |
| 25 | 05 §4 | `setExplodedMode(true)` sets camera defaults | `hi()` (7649–7656) sets `fe/le/xe` defaults; `setExplodedMode` (4795) = rig target + wireframe only | AUD-L9 | 7649–7656, 4795 |
| 26 | 07 §7 | `mo` map incomplete | Added `"-": "despair"` (8592) | AUD-L10 | 8583–8592 |
| 27 | 06 §1 | Pigtail constants imprecise | `pigtailR = (84, 6.1, 2.1)`; full example set documented | AUD-L11 | 3200–3206 |
| 28 | 04 §1, 05 §4 | `cameraPresets` key absent | Added; `js(n)` (7644–7646) merges model presets over `ii` | AUD-L13 | 7644–7646 |
| 29 | 04 §1.1 | `baseOpacity` absent | Added (`baseOpacity ?? 1`, 242) | AUD-L14 | 242 |
| 30 | 05 §5, 09 §5, 11 §2 | PBO path undocumented re latency | One-frame double-buffered latency; 15-zero-frame `pboBroken` latch → permanent sync fallback; 7×7 visibility gate | AUD-L15 | 6567–6583 |
| 31 | 06 §7 | Hardcoded coupling partial | irisAvgRgb `[86,50,38]` (3800, 4109); eyebrow renderOrder `10+41.5` (4571); `back_hair` rim comment (192) | AUD-L16 | as cited |
| 32 | 00, 02 | ws version unstated; tasks-vision version Unresolved | ws bundled **8.23.1**; tasks-vision bundled string **"1.3.0"** (`mediapipe.beauty.js:3154`) | AUD-I1; doc 13 #2 | as cited |
| 33 | 00, 12 #10 | QA API "~40 hooks", range 8643–9008 | **41 hooks**, range **8637–8944** | AUD-M8 | 8637–8944 |
| 34 | 03 §1, 08 §2, 11 §1 | "re-checking extension allowlist at serve time" | Serve time re-checks **containment + extension**; content validated once at staging | AUD-M11, D-6 | main.cjs:1081–1110 |
| 35 | 04 §5, 08 §2 | Depth "≤4" vs "≤6" conflict | Two distinct limits: extractor ≤6 segments; staging/copy ≤4 | D-5 | main.cjs extractor + copy walk |
| 36 | 14 | "Verified = two independent artifacts" | Overstatement withdrawn; genuinely dual-attested items enumerated | D-7 / audit 08 §2 | n/a |
| 37 | 00 | Milestone "Complete (shaders)" | Source-complete, not behavior-complete (mouth SDF coverage is descriptive) | AUD-I7, D-8 | n/a |
| 38 | 04 §2 | Mask = "dynamic elliptical/barn-door mask" | Mask shape is **texture-driven** (`uMaskMap`); center/size/angle/skew/arch/lowerLift are placement/deform uniforms; feather .14 | AUD-M8-adjacent (re-verification) | 363–368 |
| 39 | 13 | Numbering skips #8; items 1–2 stale | Renumbered contiguous 1–10; #1 partially resolved, #2 resolved, #8/#9 added | AUD-I4; AUD-L4/M6/H1 | n/a |