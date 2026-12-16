# Citation Verification

Scope: audit AUD-M8 found renderer-bundle citations unreliable beyond ≈line 7300. Per task
requirement, **all** renderer citations in docs 03–12 were re-verified — not only the audit's
samples. Method: every cited symbol/handler was located by `grep`/`sed` against
`work/beautified/index.beauty.js` (and `main.cjs.orig`, `vbridgerServer.cjs.orig`,
`three.beauty.js`, `mediapipe.beauty.js` where cited); citations were kept only when the target
line actually contains the cited construct.

## Audit sample results (independently confirmed)

| Symbol / construct | Doc's old cite | Actual | Verdict |
|---|---|---|---|
| `Mi()` deep clone | 7427 | **7322** | doc wrong; audit said 7333 — audit also off; corrected to 7322 |
| `Wn` extension allowlist | 7443 | **7360** | doc wrong; audit correct |
| `ii` camera presets | 7444–7461 | **7361–7381** | doc wrong; audit correct |
| `Un` particle factory | 7463 | **7384** | doc wrong; audit said 7383 — off by one; corrected to 7384 |
| `os`/`Ni` default model | 7411–7413 | **7303** | doc wrong |
| `Dn` scene fallback | 7433–7443 | **7329** | doc wrong |
| Hotkey dispatcher | 8470–8530 | **8596–8623** | doc wrong |
| `onSpoutAck` wiring | 8388 | **8428** | doc wrong |
| `__cutelabDebug` | 8643–9008, ~40 hooks | **8637–8944, 41 hooks** | doc wrong |
| Demo Speech handler | 8341–8343 | **8193** | doc wrong |
| Viseme table `Oi` | 8298–8320 | **8110–8136** | doc wrong |
| Capture aspect sync | 8623–8627 | **8496–8498** | doc wrong |
| `Ei()` blob revoker | 8177–8182 | **7893** (def) | doc wrong |
| `Pt()` slider factory | 8232–8244 | **8075** | doc wrong |
| Manual-clear button | 8322–8340 | **8170–8171** | doc wrong |
| Web import handler | 8183–8240 | **7904–7960** | doc wrong |
| Model-load token `Ai` | 7890–7902 | **7787 / 7820** (`Es` 7788) | doc wrong |
| Manifest-failure text | 7905 | **7817** | doc wrong |

Pattern: citations below ~line 7300 were accurate; beyond that they drifted by 80–120 lines,
consistent with having been taken from an earlier or differently-beautified pass. All corrected.

## Re-anchored anchors now used across the corpus (verified present)

**Classes:** `ji` 213 · `qi` 630 · `Ua` 725 · `Uo` 2398 · `Ao` 770 (`evalCh` 1041, `setLatticePoint` 1094) ·
`Va` 1122 · `Ha` 1296 (`computeIdleFallback` 1313, pseudo-viseme cycle 1356–1362) · `ja` 2240 (`qa` 1865) ·
`Za` 2565 · `en` 3063 · `$e` 3172–3186 · `tn` 3187 (springs 3189–3223, `triggerGust` 3242,
`triggerEarTwitch` 3244, `triggerJumpImpulse` 3247) · `sn` 3348 · `xn` 3734 · `Ln` 4452
(`walkX` 4511, `setExplodedMode` 4795, `triggerJump` 4802, jump constants 4821–4827, dispose 5802) ·
`Rn` 5871 (config 5880–5899, `isReceivingLive` 5931, `calibrateCenter` 5913, `resetCalibration` 5922,
`ingestRawBatch` 5934, eye curve 5974–5982, head pipeline 6015–6048, bodyShift 6041–6048,
`mapBrowsFromRaw` ~6055, `mapMouthFromRaw` ~6102) · `An` 6294 · `En` 6426 (`targetFps` 6442,
`onFrameAck` ~6537, `captureAndSend` 6553–6585, `dispose` ~6587) · `Xo`/`Hi` 6588 · `Yn` 6600
(`clearCache` 6688, `stopAll` 6786) · `In` 6845 (`sessionSeq` 6861, `ensureLandmarker` 6888,
gUM token 6946, `stop` 7109) · `Go` 7123–7175 · `zn` 7176 (gain 7185, `sessionSeq` 7200/7209,
analyser 7233, `stop` 7237, `sample` 7247, bin width 7259) · `os`/`Ni` 7303 · `bt` 7307 ·
`Mi` 7322 · `Dn` 7329 · `Wn` 7360 · `ii` 7361–7381 · `Un` 7384 · `a(percent,label)` 7435.

**Startup/UI:** model selects 7550–7554 · auto-approve checkbox 7594 · spout-res select 7633 ·
wind/breathing 7638–7639 · spout-name 7628 · `$s` 7660 · `hi` 7649–7656 · `js` 7644–7646 · `Bi` 7657 ·
`jo` 7675 · `Ki` builder 7763–7800 · `Ai` 7787/7820 · `Es` 7788 · manifest failure 7817 ·
`defaultScene` 7821 · `Ei` 7893 · web import 7904–7960 ("(Web session)!" 7948) ·
query params 7859 · splash 7868–7876 · startup objects 7471–7475 · mic-gain persistence
8211–8212/8406–8408 · tracking-mode persistence 8209/8333 · status chips 8284–8318 ·
`Pt` 8075 · viseme buttons 8111 · manual clear 8170–8171 · Demo Speech 8193 · `onSpoutAck` 8428 ·
setSpoutName 8490 · capture aspect 8496–8498 · pointer handlers 8521–8578 · hotkeys 8583–8623 ·
resize/beforeunload/teardown 8631–8634 · QA hooks 8637–8944 (`loadCustomManifestForQa` 8787,
`getMouthState` 8877, `getMemoryInfo` 8906, `getStats` 8921–8944) · HUD 8945 · frame loop `fo`
8966 (dt clamp 8971, idle fallback 8973, mic 8976–8990, `W=d.update` 8985, walk 8987, camera
8992–8999, `k.update` 8997, render 9006, capture 9010–9014, HUD 9016) · rAF 9022 · boot catch 9024–9026.

**Main process (unchanged, re-confirmed):** magics 74–75 · `autoApprove` 644 · `sendSpoutCommand`
822–830 · window 931–978 (query params 957–962) · protocol handler 1081–1110 · import IPC
1161–1341 · frame handler 1453–1512 · port chain 1540 · `copyFileBounded` 984–1010.

**Vendor:** export table three.beauty.js:15057 · constants 5–30 (`dh=""` :20, `Rt="srgb"` :20,
`lh=1006` :15, `ch=1008` :16) · GL factor table 12820–12841 (201→ONE, 204→SRC_ALPHA,
205→ONE_MINUS_SRC_ALPHA) · mediapipe version string mediapipe.beauty.js:3154.

## Constant-decode verification (new during reconciliation)

The audit's AUD-L2/M2 corrections were re-derived from scratch rather than trusted:
bundle import aliases → vendor export table (15057) → vendor constant declarations → GL factor
table. This independently confirmed NoColorSpace (`fs`=`""`), LinearFilter (`It`=1006),
minFilter 1008, wrap ClampToEdge (`ls`=1001), and the exact blend factors used in docs 04/05
(SRC_ALPHA/ONE_MINUS_SRC_ALPHA color; ONE/ONE_MINUS_SRC_ALPHA alpha; FUNC_ADD both).

## Residual citation risk

- Citations are to **beautified** copies; the audit's AUD-I3 check (beautification
  semantics-preserving, `.orig` byte-identical) underpins this. Any future re-beautify would shift
  line numbers; the `.orig` copies remain the canonical text.
- A small number of UI micro-anchors in doc 10 (element-ID wiring in the 7550–7650 block) were
  verified at block level, not line-by-line; they are consistent with the DOM IDs in `index.html`
  and no contradictory evidence was found, but they carry the same confidence class as the rest of
  the source-derived corpus.