# 12 — Evidence Limitations and Engineering Implications

Source: `research/13-unresolved-findings.md` (post-reconciliation, items 1–10), the closure audit's
`unresolved-assessment.md`, and `final-acceptance.md` "Remaining legitimate evidentiary limitations".
Each item is classified by what it blocks. The completed research audit is **not** reopened; these
are treated as genuine boundaries.

| UL | Item | Blocks requirements? | Blocks architecture? | Blocks compatibility claim? | Needs runtime verification? | Notes |
|---|---|---|---|---|---|---|
| UL-01 | Frozen-helper opcode-level equivalence (name/structure/content equivalence Verified; no faithful 3.12 disassembler) | No | Only if DEC-05 studies the helper as source | No | No (tooling limit, not runtime) | Content-level equivalence suffices for any behavioral reuse study |
| UL-02 | SpoutGL `sendImage` boolean semantics → end-to-end frame orientation Partially-Unresolved | Partially — REQ-OUTPUT-004 drafted as "define and test" rather than "match reference" | Yes — output mechanism design must define orientation explicitly | Yes — reference-*matching* orientation cannot be claimed | Yes (or upstream docs / wheel source match) | Does not block choosing a new mechanism with self-consistent orientation |
| UL-03 | Unshipped security audit tags `[H-1]…[L-4]` in reference comments | No | No | No | No | Provenance only; angelsword-rs defines its own security baseline (REQ-NFR-007/008) |
| UL-04 | `face_landmarker.task` model variant/revision provenance | No — REQ-TRACK-005 states behavior, not model identity | Yes if reusing the exact reference model file (licensing + reproducibility questions) | Webcam-tracking parity at model level | No (external model corpus needed) | Any equivalent landmarker with the same 52-blendshape contract satisfies REQ-TRACK-005/007 |
| UL-05 | MediaPipe 4×4 matrix row/column-major layout not attested → physical yaw/pitch/roll correspondence of the verified formulas unknown | Partially — REQ-TRACK-006 states arithmetic only | Yes — head-pose axis semantics must be pinned before mapping to rig axes | Yes — head-tracking parity claim | Yes (or upstream MediaPipe docs) | Alias tables (`FaceAngle*`) and ÷22/16/30 normalization are unaffected as *numeric* behavior |
| UL-06 | ESC-named stray file origin | No | No | No | No | Packaging residue; excluded (DEF-01) |
| UL-07 | **No dynamic/runtime behavior was ever observed** (standing caveat; also: procedural mouth shader visual completeness) | Shapes all acceptance criteria — every VIS/PERF criterion is deferred | No | Yes — **all** visual/perceptual compatibility claims blocked until a runtime baseline exists | Yes — everything perceptual | Largest single limitation. Closure requires owner authorization to execute the reference (currently prohibited) or an alternative baseline source |
| UL-08 | Procedural mouth SDF recovered as source; rendered completeness unobserved | REQ-AVATAR-008 parameter contract stands; visual acceptance deferred | No | Yes — mouth visual parity claim | Yes | Subset of UL-07 in practice, tracked separately because the shader is a large behavioral surface |
| UL-09 | Python-vs-PowerShell extraction path is machine-dependent | No | No | No | Only for reference-behavior study | Both paths source-verified; angelsword-rs defines one extractor behavior (REQ-MODEL-003) |

## Engineering implications summary

1. **Requirements definition is not blocked.** All functional contracts are statable; the affected
   requirements (REQ-OUTPUT-004, REQ-TRACK-006, REQ-AVATAR-008 visual acceptance, all VIS/PERF
   criteria) are drafted with explicit deferral markers rather than invented reference outputs.
2. **Architecture is blocked in two places**: output-mechanism orientation contract (UL-02, resolved
   by defining a new contract) and head-pose axis semantics (UL-05, resolvable via upstream
   documentation of MediaPipe's matrix convention or runtime comparison).
3. **Compatibility acceptance is blocked in every perceptual dimension** until UL-07 is addressed.
   The decision register frames this as an authorization question inside DEC-06 (visual fidelity):
   the owner may (a) authorize executing the reference to capture baselines, (b) accept
   formula/contract-level compatibility without visual baselines, or (c) obtain reference imagery
   by other authorized means.
4. **No requirement in this specification asserts an observed reference output.** Where the corpus
   provides no observed value, acceptance criteria reference only verified arithmetic, schema, or
   protocol structure.