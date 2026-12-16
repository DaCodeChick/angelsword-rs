# 08 — Overall Research Reliability Assessment

**Audit baseline:** commit `46d3178727a712338975f68ea1cdab0258da7794`, clean tree (see
`baseline.txt`). Subject: AS Adventurer CutieLab v1.0.0 Windows x64 distribution (187 files,
432 MB, immutable) + 15-document research corpus (855 lines) + `work/` artifacts (treated as
candidate evidence, independently verified before use).

## 1. What the research got demonstrably right

- **Evidence hygiene is strong.** Every load-bearing artifact was independently reproduced:
  extracted/ ≡ app.asar (79/79 SHA-256), all `.orig.*` files byte-identical to distribution
  originals, beautification whitespace-only (token-stream identity), PyInstaller cookie parsed to
  the byte, Electron/Chromium/three/ws versions confirmed, unsigned launcher confirmed,
  39-layer/39-texture correspondence re-derived, manifest/canvas/anchor values exact.
- **Main-process coverage is excellent.** `main.cjs`, `vbridgerServer.cjs`, `preload.cjs`,
  `spout_sender.py` were read in full by this audit; every substantive claim about them verified,
  with line citations accurate (unlike the renderer bundle). Import security, spawn policy, IPC
  validation, protocol framing, restart/kill lifecycle and the helper's full behavior are
  faithfully represented.
- **Quantitative renderer facts are largely exact.** Spring/wind/twitch/jump/gaze/mouth/band-edge
  constants, UI ranges, blendshape transforms, layer formulas, camera table — all confirmed
  against primary source, most to the decimal.
- **Honest uncertainty management.** The unresolved-findings doc is candid; the research's own
  in-place correction of the part-PNG count is validated; dynamic/runtime claims are consistently
  labeled source-derived rather than observed.
- **One formerly-Inferred item was fully resolved by this audit** (frozen-helper equivalence at
  constant/name/structure level) and one "unlocatable" item was found (tasks-vision "1.3.0").

## 2. Where it fails, and how badly

- **Renderer citation reliability degrades past ≈line 7300** (AUD-M8): a dozen sampled citations
  are off-target by 12–127 lines, so the "[V] line-exact" guarantee does not hold uniformly, and
  line-level re-verification of the second half of the bundle requires locating constructs, not
  offsets.
- **Four substantive technical errors**, all in the renderer half: head-pose field assignment
  (High), spring parameter semantics (High), capture alpha architecture and transport
  characterization (High), sRGB texture claim (Medium). Each is in an area the research explicitly
  marked "Verified exact", so the corpus's self-certification is not fully trustworthy.
- **Two behavioral claims are contradicted by primary evidence** (Demo Speech; hotkey order) plus
  one mislabeled policy ("latest-wins") repeated across five documents without independent basis.
- **Completeness claims are overstated.** "Complete" / "end-to-end" status coexists with multiple
  verified undocumented behaviors (AUD-M5, M7, M9, H3, L13–L16) and an evidence artifact that is
  not complete (AUD-M10). Reading coverage ≠ documentation coverage.
- **A few over-claims of guarantee-level language** ("TOCTOU-safe", "zero-copy") describe
  measured mitigations as proofs.

## 3. Quantitative summary

| Metric | Value |
|---|---|
| Documents audited | 15 / 15 (doc-level), deep line-level pass on the four executable sources |
| Substantive claims checked | ≈190 (see claim matrix) |
| Confirmed | ≈160 |
| Partially confirmed / ambiguous | ≈10 |
| Incorrect | 14 (3 High, 5 Medium, 6 Low severity) |
| Omissions of verifiable behavior | 9 clusters (documented in 05-findings) |
| Unresolved after audit | frozen-bytecode identity; ESC-file origin; audit-tag provenance; .task provenance; SpoutGL bool name; MediaPipe matrix layout semantics; all runtime behaviors |
| Defect observations | 19 reassessed: 15 confirmed, 2 partial, 2 incorrect |
| Unresolved findings | 8 reassessed: 1 substantially resolved, 1 resolvable, 6 correctly retained |

## 4. Reliability verdict

**Overall: Reliable with localized, enumerated corrections required — not suitable as
formula-level reference material without the corrections in `05-findings.md` and
`04-mathematical-verification.md`.**

- **Main-process / protocol / security / packaging research:** high reliability; usable as-is.
- **Renderer quantitative data (constants, transforms, formulas):** high reliability except the
  four areas above; corrected equations in this audit supersede docs 06/07 in those areas.
- **Completeness and self-certification claims:** not reliable as stated; treat "Complete/Verified"
  as "thoroughly sampled, corrections pending" until the High/Medium findings are folded back.
- **Runtime behavior:** nothing in the corpus was executed or observed at runtime; all dynamic
  conclusions inherit that limitation, which the research itself discloses.

No finding rises to Critical: the corpus's central architecture, data-flow and protocol
conclusions survive the audit. The failures are precision failures in the renderer's second half,
concentrated and correctable.

## 5. Required documentation corrections (priority order)

1. `07-tracking-and-input.md` §4 — head-pose formulas, fallback behavior, layout claim (AUD-H1).
2. `06-animation-and-deformation.md` §1 — `maxAbs` semantics, integrator/clamp/bounce, pigtailR
   constants, 33-spring inventory (AUD-H2, AUD-L11, AUD-L12).
3. `09-frame-output-and-spout.md` §5/§7 (+ mirrors in 11/12/14) — transport policy, 250 ms bypass,
   targetFps cap, buffer-reuse-not-zero-copy, capture alpha architecture (AUD-H3, AUD-M5, AUD-M6).
4. `10`/`12` #7 — Demo Speech behavior; `12` #11 hotkey order (AUD-M3, AUD-L7).
5. `04-representation` §2/§6 — NoColorSpace; LinearFilter (AUD-M2, AUD-L2).
6. `03-architecture` §2 — swap An/Yn; `Ua` role (AUD-M1, AUD-L8); port chain + auto-approve
   default (AUD-M9).
7. `00-index`/`01-inventory` — PYZ membership, inventory completeness, pyd count, ESC file,
   magic-label convention (AUD-L4, AUD-M10, AUD-L5, AUD-L6, AUD-L1).
8. Schema additions `cameraPresets`, `baseOpacity`; classifier edge cases; `-`/despair hotkey;
   PBO latency/self-heal (AUD-L13/14/15/10, AUD-M7).
9. Resolve doc 13 items 1–2 as recorded in `07-unresolved-and-defect-reassessment.md`.

## 6. Audit limitations (declared)

- No execution of any reference artifact (by mandate); all dynamic behavior remains Unresolved.
- Bytecode-level identity of the frozen helper not demonstrated (constant/name/structure level only).
- Coverage was a full-document read plus deep verification of all executable sources; shader SDF
  math was structurally verified, not independently re-derived beyond the documented structures;
  `three.beauty.js`/`mediapipe.beauty.js` internals were used only where load-bearing (constant
  decoding, version string).
- The reference distribution, research corpus and `work/` artifacts were not modified; all audit
  outputs live under `audit/`; nothing was committed or pushed.