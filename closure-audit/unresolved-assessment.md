# Unresolved Findings — reassessment

The post-reconciliation corpus carries 10 unresolved items (`research/13-unresolved-findings.md`,
mirrored in `reconciliation/unresolved-findings.md`). Each was reassessed for whether it is a
genuine evidentiary limitation, incomplete investigation, contradiction, runtime question, or
out-of-scope question. None of these should be closed merely to achieve closure; none may be
treated as verified fact.

| # | Item | Assessment | Basis |
|---|---|---|---|
| 1 | Frozen-helper opcode-level equivalence | **Genuine limitation, with an overstated residue** | Name/structure/`co_names` equivalence independently reproduced (this audit, `work/closure-audit/verify_frozen_helper.py`). The claimed residual scalar/tuple differences are fully source-attested representational artifacts (REG-5): every frozen-only constant is a literal in the shipped source; the stats-key tuple matches the source dict exactly. Opcode identity remains legitimately Unresolved — a 3.12 disassembler is unavailable — but doc 13 #1's stated blocker ("host marshal cannot load 3.12 bytecode") is false (REG-3), and the "possibly a different source revision" hypothesis has no remaining content-level support. Classification: genuine limitation (tooling), mis-stated evidence basis. |
| 2 | ~~tasks-vision version~~ (resolved) | **Correctly resolved** | `"1.3.0"` re-located at `mediapipe.beauty.js:3154`; the recorded nuance (string ≠ build attestation) is honest. |
| 3 | ESC-named stray file | **Genuine limitation (origin)** | Characterization re-verified (`0x1B`, 0 bytes). Origin is outside the distribution's evidence; no first-party reference exists. Properly parked. |
| 4 | `face_landmarker.task` provenance | **Genuine limitation (out-of-distribution evidence)** | No embedded attestation; closure requires an external model corpus. Properly parked. |
| 5 | Security-audit tags `[H-1]…[L-4]` | **Genuine limitation** | Tags verified present; referenced audit not shipped. Remediation status is unknowable from artifacts. Properly parked. |
| 6 | Python-vs-PowerShell extractor path | **Runtime/machine-dependent question** | Both paths source-verified (≤6-segment checks at main.cjs.orig:1201/1244). Which runs depends on the end user's machine. Not closable statically; correctly classified. |
| 7 | All dynamic-behavior claims | **Standing caveat — correctly retained** | Nothing was executed anywhere in research/audit/reconciliation/this audit. The corpus labels dynamic claims as source-derived throughout; verified consistent in docs 09/11/13/14. |
| 8 | SpoutGL `sendImage` boolean semantics | **Genuine limitation** | The pybind11 signature is not recoverable from the `.pyd` without execution or upstream source matching the wheel build. The corrected docs assert only the Verified half (bottom-up rows, `invert=true` hardcoded). End-to-end orientation correctly Partially-Unresolved. |
| 9 | MediaPipe matrix layout attestation | **Genuine limitation** | Formulas Verified as written (re-checked at 7062–7078); physical yaw/pitch/roll correspondence conditional on an upstream convention not attested in-distribution. Correctly unresolved. |
| 10 | Procedural mouth SDF visual completeness | **Genuine limitation** | Shader recovered as source; runtime rendering completeness is unobservable statically. Doc 00's re-scoped "source-complete" status matches. |

## Findings requiring attention (not legitimate uncertainties)

Two items in the unresolved set are **not** genuine uncertainties and should not be carried
forward as-is:

1. **Doc 13 #1's "host marshal cannot load 3.12 bytecode"** — contradicted by primary evidence
   (the load succeeds on 3.14 and 3.15; the reconciliation itself relied on it). This is a
   factual error in an evidence statement, not an uncertainty (REG-3).
2. **The "genuinely different source revision" hypothesis for the frozen helper** — no remaining
   evidence supports it; all residual differences are representational and source-attested
   (REG-5). Keeping opcode identity Unresolved is correct; keeping the revision-divergence
   hypothesis alive as a co-equal explanation overstates the residue.

## Contradictions check

No contradictions were found among the remaining unresolved items and the corrected body text:
every doc that discusses items 1/8/9 does so with the same Qualified/Unresolved framing
(docs 00 tracker, 09 §1/§2, 13, 14; reconciliation `unresolved-findings.md`). The single
cross-document contradiction located in this area is REG-3 (doc 13 vs docs 09/00 and the
reconciliation record).

## Implication for research reliability

Nine of ten unresolved items are honest, well-scoped evidentiary boundaries that do not
undermine any established fact. The corpus's reliability is not hostage to them: every corrected
formula, constant and behavioral description was independently re-verified in this audit and
holds. The two attention items above are wording/evidence-statement defects with straightforward
corrections and no downstream analytical impact.