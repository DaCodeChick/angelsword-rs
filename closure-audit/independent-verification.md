# Independent Verification of Reconciliation Discoveries

Primary evidence gathered during this closure audit for the reconciliation's own discoveries and
the assignment's focus areas. All line numbers are in `work/beautified/index.beauty.js` unless
stated. Nothing from the reference distribution was executed.

## 1. Spring inventory — confirmed 35, not 33

Enumerated every `new $e(` instantiation in the `tn` constructor: **35 occurrences, lines
3189–3223 inclusive**, each bound to a named field via `u(this, "<field>", new $e(k, c, mx))`:

`bhMidX(86,8.8,1.8) bhTipX(54,5.6,2.2) bhMidY(110,9.5,1.4) bhTipY(72,6.4,1.8) slLMid(115,9.2,1.6)
slLTip(68,5.8,2.1) slRMid(112,9,1.6) slRTip(65,5.6,2.1) bgMid(175,13.5,1) bgTip(118,9,1.3)
bgY(165,11.5,1.1) ahogeXSpring(148,5.8,2.4) ahogeYSpring(165,6.4,1.8) pigtailLSpring(86,6.2,2.1)
pigtailRSpring(84,6.1,2.1) pigtailYSpring(104,7,1.6) tieSpring(112,7.2,1.6) irisJigX(260,14,.45)
irisJigY(260,14,.45) clJigX(210,10.5,.65) clJigY(210,10.5,.65) lashBncL(340,14,.4) lashBncR(340,14,.4)
earL(150,9.2,1.6) earR(150,9.2,1.6) wingL(88,6.8,1.8) wingR(88,6.8,1.8) capeletX(88,8.5,1.5)
capeletY(115,8.8,1.4) pouchX(64,5.4,2) pouchY(105,7.2,1.5) skirtX(78,7.6,1.6) skirtY(110,8,1.4)
bodyYaw(38,10.5,.9) bodyRoll(42,11.2,.9)`

- The original audit's range 3189–3221 / count 33 excluded `bodyYaw` (3222) and `bodyRoll` (3223).
  The reconciliation's correction to **35** is verified correct; the corrected docs 03/06/14 all
  state 35 and doc 06 §1's "full set" enumeration matches the field list above item-for-item
  (35 names; its grouped description covers all of them).
- **Constructor semantics** (3172–3186): `constructor(e=120, t=12, s=2.2)` stores
  `stiffness/damping/maxAbs`; declared fields are `value` and `velocity` only (no `target` field —
  see REG-2). `step(target, dt, s=0)`: `h = min(dt, .033)`;
  `acc = (target−value)·stiffness − velocity·damping + s`; `velocity += acc·h; value += velocity·h`;
  on `|value| > maxAbs`: clamp to `±maxAbs`, `velocity *= −0.22`. `kick(v)`: `velocity += v`.
  Doc 06 §1's pseudocode matches this exactly.
- **Timestep constraint**: only the 0.033 s clamp inside `step` (plus the frame loop's own
  `[0.001, 0.05]` dt clamp at 8971). No substepping.
- **Velocity reflection**: `−0.22` restitution confirmed verbatim; a numeric excursion test
  (target 10, k=120, c=12, maxAbs=2.2, h=0.016) drove `value` past the bound at step 3 and the
  clamp+bounce branch engaged as documented.
- **Test vector reproduced**: `$e(86, 6.2, 2.1)` from rest, `kick(4.4)`, `step(0, 0.016)` →
  `v = 3.9635`, `x = 0.0634` — matches audit 04-math §4 to 4 decimal places.

## 2. Frozen-helper equivalence — structure verified; residual claim refined

Method: `marshal.loads` of `audit/artifacts/spout_sender_frozen.pyc` (the file is a direct marshal
dump; loads at offset 0) on host CPython 3.14.11 (and 3.15.3), vs `compile()` of the shipped
`resources/scripts/spout_sender.py`. Code-object introspection only; nothing executed.
Reproducible script: `work/closure-audit/verify_frozen_helper.py`.

- **Function sets**: frozen = 8 code objects; live = 9; the sole difference is
  `<module>.__annotate__`, present only in the live compile — a host-interpreter (≥3.14) artifact,
  as the reconciliation states. ✓
- **`co_names`**: set-equal for all 8 shared code objects. ✓
- **Protocol magics**: `1129595725` (0x43544C42) and `1129598018` (0x4354434D) present in the
  frozen `<module>` constants. ✓
- **Residual scalars**: frozen-only `{16, 80, 64, 4}` (in `main`, `query_gl_renderer`,
  `sanitize_sender_name`), live-only `{2}` (inside `__annotate__`). **All frozen-only scalars are
  attested literals in the shipped source**: `16` = `read_exact(stdin, 16)` header size; `4` =
  `w*h*4`; `80` = GPU-name `[:80]`; `64` = sender-name length cap (`{1,64}` / `[:64]`). The
  live-only `{2}` is inside the host-artifact `__annotate__`. The reconciliation's "scalar diffs
  unexplained" is therefore conservative: every difference has a source-level explanation
  (compiler constant-folding representation differences between 3.12 and the host compiler).
- **Stats-key tuple**: the frozen `main` carries the stats-dict keys as one tuple constant
  `('type','senderName','width','height','fps','framesSent','gpuName','gldxReady','cpuShare')` —
  **9 strings, exactly equal to the shipped source's stats dict** (spout_sender.py lines ~248–258).
  The live 3.14 compile does not emit that tuple; the same strings appear as individual constants.
  The reconciliation's "10-string tuple difference (stats-dict keys)" counts one extra string
  (`message`, which belongs to the error/warn dict tuple `('type','message')`, not the stats dict),
  and the doc 00/09/13 phrasing "only partially resolvable" overstates the residue: at
  content level the key sets are identical; the difference is representational. This does **not**
  disturb the honest Unresolved status of *opcode-level* identity (no 3.12 disassembler), but the
  "possibly a different source revision" hypothesis loses its last content-level support: no
  string, name, or (source-attested) scalar difference remains. See REG-5.
- **Documentation check**: docs 09 §1 / 00 / 13 #1 state equivalence at name/structure level as
  Verified and opcode identity as Unresolved — they do **not** overstate equivalence. One factual
  error in doc 13 #1 ("the host marshal cannot load 3.12 bytecode") is contradicted by the
  reconciliation's own method and by this audit's runs — REG-3.

## 3. Renderer citation corrections

Full results in `citation-verification.md`. Headline: the two audit self-corrections are right
(`Mi()` is at **7322**, `Un` at **7384**; the audit's 7333/7383 were each off), and the large
re-anchoring table in `reconciliation/citation-verification.md` was validated anchor-by-anchor —
all listed class/method/constant anchors are present at the cited lines. The residual problem is
coverage, not correctness of what was changed: several citations in docs 08/10/12 were left at
their stale baseline values, including two that the original audit's sample table had explicitly
identified as wrong (web-import handler, capture-aspect sync).

## 4. Rendering and capture

- **Constant/export decoding** (independently re-derived): `dh = ""` (three.beauty.js:**19**),
  `Rt = "srgb"` (:20), `lh = 1006` (:15), `ch = 1008` (:16), `oh = 1001` (:14); export bindings
  `dh as N`, `lh as a`, `ch as L`, `Rt as k` at three.beauty.js:**15058** (the `export {` keyword
  is at 15057; both citations in the corpus are defensible, the reconciliation's "dh at :20" is
  off by one — REG-4). GL factor table at 12826–12841: `201→ONE`, `204→SRC_ALPHA`,
  `205→ONE_MINUS_SRC_ALPHA`, `100→FUNC_ADD`. ✓
- **NoColorSpace**: part textures `colorSpace = fs` (= `""`) at 242; multi-view atlases likewise;
  backdrop planes `colorSpace: Do` (= `"srgb"`) at 6325; `outputColorSpace = Do` at 7465. ✓
- **Filtering**: base `minFilter = wi` (1008), `magFilter = It` (1006); atlas
  `minFilter = magFilter = It` (1006), `generateMipmaps = false` (372). The corrected docs assign
  these to the right properties. ✓
- **Blend factors**: material at 257–262 uses FUNC_ADD; color `SRC_ALPHA / ONE_MINUS_SRC_ALPHA`;
  alpha `ONE / ONE_MINUS_SRC_ALPHA` — straight-alpha source over premultiplying accumulation, as
  doc 04 §2 now states. ✓
- **Premultiplied/straight targets & un-premultiply**: `En` renders `rtPremul` with clear alpha
  `includeScene ? 1 : 0`; blit shader `Tn` (6413–6424) computes `straightRgb = clamp(t.rgb/t.a)`
  with an `a ≤ 0.003 → transparent` guard into `rtStraight`; selection
  `rt = includeScene ? rtPremul : rtStraight ?? rtPremul` (6565). ✓
- **Frame capture/transport ownership**: renderer owns `ipcInFlight` (set at both send sites
  6578/6581, cleared only by `onFrameAck` ← `spout:ack`); main owns `spoutWriteInFlight` (set
  before `stdin.write`, cleared in the write callback, then acks). ✓
- **Copying/buffer reuse**: main reuses `spoutPacketBuf`, rewriting the 16-byte header and
  `buf.copy(spoutPacketBuf, 16)` every frame; upstream copies: GPU readback into `pixelBuf`,
  IPC structured clone. "Buffer reuse, not zero-copy" is accurate. ✓
- **Frame-drop & ack**: every early-return path in the main frame handler (unwritable/in-flight,
  bad payload, bad dims, bad buffer type, wrong length) calls `ack()` first. ✓
- **250 ms stale bypass**: `if (this.ipcInFlight && l - this.ipcSentTs < 250) return;` (6556). ✓
- **Target-FPS constraint**: `targetFps = 60` (6442); gate `l - lastSendTs < (1000/max(15,targetFps))·0.92`
  (6557–6558) ≈ 15.33 ms → ≈65 fps ceiling. Docs' "≈16.7 ms nominal / ≈65 fps" statements are
  consistent (1000/60 = 16.67 ms nominal interval; ×0.92 gate). ✓
- **PBO readback latency & zero-frame recovery**: double-buffered `pbos[2]` with
  `pboReady` gating — frame N read into `pbo[f]`, frame N−1 retrieved from `pbo[y]` (one-frame
  latency); `zeroPboFrames >= 15` → `pboBroken`, buffers deleted, permanent synchronous
  `readRenderTargetPixels` fallback; `hasVisiblePixels` gate before counting. ✓

## 5. Tracking and animation

- **Head pose**: see finding matrix AUD-H1 — all assignments, signs, fallback and output scales
  verified at 7062–7078; matrix-layout question honestly Unresolved (doc 13 #9).
- **Sensitivity ordering**: verified at 6015–6040 (÷22/16/30 FB-key-only at alias time;
  `H(X·Ae)` sensitivity inside shaping; mirror sign then clamp). ✓
- **Eye curve**: `x≤.14→0; smoothstep((x−.14)/.5); clamp(1+(x−.64)·.34, 1, 1.14)` verified at
  5975–5982 with the `clamp(x, 0, 1.25)` pre-clamp at the call site. ✓
- **Brow mapping**: deadzone `max(0, down−.04)/.96`; `innerUp·0.65 + outerUp·0.7 − down′·1.55`;
  furrow sensitivity 0.2–2.5 applied to negative values only; `browFurrow = max(directed, (p+k)/2)`
  — verified at 6055–6101, matching doc 07 §6. ✓
- **Mic classifier**: full formula set, edge cases, tie order, smoothing rates (30/18 open; 22/18
  visemes; 16 form; 9 nod), `jawOpen = smoothOpen·0.9`, `<0.1 → closed` hysteresis, gain 1.45,
  bin width `sampleRate/fftSize` — all verified at 7123–7300 (see AUD-M7 row). ✓
- **Demo Speech**: chain verified (8193 → 8973 → 1356–1362); only active when `!isReceivingLive`;
  mic override additionally requires `!manualOverride` (8976) — as documented. ✓
- **Hotkeys**: dispatch order and both maps verified (8583–8623), including `"-": "despair"` (8592)
  and `bi` Shift+digit basics (`Digit1: "wink"` … at 3350). ✓
- **Bundled-avatar hardcodings**: `irisAvgRgbRef [86,50,38]` (3800, default re-applied 4109);
  eyebrow renderOrder `10 + 41.5` (4571); `back_hair` rim comment (192). ✓
- **Jump state machine**: `jumpVy = isFullAnime ? 1.36 : 1.62` (4821), gravity 7.8, crouch 0.11 s,
  impulses −0.55/+1.65/−1.95 — verified at 4819–4828. ✓

## 6. Evidence and inventory

- **Distribution inventory**: independently recounted with `os.walk`+`lstat`: **187 files /
  452,242,169 bytes**; the regenerated `work/analysis/inventory_full.txt` matches the live tree
  exactly (no missing entries, no extra entries, no size mismatches), includes all 55 `locales/`
  files, and its provenance header correctly identifies the superseded listing and Git recovery
  point (`bceba53`). ✓
- **`.pyd` count**: 9 (8 stdlib + `_spoutgl.cp312-win_amd64.pyd`), names match doc 01 §2. ✓
- **ESC file**: `resources/` contains a 0-byte file whose name is the single byte `0x1B`
  (`cat -v` → `^[`). ✓
- **PYZ/CArchive**: `audit/artifacts/pyz_toc.txt` contains 112 modules, `spout_sender` absent;
  SpoutGL×3 present. The CArchive-entry attribution (typeFlag `s`, 6,179 B) is taken from the
  audit's parse; the .py-side `sys.frozen` branch corroborating a frozen entry-point script was
  re-read. ✓
- **Versions**: ws `8.23.1` (node_modules/ws/package.json); tasks-vision `"1.3.0"` at
  `mediapipe.beauty.js:3154` (`k(e, 4, Be("1.3.0"))`); bundle sizes 305,562 / 467,083 / 144,857 /
  13,860 B match doc 01; beautified bundle is 9,026 lines. ✓
- **Provenance of supporting artifacts**: `.orig` copies byte-identical (six `cmp` runs);
  regenerated inventory clearly marked as derived with method + date; audit artifacts untouched. ✓

## 7. Finding-count reconciliation (reconciliation's own arithmetic)

- Total findings **37** = H3 + M11 + L16 + I7 — matches `audit/05-findings.md` enumeration. ✓
- Dispositions: 33 accepted (incl. accepted-&-expanded) + 4 partially accepted (H2, L12, M6, M11)
  + 0 rejected = 37. ✓
- Broad "Incorrect-classified" count **20** (3 High; 6 Medium incl. mixed M4; 11 Low) — reproduced
  by scanning `audit/05-findings.md` classification strings. ✓
- Narrow "14 (3H/5M/6L)" from `audit/08` — the reconciliation's reconstruction is plausible but
  internally strained (M3 is labeled "Incorrect + Omitted", not bare "Incorrect"; the reconciliation
  itself footnotes this). Both readings are transparently recorded in `final-assessment.md` §3 and
  the audit files were left unmodified. The counting convention is now explicit, which satisfies
  the anti-conflation requirement; the original audit's own table remains slightly under-explained
  but immutable. Assessment: **acceptable, convention documented**.