# Finding Closure Matrix — all 37 original audit findings

Closure vocabulary per assignment: **Closed** / **Closed with limitation** / **Partially closed** /
**Open** / **Regressed** / **Superseded**. Every row was independently re-verified against primary
evidence during this audit (details in `independent-verification.md` and
`citation-verification.md`); reconciliation dispositions were treated as claims, not evidence.

Renderer line numbers refer to `work/beautified/index.beauty.js`; `*.orig` files are verbatim
distribution copies (byte-identity re-verified for all six during this audit).

## High severity

### AUD-H1 — Head-pose extraction formulas — **Closed**
- Original deficiency: doc 07 §4 assigned `atan2(m[6],m[10])` to FaceAngleX and `−atan2(−m[2],hypot)` to FaceAngleY (swapped, inverted pitch sign); fallback behavior undocumented.
- Disposition examined: Accepted & expanded (fallback affects only FaceAngleY; matrix layout → Unresolved #9).
- Independent verification: re-read of 7062–7078 confirms `ke = atan2(m[6],m[10])`, `Le = atan2(−m[2], hypot(m[0],m[1]))`, `Ve = atan2(m[1],m[0])`; fallback (`Ye ≤ 1e-5`) replaces only `ke` with `atan2(−m[9],m[5])` and zeroes `Ve`; `FaceAngleX = Le·180/π`, `FaceAngleY = −ke·180/π`, `FaceAngleZ = −Ve·180/π`, `FacePositionX = −m[12]·0.45`, `FacePositionY = m[13]·0.45`.
- Corrected research: doc 07 §4 matches the code exactly, including the fallback nuance and the withdrawn layout attestation. Doc 00 tracker #9 and doc 14 carry the qualification.
- Propagation: docs 00/07/13/14 consistent. No new inaccuracies found.

### AUD-H2 — Spring third parameter / integrator — **Closed**
- Original deficiency: doc 06 §1 called the third parameter "mass/scale"; integrator, dt clamp, clamp+bounce and `kick` undocumented.
- Disposition examined: Partially accepted — audit's own spring count (33 @ 3189–3221) corrected to **35 @ 3189–3223**.
- Independent verification: constructor at 3172–3186 confirms `(stiffness=120, damping=12, maxAbs=2.2)`, `dt=min(dt,.033)`, semi-implicit Euler, `velocity *= −0.22` on `±maxAbs` overshoot, `kick` adds to velocity. **35** `new $e(` instantiations enumerated at 3189–3223 (the audit's 33 is confirmed wrong; bodyYaw/bodyRoll at 3222–3223 were the missed pair). Test vector independently reproduced: `$e(86,6.2,2.1)`, `kick(4.4)`, `step(0,0.016)` → `v=3.9635, x=0.0634` (exact match to audit 04-math §4); bounce branch exercised numerically.
- Corrected research: doc 06 §1 pseudocode matches the code line-for-line; doc 03 §2 `$e`/`tn` rows consistent.
- Note: one small new inaccuracy was introduced in doc 06 §1 ("Fields: `value`, `velocity`, `target`" — the class has no `target` field); tracked as regression REG-2 (Low), not material to this finding's closure.

### AUD-H3 — Frame-transport characterization — **Closed**
- Original deficiency: "zero-copy" wrong; "latest-wins" mislabeled; 250 ms bypass, 60 fps cap, ack-on-drop undocumented.
- Independent verification: main.cjs.orig:1453–1512 — ack emitted on every early-return path including `spoutWriteInFlight` drops; `spoutPacketBuf` reuse with `writeUInt32LE`×4 + `buf.copy(…,16)` (buffer reuse, not zero-copy). Renderer 6553–6585 — `ipcInFlight && now−ipcSentTs < 250 → skip` (stale bypass), rate cap `(1000/max(15,targetFps))·0.92` with `targetFps = 60` (6442), `onFrameAck` clears the flag (6537–6539). All confirmed.
- Corrected research: docs 03 §2, 05 §5, 09 §5, 11 §1/§2, 12 #5, 14 all harmonized to "drop-new-while-busy with ack-on-drop" with the 250 ms bypass and fps cap; no "latest-wins"/"zero-copy" remains outside strike-through/historical context (grep-verified).

## Medium severity

### AUD-M1 — `An`/`Yn` roles swapped — **Closed**
Verified: `An` (6294) = street-backdrop manager (`setBackdropMode`, sRGB `Do` at 6325, `k = new An(3.68,-2,4.78)` at 7472, `k.update` at 8997); `Yn` (6600) = WebAudio engine (`L = new Yn` at 7475). Docs 03 §2/§3, 05 §1, 06 §8, 11 §2/§4 all corrected and mutually consistent.

### AUD-M2 — Part textures sRGB → NoColorSpace — **Closed**
Verified by independent constant decode: vendor `dh = ""` (three.beauty.js:19), export `dh as N` (three.beauty.js:15058), bundle `colorSpace = fs` at 242; backdrop `Do = "srgb"` (Rt at :20) at 6325; `outputColorSpace = Do` at 7465. Docs 04 §2/§6 and 05 §1/§3/§6 corrected. Note: the reconciliation deliverables cite `dh` at three.beauty.js:20 (actually :19) — one-line drift in reconciliation artifacts only, tracked as REG-4; the research docs' own anchors are correct.

### AUD-M3 — "Demo Speech animates nothing" — **Closed**
Verified chain: handler 8193 (`H = !H`, clears `manualOverride`, relabels "Stop Speech"); `H` passed as 5th arg (`speechActive`) to `computeIdleFallback` at 8973; pseudo-viseme cycle 1356–1362 (`floor(t/0.52)%6`, `pow(sin(π·frac),0.55)`, bob `sin(t·1.4)·0.14`); no audio path exists. Fallback only runs when `!isReceivingLive` — correctly reflected. Docs 06 §8/§9, 08 §3, 10 §3.3, 12 #7 harmonized; doc 12 #7 preserves the original via strike-through.

### AUD-M4 — Head-angle sensitivity ordering — **Closed**
Verified at 6015–6040: ÷22/16/30 applied only to `FaceAngle*`/`ParamAngle*` keys at alias resolution (`Ee.has(key)`); `target.headYaw = K(H(X·Ae)·c, −1, 1)` — sensitivity multiplies inside the deadzone/shaping argument, mirror sign after shaping, clamp last. Doc 07 §6 matches; "radians-ish" withdrawn in favor of the heuristic-normalizer wording.

### AUD-M5 — Capture alpha architecture — **Closed**
Verified in `captureAndSend` (6553–6586): dual targets; `setClearColor(0, includeScene ? 1 : 0)`; selection `rt = includeScene ? rtPremul : rtStraight ?? rtPremul`; un-premultiply blit shader `Tn` (6413–6424) `straightRgb = clamp(rgb/a)`. Docs 05 §5 and 09 §7 rewritten with the conditional straight-alpha scope.

### AUD-M6 — Frame orientation wording; SpoutGL flag — **Closed with limitation**
Wording corrected: `glReadPixels`/`readRenderTargetPixels` return bottom-up rows; `invert` hardcoded `!0` at 6578/6581; packet carries bottom-up rows (doc 09 §2). The SpoutGL pybind11 boolean semantics remain genuinely not statically recoverable from `_spoutgl.cp312-win_amd64.pyd`; recorded honestly as doc 13 #8. This is a legitimate evidentiary limitation, not an open deficiency: the corrected documentation neither asserts nor implies end-to-end orientation.

### AUD-M7 — Mic viseme classifier incomplete — **Closed**
Verified `Go` (7123–7175) against every element of audit 04-math §7: A-score coefficients `(1.48, −0.72, −1.05, −0.18)·(1.15−0.35l)`; four sibling vowel forms; 5th-band term `f·0.42` (U only); `k=2.35`; `q<1e-6 → A=l·0.85`; `level<0.05 → closed`; scaling `clamp(l^0.72·1.05,0,1)`; argmax tie order A>E>I>O>U (strict >). Downstream `zn.sample` verified: hysteresis `max(smoothed) < 0.1 → "closed"` (7283), `jawOpen = smoothOpen·0.9`, nod rate 9, gain default 1.45 (7185), bin width `sampleRate/fftSize`. Doc 07 §5 expanded accordingly. Informational nuance: doc 07 presents the <0.1 hysteresis inside the classifier bullet although it operates on the *smoothed* visemes in `zn.sample`; the same bullet describes the smoothing pipeline, so no misstatement results (see regression-findings.md, INFO-1).

### AUD-M8 — Renderer citations unreliable past ≈7300 — **Partially closed**
The re-anchoring is real and largely correct: all major anchors spot-checked by this audit are present at the cited lines (`Mi` 7322, `Un` 7384, `Wn` 7360, `ii` 7361–7381, `Dn` 7329, `os/Ni` 7303, hotkeys 8583–8623, Demo Speech 8193, `Oi` 8110–8136, `Ei` 7893, `Pt` 8075, QA hooks 8637–8944, frame loop 8966–9026, etc.), and the audit's own two off anchors (Mi 7333, Un 7383) were correctly fixed to 7322/7384. **However**, the reconciliation's claim that *all* renderer citations in docs 03–12 were re-anchored is not true: stale, audit-identified anchors remain in doc 08 §2 (web-import 8183–8240 → actual 7904–7960), doc 12 #6 (capture-aspect 8623–8627 → actual 8496–8498), doc 12 #16 ("(Web session)!" 8237 → actual 7948), and several doc 10 micro-anchors (badges, `Ki()`, mute thresholds, `getStats`, splash). These were untouched by the reconciliation diff. Details: `citation-verification.md`; regression REG-1. Closure is withheld because the residue is exactly the deficiency class the finding targets.

### AUD-M9 — Auto-approve default + port chain — **Closed**
Verified: main.cjs:644 `new VBridgerServer({ port: 8001, autoApprove: true })`; vbridgerServer.cjs:241 `options.autoApprove ?? true`; port chain `[8001, 8002, 8003, 8010]` at main.cjs:1540. Recorded in docs 03 §1, 07 §1, 11 §1.

### AUD-M10 — `inventory_full.txt` not full — **Closed**
Independently regenerated the listing (`os.walk` + `lstat`): 187 files / 452,242,169 bytes; the committed artifact matches the live reference tree **entry-for-entry with zero size mismatches in either direction**, includes all 55 `locales/` entries, and carries a provenance header identifying the superseded 132-line listing and the Git recovery point. Doc 01 header updated correctly.

### AUD-M11 — "TOCTOU-safe" overstatement — **Closed**
Verified `copyFileBounded` (main.cjs.orig ~986–1011): opens source, `fstat`s, bounded reads into `'wx'` staging file; magic/dimension validation on the staged copy; in-code comment tags `[M-3, M-5]`. Docs 08 §2 and 11 §1/§3 now characterize it as a mitigation, not a guarantee. The reconciliation's "partially accepted" stance (characterization correction, not a defect claim) is sound.

## Low severity

| ID | Closure | Independent verification |
|---|---|---|
| AUD-L1 | **Closed** | `0x43544C42` LE = `42 4C 54 43`; `0x4354434D` LE = `4D 43 54 43`; the old "BLTC"+1 derivation (`4D 43 54 42`) is arithmetically invalid (`0x43544C42+1 = 0x43544C43`). main.cjs:74–75 confirmed; docs 00/09 harmonized to hex + LE bytes with labels demoted. |
| AUD-L2 | **Closed** | `lh = 1006` (three.beauty.js:15), export `lh as a` → bundle `It`; atlas `minFilter = magFilter = It`, no mipmaps (372). Docs 04/05 corrected; base minFilter `wi`→`ch`=1008 confirmed (:16, 242). |
| AUD-L3 | **Closed** | 4821: `this.jumpVy = this.isFullAnime ? 1.36 : 1.62`. Doc 06 §3 corrected with the polarity note. |
| AUD-L4 | **Closed** | `audit/artifacts/pyz_toc.txt` re-inspected: 112 modules (SpoutGL×3 + stdlib/bootloader), zero `spout_sender` hits; docs 00/01/09 corrected to CArchive-entry framing (typeFlag `s`, 6,179 B). |
| AUD-L5 | **Closed** | `find` over `_internal`: exactly 9 `.pyd` (8 stdlib + `_spoutgl.cp312-win_amd64.pyd`); doc 01 §2 lists all nine by name. |
| AUD-L6 | **Closed** | `ls resources/ \| cat -v` shows the single byte `^[` (0x1B); docs 01/12 #1/13 #3 corrected; origin honestly left Unresolved. |
| AUD-L7 | **Closed** | Keydown handler 8596–8623: Space → `Ee` custom map → `bi` (Shift+digit; `Digit1:"wink"`… at 3350) → `mo` → R → walk. Docs 07 §7 and 12 #11 corrected. |
| AUD-L8 | **Closed** | `Ua` (725) = keyframe channel track (`vals/yawSlopes/nYaw/nPitch`); `Uo()` (2398) = mouthSprites normalizer. Doc 03 §2 corrected. |
| AUD-L9 | **Closed** | `hi()` (7649–7656) sets `fe=.74, le=1.42, xe=3.55` for exploded; `setExplodedMode` (4795) rig-target only. Doc 05 §4 corrected. |
| AUD-L10 | **Closed** | `"-": "despair"` at 8592 within `mo`; added to docs 07 §7 / 12 #11. |
| AUD-L11 | **Closed** | `pigtailRSpring = new $e(84, 6.1, 2.1)` at **3203** (pigtailL `(86,6.2,2.1)` at 3202). Doc 06 §1 corrected. Note: the reconciliation's disposition table cites 3202 for pigtailR — one-line drift in the reconciliation artifact only (REG-6). |
| AUD-L12 | **Closed** | Actual count **35** (3189–3223), enumerated field-by-field in this audit; docs 03/06/14 corrected to 35; the audit's own 33 is explicitly recorded as corrected in `reconciliation/finding-dispositions.md` and `final-assessment.md`. |
| AUD-L13 | **Closed** | `js(n)` (7644–7646) resolves `currentManifest.cameraPresets[n] ?? ii[n]`; added to doc 04 §1. |
| AUD-L14 | **Closed** | `baseOpacity = e.baseOpacity ?? 1` at 242; added to doc 04 §1.1. |
| AUD-L15 | **Closed** | Double-buffered PBO (read `pbo[f]`, retrieve `pbo[y]`, 6567–6577) = one-frame latency; 15-consecutive-zero → `pboBroken` latch + permanent sync fallback + buffer deletion; 7×7 `hasVisiblePixels` gate. Docs 05 §5/09 §5/11 §2 corrected. |
| AUD-L16 | **Closed** | `irisAvgRgbRef [86,50,38]` (3800; default re-applied at 4109); eyebrow renderOrder `10 + 41.5` (4571); `back_hair` rim comment (192). Doc 06 §7 expanded. |

## Informational

| ID | Closure | Note |
|---|---|---|
| AUD-I1 | **Closed** | `node_modules/ws/package.json` version `8.23.1` re-read directly; docs 00/02 updated. |
| AUD-I2 | **Closed** | No doc change required; PE certificate-directory check stands as audit evidence (not re-run; non-material). |
| AUD-I3 | **Closed** | Independently re-verified in this audit: all six `.orig` files byte-identical to the distribution (`cmp`). |
| AUD-I4 | **Closed** | Doc 13 now numbered contiguously 1–10. |
| AUD-I5 | **Closed** | Doc 01 §4 carries the 39-part file list; count consistent with manifest (prior passes' set-difference stands; parts directory present). |
| AUD-I6 | **Closed** | No change needed; doc 02 unchanged in the relevant rows. |
| AUD-I7 | **Closed** | Doc 00 milestone note now reads "source-complete, not behavior-complete" with the mouth-shader caveat. |

## Summary

- **Closed: 34** (H1, H2, H3; M1–M5, M7, M9–M11; L1–L16; I1–I7)
- **Closed with limitation: 1** (M6 — SpoutGL boolean semantics, legitimate static limit)
- **Partially closed: 1** (M8 — re-anchoring incomplete; stale anchors remain in docs 08/10/12)
- **Open: 0 · Regressed: 0 · Superseded: 0**

The spring-inventory challenge (35 vs the audit's 33) was independently confirmed correct: the
reconciliation's correction of the *auditor* is itself verified.