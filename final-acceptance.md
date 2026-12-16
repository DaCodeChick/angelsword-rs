# Final Acceptance Verification — AS Adventurer CutieLab v1.0.0 Research Corpus

Targeted acceptance verification of the final correction pass against the four blocking
conditions established by the previous closure audit. Not a comprehensive audit; regression
scope limited to the correction diff and directly affected claims.

- **Audited revision:** `c16bea6` ("Apply final research correction pass"), clean working tree at start.
- **Comparison baseline:** `49bf5cf` ("Add independent closure audit reports").
- **Diff extent:** `AGENTS.md` (one clause), 9 research docs (00, 03, 06, 07, 08, 09, 10, 12, 13),
  and new `final-corrections/` deliverables. Nothing else changed (`git diff --name-status` verified).

## Verification methodology

Every changed claim was re-verified against primary evidence independent of the correction
record: line-level reads of `work/beautified/index.beauty.js` and `three.beauty.js` at each new
anchor; re-read of class `$e` (3172–3186), the spring inventory (3189–3223) and `tn.update`
(3251–3264); an independently written introspection script
(`work/final-acceptance/verify_reg3_reg5.py`, marshal deserialization + `compile()` comparison —
no reference code executed); entry-by-entry recount of both closure matrices; grep sweeps for
stale anchors, withdrawn framings and privacy patterns; byte-identity spot checks and inventory
recount against the reference distribution; `git status`/diff review for record integrity.

## Blocking condition results

### 1. REG-1 / AUD-M8 — eight renderer citations — **PASS. AUD-M8 can be closed.**

All eight replacement anchors independently located and read in context; each contains the
complete cited construct and supports its claim:

| Citation | Verified content at anchor |
|---|---|
| 08 §2 web import 7904–7960 | 7904 `const n = Array.from(de.files \|\| [])`; handler runs to ≈7952 |
| 12 #6 capture aspect 8496–8498 | 8498 `g.resize(y, n, x), B.aspect = n / x, B.updateProjectionMatrix()` |
| 12 #16 web session 7948 | `` Vt(`Loaded "${F.name\|\|T}" (Web session)!`) `` |
| 10 §1 drawer badges 7967 | `btn-spout-badge`/`btn-vbridger-badge` click wiring |
| 10 §1 splash 7868–7876 | 58/92/100 % progress labels; `Math.max(250, 1650 - n)` at 7874 |
| 10 §2 `Ki()` 7763–7800 | 7763 `function Ki(n) {`; body runs to 7786 |
| 10 §2 mute thresholds 7689 | `L.muted \|\| n === 0 ? "🔇" : n < 45 ? "🔉" : "🔊"` |
| 10 §4 `getStats()` 8921–8944 | 8921 `getStats() {`; block closes at the `asCutieLabRuntime` alias 8944; `appName: "AS Adventurer CutieLab"` at 8924 |

Grep sweep: **none** of the eight stale anchors (both dash forms) remains anywhere in
`research/`; the only `8163` hit is an explicit historical correction note in doc 03. The
`Ki()` anchor is now uniform (7763–7800) across docs 04/06/10. The reconciliation residue is
disclosed via a correction note in `final-corrections/correction-record.md` without altering the
immutable historical record — an acceptable and arguably preferable mechanism.

*Informational observations (no action required; inherited from the closure audit's own
tabulated values):* the 7904–7960 and 7763–7800 ranges are over-inclusive at the tail (they
contain the full cited construct plus adjacent handler/function lines); the correction record's
phrases "handler body through 7960" and "matches docs 03/04/06" for `Ki()` are slightly
imprecise (doc 03 does not cite `Ki()`; uniformity is across 04/06/10). Neither affects any
research-corpus claim.

### 2. REG-2 — spring field inventory — **PASS.**

Re-read of `$e` (3172–3186): declared fields `value`, `velocity` (via `u(this, …)`);
`stiffness`/`damping`/`maxAbs` assigned in the constructor; `step(e, t, s = 0)` takes target as
its first parameter — no `target` field. Doc 06 §1 now states this correctly, showing the
`step(target, dt, s)` signature. The 35-spring inventory is intact (`new $e(` count = 35, all
within 3189–3223) and the integrator pseudocode (dt clamp 0.033, semi-implicit Euler,
±maxAbs clamp with `velocity ×−0.22`, `kick` adds to velocity) is unchanged and matches source.

### 3. REG-3 — frozen-helper evidence statement — **PASS.**

Doc 13 #1 now states the host marshal **does** load the frozen 3.12 code object; the blocker is
the absence of a faithful 3.12 disassembly. Five evidence levels are explicitly distinguished
(deserialization/introspection/structural equivalence Verified; opcode-level Unresolved;
execution compatibility never tested). No equivalence guarantee beyond the evidence is made.
Independently reproduced this pass (CPython 3.15.3, deserialization + introspection only):

- frozen load via `marshal.loads` succeeds (raw code object, no pyc header);
- 8 frozen vs 9 live functions; live-only = `<module>.__annotate__`; `co_names` set-equal for all shared functions;
- frozen-only scalars {4, 16, 64, 80}, live-only {2} — and the live-only 2 occurs exclusively in `__annotate__`;
- frozen `main` stats-key tuple: **9** strings, exactly equal to the shipped source's stats dict; `message` belongs to the separate `('type', 'message')` tuple;
- both protocol magics (0x43544C42, 0x4354434D) present in frozen and live constants.

All four frozen-only scalars are source-attested literals in `resources/scripts/spout_sender.py`:
`16` = header read (line 165), `4` = bytes-per-pixel (218), `80` = GPU-name cap (63),
`64` = sender-name cap (48, 69).

### 4. REG-7 / D-8 — blink-driven jiggle kicks — **PASS. D-8 can be closed.**

Verified verbatim at `tn.update` (3251–3264): dt clamp 3252; nine finite-difference rates
`rate = (current − prev)/dt` at 3254–3262 for head yaw/pitch/roll, `walkX`, root Y, gaze X/Y,
eye-open L/R, with prev-state refreshed at the end of the same block; line **3263** (single line,
not "3263–3264" as the closure audit range suggested — the correction record's clarification is
correct; 3264 is `let se = 0;`) contains, per side:
`c > .72 && L > 3.5 → lashBncL.kick(Math.min(3.5, L*.28)), clJigY.kick(Math.min(2.8, L*.22))`
and `r > .72 && E > 3.5 → lashBncR.kick(…), clJigY.kick(…)` — thresholds, `Math.min` caps,
0.28/0.22 multipliers, `>` operators, per-side evaluation and the both-sides `clJigY` impulse all
match. Doc 06 §2 carries a complete bullet (rates, trigger, formulas, affected fields); doc 03 §2
`tn` row references it (3254–3263). **Docs 03 and 06 are consistent.** The feedforward
finite-difference terms are also now documented, discharging every item D-8 enumerated.

## Non-blocking corrections

- **REG-4:** verified — `three.beauty.js:19` is `const dh = ""`, `:20` is `Rt = "srgb"`.
  Correction note recorded; historical reconciliation artifacts unaltered. ✔
- **REG-5:** reproduced as above; docs 00/09/13 now carry the source-attested representational
  characterization; the "possibly a different source revision" framing is gone from `research/`
  (grep-verified) while opcode-level Unresolved status is preserved. ✔
- **REG-6:** verified — `pigtailLSpring (86, 6.2, 2.1)` at 3202, `pigtailRSpring (84, 6.1, 2.1)`
  at 3203; exact anchors added to doc 06 §1; historical note recorded. ✔
- **INFO-1:** doc 07 §5 now attributes the `< 0.1 → "closed"` hysteresis to the smoothed viseme
  maxima. Source: 7283 computes `Math.max(smoothA…smoothU)`; the `L < .1` test is on 7284 — the
  7283 anchor points at the smoothed-maximum line, consistent with existing micro-anchor
  practice. ✔
- **INFO-3:** `audit/tools/frozen_module_diff.py` lines 7–8 confirmed to contain literal `~/…`
  strings (non-expanding in Python); historical tooling not modified; `AGENTS.md` now explicitly
  requires runtime path expansion (`pathlib.Path.expanduser()` etc.) — consistent with the
  project's operating requirements. ✔
- **Administrative recount:** matrix entries counted individually — H1–H3 (3) + M1–M5, M7,
  M9–M11 (9) + L1–L16 (16) + I1–I7 (7) = **35 Closed**, + M6 Closed with limitation, + M8
  Partially closed = 37. The matrix summary's "Closed: 34" is confirmed as an arithmetic slip
  against its own enumeration; every individual entry agrees with 35/1/1. ✔

## Closure totals (independently verified)

- **Findings after this pass:** 35 + AUD-M8 = **36 Closed, 1 Closed with limitation (AUD-M6),
  0 Partially closed, 0 Open, 0 Regressed, 0 Superseded — 37 total.** Matches the expected
  post-AUD-M8-closure totals.
- **Cross-document discrepancies:** with the blink-kick omission removed (and the finite-difference
  terms documented), **all 8 (D-1…D-8) are Closed.**

## Regression check

No material new inaccuracies introduced. The only new imprecisions found are the two
informational wording/range notes under condition 1, both inherited from the closure audit's own
tabulated values and confined to `final-corrections/` phrasing — not research-corpus claims.
Legitimate unresolved items (SpoutGL boolean semantics, MediaPipe matrix layout, frozen-helper
opcode identity, model/file provenance, ESC file, extractor path, all runtime behavior) remain
accurately characterized as unresolved in docs 00/13. Historical `audit/`, `reconciliation/` and
`closure-audit/` records are byte-unchanged (diff-verified); corrections to historical wording were
recorded in `final-corrections/correction-record.md` rather than by editing history.

## Privacy and integrity verification

- **Reference distribution:** unchanged — 187 files / 452,242,169 bytes recount matches the
  inventory artifact exactly; spot-checked byte-identity of the renderer bundle and `main.cjs`
  against their verbatim `.orig` copies. No reference binary or script executed; the frozen
  bytecode was analyzed by marshal deserialization and code-object introspection only.
- **Repository:** `git status` clean at start and end except the new `work/final-acceptance/`
  scratch directory and this report; no commit, no push performed.
- **Privacy scan:** `final-corrections/`, all nine modified research docs, and `AGENTS.md` scanned
  for personal account names, home-directory identifiers, absolute personal paths and email
  patterns — clean. This report and the scratch verification script use only `~/`-relative or
  repository-relative paths.

## Remaining legitimate evidentiary limitations (unchanged, honestly scoped)

1. Frozen-helper opcode-level identity — requires a faithful 3.12 disassembly; deserialization,
   introspection and content-level equivalence are Verified.
2. SpoutGL `sendImage` boolean semantics — pybind11 signature not statically recoverable.
3. MediaPipe 4×4 matrix layout attestation.
4. `face_landmarker.task` / ESC-file provenance; unshipped `[H-1]…[L-4]` audit tags.
5. Machine-dependent Python-vs-PowerShell extractor path.
6. All dynamic/runtime behavior — nothing was executed anywhere in this project.
7. Procedural mouth SDF visual completeness — source recovered, runtime unobserved.

## Final acceptance verdict

## **Accepted — validated research baseline.**

All four blocking acceptance conditions are satisfied with primary-evidence verification: AUD-M8
and D-8 are closed (36 Closed + 1 Closed with limitation of 37 findings; 8/8 discrepancies
closed), no material regressions were introduced by the correction pass, historical records and
the reference distribution are intact, and all new artifacts pass privacy verification. The
remaining unresolved items are legitimate, accurately scoped static-analysis boundaries and do not
withhold acceptance.