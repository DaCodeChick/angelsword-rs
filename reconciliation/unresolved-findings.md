# Unresolved Findings (Post-Reconciliation)

Consolidated open items after reconciliation, with the reason each cannot be closed with the
available evidence and what would close it. Mirrors `research/13-unresolved-findings.md` (now
renumbered 1–10) plus items surfaced by this pass. Static analysis only; no untrusted binaries or
scripts were executed.

## 1. Frozen-helper opcode-level equivalence — *partially resolved*
**Established:** identical function sets, identical `co_names`, protocol magics present
(name/structure/protocol equivalence — Verified). The live compile additionally carries
`__annotate__` (host-interpreter artifact, not a source difference).
**Open:** frozen-only scalar constants {16, 80, 64, 4} vs live-only {2}; a 10-string tuple
difference in `main` (stats-dict keys) that deep tuple-folding only partially resolves. These may
reflect compiler-version constant-folding differences, a genuinely different source revision, or
analysis artifacts of using a 3.14 interpreter on 3.12 bytecode — indistinguishable without a 3.12
disassembler.
**Would close:** `dis` comparison under CPython 3.12 on `audit/artifacts/spout_sender_frozen.pyc`
vs the compiled `scripts/spout_sender.py` (no execution of the untrusted exe required).

## 2. ~~tasks-vision exact version~~ — *resolved*
`"1.3.0"` string at `mediapipe.beauty.js:3154`, consistent with `^1.3.0`. Residual nuance only:
the string is the sole version marker; it does not cryptographically attest the npm build.

## 3. Stray 0-byte ESC-named file under `resources/` — *unresolved (characterized)*
Name = single byte `0x1B`; content empty. Most plausibly a packaging artifact (consistent with
`.DS_Store` macOS residue), but no evidence ties it to any behavior.
**Would close:** build-system archaeology outside the distribution (not available).

## 4. `face_landmarker.task` provenance — *unresolved*
No embedded version/checksum in-distribution; usage is consistent with Google's standard
blendshapes+matrix FaceLandmarker, but variant/revision is unattested.
**Would close:** checksum comparison against a published Google model corpus (out-of-distribution
evidence).

## 5. Security-audit tags `[H-1]…[L-4]` — *unresolved*
The referenced "Independent Pre-Release Security Audit" is not shipped; remediation status of
tagged findings cannot be verified from artifacts alone.

## 6. Extractor path reachability (Python vs PowerShell) — *unresolved*
Machine-dependent; both paths exist and are source-verified, but which is taken on typical user
machines cannot be determined statically.

## 7. Runtime-behavior claims — *standing caveat*
No dynamic behavior was observed anywhere in this research. Spring feel, actual Spout FPS under
load, MediaPipe FPS, GPU/CPU delegate selection, and OBS-side compositing results remain
source-derived/inferred.

## 8. SpoutGL `sendImage` boolean semantics — *unresolved (new, from AUD-M6)*
The renderer's `invert=true` + bottom-up `glReadPixels` rows are Verified; whether
`_spoutgl.cp312-win_amd64.pyd` consumes or re-flips them is not statically recoverable (pybind11
signature not embedded in recoverable form). End-to-end vertical frame orientation therefore
cannot be asserted.
**Would close:** executing the binding under Windows with a known test pattern (out of scope), or
SpoutGL upstream source matching the 0.1.2 wheel's build commit.

## 9. MediaPipe 4×4 matrix layout attestation — *unresolved (new, from AUD-H1)*
The angle formulas are Verified as written; whether `.data` is row- or column-major (the usual
Eigen assumption) is not attested in-distribution, so the physical yaw/pitch/roll correspondence of
`FaceAngleX/Y/Z` is inferred, not proven.
**Would close:** a runtime comparison against a known head orientation, or upstream
tasks-vision documentation pinned to the bundled 1.3.0 build.

## 10. Visual/runtime completeness of the procedural mouth SDF — *unresolved (from AUD-I7/D-8)*
The fragment shader (`qa`, 1865–2230) is recovered as source and described accurately, but no
claim is made (and none can be made statically) that all vowel/shape combinations render correctly
at runtime.

## Deliberately not pursued (evidence limits, not open questions)
- Vendor chunk internals (three.js, MediaPipe WASM) remain third-party; only the constants and
  options needed for first-party claims were decoded.
- The `query_gl_renderer`/`sanitize_sender_name` tuple differences from the frozen-vs-live
  comparison resolve to **empty** under deep tuple folding (compiler folding artifacts) and are
  not carried forward as discrepancies.