# Finding Dispositions

Every audit finding, its disposition, and the independent verification performed during
reconciliation. Disposition vocabulary:

- **Accepted** — audit claim confirmed by independent primary-evidence check; correction applied.
- **Accepted & expanded** — accepted, and further primary evidence added beyond what the audit cited.
- **Partially accepted** — the audit's core direction stands but one or more of its own assertions
  required correction, or part of the finding remains unverifiable.
- **Rejected** — contradicted by primary evidence (none occurred).
- **Unresolved** — cannot be settled statically; carried forward.

Renderer citations are `work/beautified/index.beauty.js` lines unless stated.

---

## High severity

### AUD-H1 — Head-pose extraction formulas mis-assigned (doc 07 §4) — **Accepted & expanded**
Independent re-read of 7060–7078 confirmed the audit's reconstruction exactly:
`Ye = hypot(m[0], m[1])`; if `Ye > 1e-5`: `ke = atan2(m[6], m[10])`, `Le = atan2(−m[2], Ye)`,
`Ve = atan2(m[1], m[0])`; else `ke = atan2(−m[9], m[5])`, `Ve = 0` (Le unchanged). Then
`FaceAngleX = Le·180/π`, `FaceAngleY = −ke·180/π`, `FaceAngleZ = −Ve·180/π`,
`FacePositionX = −m[12]·0.45`, `FacePositionY = m[13]·0.45`.
**Expansion:** the degenerate fallback affects **only** FaceAngleY (and forces FaceAngleZ to 0);
the original research doc's claim that the fallback re-derived "pitch" was doubly wrong. The
row/column-major interpretation of the matrix is not attested in-distribution → physical
yaw/pitch/roll correspondence stays Unresolved (new tracker item, doc 13 #9).
Corrected in doc 07 §4; noted in doc 00 tracker and `unresolved-findings.md`.

### AUD-H2 — Spring third parameter "mass/scale" wrong; integrator undocumented (doc 06 §1) — **Partially accepted**
Audit's semantics **confirmed**: `constructor(stiffness=120, damping=12, maxAbs=2.2)`;
`dt = min(dt, .033)`; `acc = (target−value)·stiffness − velocity·damping + s`; semi-implicit Euler;
on `|value| > maxAbs`: clamp and `velocity *= −0.22` (bounce); `kick(v)` adds to velocity
(3172–3186). The "mass/scale" reading is refuted by the reflection arithmetic.
**Audit inaccuracy found:** AUD-H2/L12 state the spring inventory is **33** instances
(3189–3221). The actual count of `new $e(` instantiations in the `tn` constructor is **35**
(3189–3223; verified by count, and by enumerating the field names — see doc 06 §1 for the full
list including bodyYaw/bodyRoll which the audit's range evidently missed). Corrections applied with
the count of 35; the audit's 33 is recorded here as a corrected audit claim.

### AUD-H3 — Frame transport: "zero-copy" wrong; "latest-wins" mislabeled (docs 05/09/11/12/14) — **Accepted & expanded**
Verified: main's frame handler (main.cjs:1453–1512) emits the ack on **every** early-return path
including `spoutWriteInFlight` drops; renderer gate is `ipcInFlight && now−ipcSentTs < 250 → skip`
(6557) with a stale bypass at ≥250 ms; rate cap `(1000/max(15,targetFps))·0.92` with
`targetFps = 60` (6442, 6558); packet built by `buf.copy(…, 16)` into a reused `spoutPacketBuf`
— buffer reuse, not zero-copy (pixels cross GPU readback, structured clone, and a copy).
**Expansion:** documented the 250 ms lost-ack resilience and the PBO one-frame overlap
(6567–6583) as part of the corrected policy description. All five affected docs harmonized to
"drop-new-while-busy with ack-on-drop".

---

## Medium severity

### AUD-M1 — `An`/`Yn` roles swapped (docs 03/05/06/11) — **Accepted**
Verified: `An` (6294) loads scenePlanes textures as sRGB (`Do`, 6325), has `setBackdropMode`/
`update(t, windStrength)`/`dispose`; instantiated `k = new An(3.68, -2, 4.78)` at 7472; updated at
8997. `Yn` (6600) is the WebAudio engine (AudioContext 6625, `clearCache` 6688, `stopAll` 6786);
instantiated `L = new Yn` at 7475. All four docs corrected; teardown call 8634 shows
`L.stopAll(0), L.clearCache(), …, k.dispose()` corroborating.

### AUD-M2 — Part textures called sRGB; actually NoColorSpace — **Accepted**
Verified by constant decode: bundle imports `N as fs` (index.beauty.js import block); vendor export
`dh as N` (three.beauty.js:15057 table); `const dh = ""` (three.beauty.js:20) → `fs` = three.js
NoColorSpace. Base-texture setup at 242 uses `colorSpace = fs`. Backdrop textures do use
`Do` = `"srgb"` (6325) and `outputColorSpace = "srgb"` (7465) — the sRGB characterization was true
of backdrops, not parts. Docs 04 §2/§6 and 05 §1/§3.1/§6 corrected.

### AUD-M3 — "Demo Speech animates nothing" wrong (docs 10/12) — **Accepted & expanded**
Verified chain: button handler 8193 (`H = !H`, disables manual override, relabels "Stop Speech");
frame loop passes `H` as `speechActive` to `computeIdleFallback` (8973); `Ha` runs the `if (o)`
pseudo-viseme cycle 1356–1362: `step = floor(l/.52) % 6`, envelope `pow(sin(π·frac), 0.55)`,
head bob `sin(l·1.4)·0.14`, cycling A/E/I/O/U/closed shapes. **Expansion:** documented the exact
cycle structure; the "no speech synthesis / no audio" half of the original claim stands. Docs
06 §8/§9, 08 §3, 10 §3.3, 12 #7 corrected (12 #7 uses strike-through preservation).

### AUD-M4 — Head-angle sensitivity ordering wrong; "radians-ish" imprecise — **Accepted**
Verified at 6015–6040: ÷22/16/30 normalization applies only to FB-style `FaceAngle*`/`ParamAngle*`
keys at alias resolution; user `headSensitivity` multiplies **inside** the shaping argument
(`K(H(X·Ae)·c, −1, 1)`), i.e. sensitivity → deadzone/shaping → clamp, the reverse of the doc.
"Weak-angle-normalizer" wording replaces "degrees→radians-ish". Doc 07 §6 corrected.

### AUD-M5 — Capture alpha architecture undocumented; "straight RGBA8" only partly true — **Accepted & expanded**
Verified in full `captureAndSend` body (6553–6585): dual targets `rtPremul`/`rtStraight`;
`includeScene` renders premul with clear alpha 1; otherwise an un-premultiply blit pass
(`straightRgb = clamp(rgb/a)`) fills `rtStraight`; selection `rt = includeScene ? rtPremul :
rtStraight ?? rtPremul` (6565). So the Straight-Alpha OBS guidance is exact for character-only
captures and approximate for scene-inclusive ones. Docs 05 §5 and 09 §7 rewritten.

### AUD-M6 — Frame-orientation wording self-contradictory; SpoutGL flag unverifiable — **Partially accepted**
Accepted: the original "top-left origin … helper receives bottom-up rows" was incoherent.
Corrected wording: `glReadPixels` returns bottom-up rows; packet carries bottom-up rows; `invert`
is hardcoded `!0` at 6578/6581. Partially unresolved by necessity: the pybind11 signature of
`_spoutgl.cp312-win_amd64.pyd` is not statically recoverable, so end-to-end orientation cannot be
proven without execution. Recorded as doc 13 #8 (new) — this is an evidence limit, not a defect.

### AUD-M7 — Mic viseme classifier documented incompletely — **Accepted & expanded**
Re-verified `Go` (7123–7175) against the audit's completed formula set: A-score
`max(0, m·1.48 − r·0.72 − w·1.05 − c·0.18)·(1.15 − 0.35·l)` plus the four sibling vowel forms,
power `k = 2.35`, normalization, `clamp(l^0.72·1.05, 0, 1)` scaling, argmax with **<0.1 → "closed"
hysteresis**, level <0.05 → closed. Also verified `jawOpen = smoothOpen·0.9`, nod approach rate 9,
default gain 1.45 (7185), band bin-width `sampleRate/fftSize` (7259). Doc 07 §5 expanded; the full
formula block is mirrored in doc 07 so the doc stands alone.

### AUD-M8 — Renderer citations unreliable beyond ≈line 7300 — **Accepted & expanded**
Confirmed by sampling: `Mi()` at **7322** (doc said 7427), `Wn` 7360 (doc said 7443), `ii`
7361–7381 (doc said 7444–7461), `Un` **7384** (doc said 7463), `os/Ni` 7303 (doc said 7411–7413),
`Dn` 7329, hotkeys 8596–8623 (doc said 8470–8530), etc. **Expansion:** re-anchored *all* renderer
citations in docs 03–12, not only the audit's samples (see `citation-verification.md`), and found
two of the audit's own replacement anchors were off by 1–11 lines (Mi 7333→7322, Un 7383→7384);
the re-anchoring pass used the corrected values.

### AUD-M9 — Auto-approve default ON and port fallback undocumented — **Accepted**
Verified: `autoApprove: true` (main.cjs:644); server-side `?? true` (vbridgerServer.cjs:241);
port chain `[8001, 8002, 8003, 8010]` (main.cjs:1540). Added to docs 03 §1, 07 §1, 11 §1.

### AUD-M10 — `inventory_full.txt` not a full listing — **Accepted & expanded**
Confirmed: the committed artifact had 132 lines and zero `locales` entries; the distribution has
187 files. **Expansion:** regenerated the artifact during reconciliation (187 files,
452,242,169 bytes, provenance header, `os.walk` + `lstat`, sorted); original preserved in Git
history at `bceba53`. Doc 01 header updated.

### AUD-M11 — "TOCTOU-safe" overstates a mitigation — **Partially accepted**
Accepted: the code copies via bounded reads and validates the staged copy (main.cjs:984–1010,
tags `[M-3, M-5]`); this mitigates source-swap attacks but "TOCTOU-safe"/"eliminates" was
guarantee-level language for a design measure. Docs 08 §2, 11 §1/§3 softened to
"mitigation, not a proven property". Not accepted as a *defect* claim: nothing in the shipped code
contradicts the mitigation's effectiveness; the correction is about characterization strength.

---

## Low severity

| ID | Finding (abridged) | Disposition | Independent verification |
|---|---|---|---|
| AUD-L1 | Command-magic wire bytes wrong in doc 09; labels inconsistent | **Accepted** | `0x4354434D` LE bytes = `4D 43 54 43` ("MCTC"); old doc derived "4D 43 54 42" from an invalid "+1" trick. main.cjs:74–75. Docs 00/09 harmonized to hex + LE bytes. |
| AUD-L2 | Atlas "minFilter nearest" is LinearFilter | **Accepted & expanded** | `It`→vendor `lh`=`1006` (LinearFilter). Expanded: base-texture `minFilter = wi`→`ch`=`1008` (LinearMipmapLinear); atlas uses Linear/Linear, no mipmaps (372). Docs 04/05 corrected. |
| AUD-L3 | Jump velocity polarity inverted | **Accepted** | `jumpVy = isFullAnime ? 1.36 : 1.62` (4821). Doc 06 §3 corrected. |
| AUD-L4 | `spout_sender` is not in the PYZ | **Accepted** | `audit/artifacts/pyz_toc.txt`: 112 modules, `spout_sender` absent; CArchive entry typeFlag `s`, 6,179 B stored. Docs 00/01/09 corrected; research string-scan attribution explained as false positive. |
| AUD-L5 | ".pyd count 10" wrong | **Accepted** | `find _internal -name '*.pyd'` → 9 (8 stdlib + `_spoutgl.cp312-win_amd64.pyd`). Doc 01 §2 corrected. |
| AUD-L6 | Stray file is named `0x1B` (ESC) | **Accepted** | `ls | cat -v` shows `^[`; single byte. Docs 01/12 #1/13 #3 corrected. |
| AUD-L7 | Hotkey dispatch order inverted in defect #11 | **Accepted** | keydown handler 8596–8623: Space → `Ee` custom map → `bi` → `mo` → R → walk. Docs 07 §7/12 #11 corrected. |
| AUD-L8 | `Ua` role wrong | **Accepted** | `Ua` (725) = keyframe channel track (`vals/yawSlopes/nYaw/nPitch`, slopes via `qi`); `Uo()` (2398) = mouthSprites normalizer. Doc 03 §2 corrected. |
| AUD-L9 | Exploded defaults attributed to wrong function | **Accepted** | `fe/le/xe` defaults set in `hi()` (7649–7656); `Ln.setExplodedMode` (4795) sets rig target + wireframe only. Doc 05 §4 corrected. |
| AUD-L10 | `mo` map missing `-`→despair | **Accepted** | `"-": "despair"` at 8592. Docs 07 §7/12 #11 corrected. |
| AUD-L11 | Pigtail spring constants imprecise | **Accepted** | `pigtailR = new $e(84, 6.1, 2.1)` (3202); full example set in doc 06 §1. |
| AUD-L12 | "~20 spring channels" (doc 14) wrong | **Partially accepted** | Direction right, count wrong: actual is **35** (not the audit's 33). Docs 03/06/14 corrected to 35. |
| AUD-L13 | `cameraPresets` manifest key undocumented | **Accepted** | `js(n)` (7644–7646) resolves model presets over `ii`. Doc 04 §1 corrected. |
| AUD-L14 | `baseOpacity` layer field undocumented | **Accepted** | `baseOpacity = e.baseOpacity ?? 1` (242). Doc 04 §1.1 corrected. |
| AUD-L15 | PBO latency & self-heal undocumented | **Accepted & expanded** | Double-buffered PBO (read `pbo[f]`, retrieve `pbo[y]`) = one-frame latency; 15 consecutive all-zero retrievals → `pboBroken` latch → permanent sync fallback; 7×7 `hasVisiblePixels` gate (6567–6583). Docs 05 §5/09 §5/11 §2 corrected. |
| AUD-L16 | Hardcoded bundled-avatar behavior partial | **Accepted** | irisAvgRgb `[86, 50, 38]` (3800, 4109); eyebrow renderOrder `10 + 41.5` (4571); `back_hair` rim comment (192). Doc 06 §7 expanded. |

## Informational

| ID | Finding | Disposition | Note |
|---|---|---|---|
| AUD-I1 | Bundled ws = 8.23.1 | **Accepted** | `node_modules/ws/package.json`; docs 00/02 updated. |
| AUD-I2 | Launcher unsigned independently confirmed | **Accepted** | Audit's PE certificate-directory check accepted (static; consistent with README warning). No doc change needed beyond existing wording. |
| AUD-I3 | Beautification artifacts semantics-preserving; `.orig` byte-identical | **Accepted** | Supports citation traceability apart from AUD-M8. No change needed. |
| AUD-I4 | Doc 13 numbering skips #8 | **Accepted** | Doc 13 renumbered (contiguous 1–10). |
| AUD-I5 | 39/39 layer↔texture correspondence re-confirmed | **Accepted** | Consistent with our set-difference; doc 01 §4 now carries the exact file list. |
| AUD-I6 | Doc 02 classifications accurate | **Accepted** | No change. |
| AUD-I7 | Doc 00 "Complete (shaders)" overstates mouth-shader coverage | **Accepted** | Doc 00 milestone note amended: statuses are source-complete, not behavior-complete. |

---

## Cross-document discrepancies (audit/06)

| ID | Discrepancy | Resolution |
|---|---|---|
| D-1 | `An` vs `Yn` labels inconsistent across 03/05/06/11 | All four docs harmonized to verified identities (AUD-M1). |
| D-2 | Demo Speech: 08 vs 10 vs 12 inconsistent | All harmonized to the verified behavior chain (AUD-M3): toggles flag, disables manual override, drives pseudo-viseme cycle, no audio. |
| D-3 | Magic labels: doc 00 vs doc 09 | Hex constants + LE wire bytes canonical in both docs; ASCII labels demoted to convenience (AUD-L1). |
| D-4 | "Latest-wins" across five docs | All replaced with "drop-new-while-busy with ack-on-drop" (AUD-H3). |
| D-5 | Depth limits: doc 04 "≤4" vs doc 08 "≤6" | Both are real and distinct: extractor ≤6 segments; staging/copy ≤4. Clarified in docs 04 §5 and 08 §2. |
| D-6 | Serve-time re-validation wording | Harmonized: containment + extension re-checked at serve; content validated once at staging (docs 03/08/11). |
| D-7 | "Verified exact formulas" vs actual accuracy | The blanket phrase was withdrawn where wrong (head-pose fixed; classifier completed); "recovered exactly" now qualified per formula site. |
| D-8 | Completeness self-assessment vs omissions | Doc 00 statuses re-scoped to source-complete; omissions (M5/M7/M9/L13–L16) folded into the docs. |

## Audit's defect/unresolved reassessments (audit/07)

- 19 defect observations: 15 confirmed, 2 partial, 2 incorrect — **accepted**; the two
  research-defect corrections (#7 Demo Speech, #11 hotkey order) plus #1 (ESC name) and #5
  (backpressure wording) are applied in doc 12 with provenance preserved.
- 8 unresolved items reassessed (1 substantially resolved, 1 resolvable, 6 retained) — **accepted**
  and reflected in doc 13's post-reconciliation state.

## Audit claim totals — reconciliation note

The audit's 08-reliability table states "Incorrect: 14 (3 High, 5 Medium, 6 Low)". Deriving
strictly from 05-findings classifications: findings whose Classification string contains
"Incorrect" number **20** (3 High; 6 Medium counting M4's mixed "Partially Confirmed / Incorrect";
11 Low). The "14 (3/5/6)" figure matches the narrower set classified exactly `Incorrect` /
`Incorrect (localized)`: 3 High + 5 Medium (M1, M2, M3, M8, M10 — excluding mixed M4) + 6 Low
(L1, L2, L3, L7, L8, L9 — excluding qualified `Incorrect (count/characterization/evidence
attribution)` L4, L5, L6, L11, L12). Both derivations are recorded in `final-assessment.md` §3;
the audit files themselves were not modified (immutable).