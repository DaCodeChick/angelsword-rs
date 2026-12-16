# Citation Verification — closure-audit coverage

Scope: validate the reconciliation's citation re-anchoring (AUD-M8), check the corrected
renderer citations against their technical claims, and sweep for remaining citation drift,
including outside the previously problematic ≈line-7300 range.

Method: every anchor listed in `reconciliation/citation-verification.md` was re-located by
`grep`/`sed` in the committed `work/beautified/index.beauty.js` / `three.beauty.js` /
`mediapipe.beauty.js` and the `.orig` process sources; in addition, all line citations found in
the corrected research docs were read in context and checked against the cited construct.
`.orig` byte-identity to the immutable distribution was re-verified first (six `cmp` runs), so
`.orig`-based citations are citations of the reference itself.

## 1. Re-anchored anchors — validated present (sample → result)

| Anchor (as listed by reconciliation) | Check | Result |
|---|---|---|
| `ji` 213, `qi` 630, `Ua` 725, `Uo` 2398, `Ao` 770, `Ha` 1296 (`computeIdleFallback` 1313, cycle 1356–1362), `ja` 2240 (`qa` 1865), `Za` 2565, `en` 3063, `$e` 3172–3186, `tn` 3187 (springs 3189–3223), `sn` 3348, `xn` 3734, `Ln` 4452, `Rn` 5871, `An` 6294, `En` 6426 (`targetFps` 6442, `captureAndSend` 6553–6585), `Yn` 6600, `In` 6845, `Go` 7123–7175, `zn` 7176, `os/Ni` 7303, `bt` 7307, `Mi` 7322, `Dn` 7329, `Wn` 7360, `ii` 7361–7381, `Un` 7384, `a(percent,label)` 7435 | line-content match | all present |
| Startup objects 7471–7475 (`p=Ln, k=An(3.68,-2,4.78), d=Rn, g=En(1280,720), L=Yn`) | line-content match | present |
| `js` 7644–7646, `hi` 7649–7656 (`fe=.74, le=1.42, xe=3.55`), `Ki` 7763, `Ei` 7893, web import 7904–7960 ("(Web session)!" 7948), `Pt` 8075, `Oi` 8110–8136, manual clear 8170–8171, Demo Speech 8193, `onSpoutAck` 8428, capture aspect 8496–8498, hotkeys 8583–8623, teardown 8633–8634, QA hooks 8637–8944 (`loadCustomManifestForQa` 8787, `getMouthState` 8877, `getToggleSchema` 8889, `getMemoryInfo` 8906, `getStats` 8921–8944), frame loop `fo` 8966, rAF 9022, boot catch 9024–9026 | line-content match | all present |
| Main process: magics 74–75, `autoApprove` 644, frame handler 1453–1512, port chain 1540, `copyFileBounded` ~986–1011, protocol handler 1081–1110, stdout handler 733–786 (types ready/resized/mode/stats/renamed/error only), depth caps 1014–1015 (≤4) / 1201 & 1244 (≤6) | `.orig` line-content match | all present |
| Vendor: `lh=1006` :15, `ch=1008` :16, `oh=1001` :14, `dh=""` **:19**, `Rt="srgb"` :20, export bindings :15058 (`export {` keyword :15057), factor table 12826–12841, mediapipe "1.3.0" :3154 | line-content match | present (one reconciliation-side off-by-one: "dh :20" → REG-4) |

The audit's own two self-corrections were confirmed: `Mi()` = 7322 (audit sample said 7333 —
audit off by 11), `Un` = 7384 (audit said 7383 — off by 1). The reconciliation's corrected values
are right.

## 2. Remaining citation drift found (not covered by the reconciliation)

Eight stale or inconsistent anchors remain in docs 08/10/12; full table and verified actual
values in `regression-findings.md` REG-1. Notably, two of them (web-import handler 8183–8240 in
doc 08 §2; capture-aspect 8623–8627 in doc 12 #6) are verbatim entries from the original audit's
AUD-M8 sample table of *known-wrong* citations, corrected elsewhere but not in these docs. One
(`Ki()` 7689–7744 in doc 10 §2) makes the corpus internally inconsistent (docs 03/04/06 cite
7763–7800 for the same builder).

These drift sites sit **outside** the ≈7300-range rule of thumb as well (doc 10's badge cite
8163–8170 → 7967 and web-cite residue at 8237/8183 are in the drifted high range, while doc 10's
7680–7686/7689–7744 misses are low-range errors of 3–74 lines), confirming the reconciliation's
own caveat that its doc-10 verification was block-level rather than line-level — but the caveat
does not cover the doc 08/doc 12 residue at all.

## 3. Claims-vs-citations check

For every corrected citation checked in this audit, the cited construct exists at the cited line
**and** supports the associated technical claim (formulas, constants, class roles, behavior). No
case was found where a re-anchored citation exists but points at code that does not support the
claim. The stale anchors in §2 are the only failures; in each case the technical claim itself was
independently verified as true — only the pointer is wrong.

## 4. Coverage statement

- Verified line-by-line: all anchors in the reconciliation's re-anchoring list; all citations in
  docs 03, 04, 05, 06, 07, 09, 11, 12 (except doc 10's UI element-ID micro-anchors inside the
  7967–8260 wiring blocks, which were sampled, not exhaustively enumerated — consistent with the
  reconciliation's declared block-level confidence for that region).
- Not re-verified: citations inside `audit/` (immutable historical record; its renderer samples
  were the subject of AUD-M8 and were dispositioned above), and `work/beautified` internal
  re-beautification stability (out of scope; `.orig` copies re-verified byte-identical).