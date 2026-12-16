# 12 — Evidence Limitations and Engineering Implications

Source: `research/13-unresolved-findings.md` (post-reconciliation, items 1–10), the closure audit's
`unresolved-assessment.md`, and `final-acceptance.md` "Remaining legitimate evidentiary limitations".
The completed research audit is **not** reopened; these are treated as genuine boundaries. Phase 2B
**reassesses each limitation's engineering relevance** in light of the approved owner decisions;
no historical evidence record is erased or altered — relevance changes only.

Reassessment categories: **No longer blocking** (owner decision changed the compatibility
requirement) · **Still blocking** (a specific claim remains blocked) · **Deferred to controlled
runtime measurement** (DEC-06 authorization; not yet performed) · **Deferred to upstream
documentation verification** · **Relevant to future technology evaluation** · **Nonblocking**.

| UL | Item | Phase 2B reassessment | Categories |
|---|---|---|---|
| UL-01 | Frozen-helper opcode-level equivalence (name/structure/content equivalence Verified; no faithful 3.12 disassembler) | Content-level equivalence suffices for any behavioral reuse study. Relevant only if technology evaluation studies the helper as a source; DEC-05 defers mechanism choice, and exact helper reproduction is not required. | Nonblocking; relevant to future technology evaluation |
| UL-02 | SpoutGL `sendImage` boolean semantics → end-to-end frame orientation Partially-Unresolved | DEC-05: exact reproduction of incidental reference orientation transformations is **not** required; reference-matching orientation is no longer a compatibility claim. The define/document/verify obligation for a self-consistent orientation contract remains binding (REQ-OUTPUT-004, REQ-OUTPUT-011) and still requires a known-asymmetric-image test. | **No longer blocking** the compatibility claim; verification obligation retained |
| UL-03 | Unshipped security audit tags `[H-1]…[L-4]` in reference comments | Provenance only; unchanged. | Nonblocking |
| UL-04 | `face_landmarker.task` model variant/revision provenance | Landmarker selection and model licensing are technology-evaluation concerns (DEC-04 fixes the behavioral contract: 52-blendshape output etc.; DEC-10 requires dependency license compatibility evaluation). | Nonblocking for requirements; relevant to future technology evaluation |
| UL-05 | MediaPipe 4×4 matrix row/column-major layout not attested → physical yaw/pitch/roll correspondence of the verified formulas unknown | **Still blocking** physical head-pose axis semantics (architecture-phase axis mapping). Must not be fabricated. Resolution paths: upstream MediaPipe documentation verification, or the DEC-06-authorized controlled runtime comparison. Numeric alias/normalization behavior (÷22/16/30, `FaceAngle*`) is unaffected. | Still blocking (axis semantics only); deferrable via upstream docs or controlled measurement |
| UL-06 | ESC-named stray file origin | Packaging residue; excluded (DEF-01). Unchanged. | Nonblocking |
| UL-07 | **No dynamic/runtime behavior was ever observed** (standing caveat; also procedural mouth shader visual completeness) | The *authorization* gate is resolved: DEC-06 authorizes controlled runtime reference measurements and visual comparisons under controlled conditions preserving the immutable reference distribution (not unrestricted execution). **No measurement has been performed**; no baseline exists; no visual acceptance result may be claimed. All VIS criteria and perceptual compatibility claims remain deferred until baselines are obtained and comparison criteria are agreed. | Deferred to controlled runtime measurement; still blocking all perceptual acceptance until then |
| UL-08 | Procedural mouth SDF recovered as source; rendered completeness unobserved | Subset of UL-07; parameter contract binding (REQ-AVATAR-008), visual acceptance deferred to the same controlled measurement program. | Deferred to controlled runtime measurement |
| UL-09 | Python-vs-PowerShell extraction path is machine-dependent | Both paths source-verified; angelsword-rs defines one extractor behavior (REQ-MODEL-003). Runtime relevance only for reference-behavior study. | Nonblocking |

## Engineering implications (Phase 2B)

1. **Requirements approval is not blocked by any UL.** Approval statuses in doc 17 attach
   deferral markers where acceptance depends on a UL; no requirement is left without status.
2. **Architecture remains blocked in two places**, unchanged by decisions except resolution
   paths: output-mechanism orientation contract (UL-02 — resolved by defining a new contract,
   not by recovering the reference answer) and head-pose axis semantics (UL-05 — upstream docs
   or authorized controlled measurement).
3. **Perceptual acceptance is measurement-gated, not authorization-gated, anymore.** UL-07's
   blocker was an authorization question inside DEC-06; that question is answered (controlled
   measurements authorized). What remains is the work itself: capturing baselines, agreeing
   comparison criteria, and only then setting visual acceptance thresholds. Inventing baseline
   values or claiming visual results before measurement is prohibited.
4. **No requirement in this specification asserts an observed reference output.** That property
   is preserved after consolidation.