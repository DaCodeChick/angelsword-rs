# Independent Technical Research Audit — AS Adventurer CutieLab v1.0.0

**Auditor role:** research-auditor (independent; prior researcher's findings treated as claims).
**Audit date:** as recorded by file mtimes / git (audit written after baseline commit).

## Audited research baseline

| Item | Value |
|---|---|
| Repository | `~/Documents/GitHub/angelsword-rs` |
| Audited commit | `46d3178727a712338975f68ea1cdab0258da7794` ("Document CutieLab distribution research", 2026-12-16) |
| Working tree at audit start | clean (`git status --porcelain` empty) |
| Research corpus | `research/00-index.md` … `research/14-research-summary.md` (15 documents, 855 lines) |
| Supporting artifacts | `work/beautified/*` (9 files), `work/analysis/*` (3 files) |
| Reference distribution | `~/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64` (432 MB, 187 files) |

The reference distribution, the research corpus and the supporting research artifacts were treated as
**immutable**; this audit only read them. All audit artifacts live under `audit/` (this directory),
with reproducible tooling in `audit/tools/` and extracted evidence in `audit/artifacts/`.
No reference binary or script was executed; no application code was developed; no recommendations
about implementation were made.

## Scope note: resources/ vs. the complete distribution

The original research assignment designated `resources/` as the reference root, but the completed
research (docs 00–14) demonstrably **expanded scope to the entire distribution**: doc 01 inventories
the top-level Electron payload (launcher exe, Chromium/DirectX/Vulkan DLLs, locale packs, resource
packs, license files, README), doc 02 covers Electron/Chromium/PyInstaller/CPython licensing, and
docs 00/12 record distribution-level observations (`.DS_Store` residue, the stray `resources/`
artifact, unsigned-exe/SmartScreen note). This audit therefore covers the **complete distribution**,
matching the expanded scope actually practiced, and documents the difference here as required.

## Methodology

1. Baseline capture; inventory of reference and corpus (187 reference files; 15 docs).
2. Independent re-derivation of evidence-integrity claims: asar↔extracted equivalence
   (SHA-256 over all 79 entries, own parser — `tools/asar_verify.py`), `.orig` byte-identity,
   beautification semantic preservation (whitespace-stripped token-stream comparison —
   `tools/token_compare.mjs`), version strings (exe strings, package.json, three revision),
   PyInstaller cookie/CArchive/PYZ static parse (`tools/pyinstaller_extract.py`), frozen-module
   constant extraction via 3.14-compatible marshal (`tools/frozen_module_diff.py`, run with
   `/opt/homebrew/bin/python3.14`), PE header inspection (subsystem, Authenticode directory).
3. Claim extraction and verification for every research document against primary evidence
   (see `03-claim-verification-matrix.md`). Renderer citations were re-located in the committed
   `work/beautified/index.beauty.js` (9,026 lines); a stratified citation-accuracy sample was taken
   (see finding AUD-M8).
4. Independent mathematical recovery of: spring integrator and physics system; base-layer vertex/
   fragment shaders including blending, mask stack and multi-view atlas morph; procedural mouth
   shader structure; angle-rig evaluation; tracking mapper curves; MediaPipe blendshape and head-pose
   extraction; FFT viseme classifier; camera system; frame loop (see `04-mathematical-verification.md`).
5. Cross-document consistency analysis (`06-cross-document-discrepancies.md`), reassessment of the
   19 defect observations and the unresolved-findings list (`07-unresolved-and-defect-reassessment.md`),
   reliability assessment (`08-reliability-assessment.md`).

Static-analysis limitation: no runtime execution was performed (consistent with the research's own
constraint and the audit's scope restrictions). All findings are static; anything requiring runtime
confirmation is classified Unresolved/Ambiguous explicitly.

## Coverage matrix (what was and was not examined)

| Subsystem / artifact | Examined | Method | Result |
|---|---|---|---|
| app.asar ↔ extracted/ equivalence | yes | independent asar parse + SHA-256 all 79 entries | Confirmed (79/79) |
| work/beautified/*.orig vs originals | yes | byte comparison (cmp) | Confirmed (6/6 identical) |
| Beautification semantics | yes | whitespace-stripped char-stream equality (strings/regex/template aware) | Confirmed whitespace-only |
| work/analysis/inventory_full.txt | yes | compared against `find` (187 files) | **Incomplete** — 55 locale files absent (AUD-M10) |
| work/analysis/asar_files.json | spot | structure check | consistent |
| Electron/Chromium versions | yes | strings in launcher exe | Confirmed 45.7.0 / 156.0.8078.129 |
| Unsigned launcher exe | yes | PE data-directory 4 (certificate) empty | Confirmed unsigned |
| spout_sender.exe PyInstaller structure | yes | cookie + CArchive TOC + PYZ parse | Confirmed (doc values exact); PYZ-membership claim corrected (AUD-L4) |
| Frozen spout_sender module vs .py source | yes | marshal load (3.14) + per-function constant/name comparison | Strongly consistent; resolves unresolved #1 (see `07-unresolved-and-defect-reassessment.md`) |
| SpoutGL wrapper semantics | partial | dist-info, delvewheel shim, pybind11 signature strings | sendImage bool-flag name not statically determinable (AUD-M6) |
| main.cjs (1,564 lines) | full read + targeted re-reads | window/IPC/import/spout/security | matches docs; citations exact |
| preload.cjs, vbridgerServer.cjs | full/constant-level | channels, limits, ports | matches docs |
| scripts/spout_sender.py | full read | protocol, loop, error paths | matches docs (naming/regex nuances noted) |
| Renderer bundle (9,026 beautified lines) | targeted deep reads of all subsystems claimed by docs + citation sampling | — | behavior claims mostly confirmed; several math/label errors (findings) |
| three-vendor chunk | constant/export decoding + revision | export-table mapping | r172 confirmed; constant decoding used to falsify filter/colorspace claims |
| mediapipe-lazy chunk | targeted | options proto, version string | "1.3.0" present (resolves unresolved #2) |
| dist/index.html, CSS | targeted | UI ids, resolution options, OBS text | matches docs |
| Assets (manifest, 39 parts, 5 scene planes, branding, MediaPipe model/WASM) | yes | manifest ↔ parts set-difference; sizes | 39/39 confirmed; scene planes confirmed |
| Procédural mouth SDF shader (≈365 lines GLSL) | structural + constants | uniform/comment/evalLipCurves checks | docs' descriptive summary accurate; equations not documented (inherent limitation) |
| Runtime behavior | no | — | out of scope (no execution), same limitation the research declares |

## Working-tree note (post-baseline, non-audit)

At audit completion, `git status` showed four **uncommitted, un-by-audit** working-tree edits:
absolute paths replaced with `~`-relative paths in `research/00-index.md`,
`research/01-distribution-inventory.md` and `research/14-research-summary.md`, plus one added line
`audit/artifacts/` in `.gitignore`. These edits predate or accompany the audit setup and were **not**
made by the audit; they were left untouched and are reported here because the research corpus is
nominally immutable. `research/00-index.md`'s reference-root line is thus cosmetically altered in
the working tree relative to the audited commit `46d3178`; all audit citations refer to the
committed (baseline) versions. No commits or pushes were made.

## Deliverable index

- `01-evidence-integrity.md` — distribution inventory verification, artifact verification.
- `03-claim-verification-matrix.md` — per-document claim classifications.
- `04-mathematical-verification.md` — recovered equations, byte layouts, test vectors.
- `05-findings.md` — all findings with severity and precise evidence.
- `06-cross-document-discrepancies.md` — corpus-internal inconsistencies.
- `07-unresolved-and-defect-reassessment.md` — 7 open + 19 defect observations reassessed.
- `08-reliability-assessment.md` — final assessment.
- `tools/`, `artifacts/` — reproducible tooling and extracted evidence.