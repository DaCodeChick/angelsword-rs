# Final Verdict

## Verdict: **Conditional acceptance — localized outstanding corrections required**

The reconciled research corpus is a validated technical research baseline **except** for a small,
enumerated set of citation and evidence-statement corrections. No material technical error was
found anywhere in the corrected corpus: every substantive correction claimed by the reconciliation
was independently re-verified against primary evidence and is accurate, and the reconciliation's
one challenge to the original audit (spring count 33 → 35) was itself verified correct.

## Basis

### 1. Finding closure results

- 34 of 37 audit findings **Closed**; 1 **Closed with limitation** (AUD-M6 — SpoutGL boolean
  semantics, a genuine static-evidence limit honestly documented); 1 **Partially closed**
  (AUD-M8 — citation re-anchoring incomplete: 8 stale/inconsistent anchors remain in docs 08/10/12,
  two of them explicitly identified as wrong in the original audit's own sample table).
- 7 of 8 cross-document discrepancies **Closed**; D-8 **Partially closed** (blink-driven jiggle
  kicks, explicitly enumerated for folding, remain undocumented).
- No finding is Open, Regressed in substance, or Superseded.

### 2. Independent verification highlights (primary evidence)

- Spring inventory enumerated field-by-field: **35** springs at 3189–3223; constructor/integrator/
  clamp/`kick` semantics match the corrected docs exactly; the audit's worked test vector
  reproduces to 4 decimals (`v=3.9635, x=0.0634`).
- Head-pose, sensitivity ordering, mic classifier (full formula set + edge cases + hysteresis),
  Demo-Speech chain, hotkey dispatch, dual-target capture, 250 ms bypass, ack-on-drop, PBO
  latency/self-heal, NoColorSpace/LinearFilter/blend-factor decoding, port chain, auto-approve
  default, depth limits, magic bytes, inventory (187 files / 452,242,169 bytes, zero mismatches),
  PYZ/CArchive membership, `.pyd` count, ESC filename, bundled-avatar constants: all verified at
  their cited locations (see `independent-verification.md`).
- Frozen-helper: name/structure/`co_names` equivalence reproduced by marshal introspection;
  residual scalar/tuple differences shown to be fully source-attested compiler-folding artifacts.
- All six `.orig` verbatim copies byte-identical to the immutable distribution.

### 3. Regression posture

Seven regression findings, all Low/Informational severity except none material:
REG-1 (stale citations, Low), REG-2 (`target` field inaccuracy introduced in doc 06 §1, Low),
REG-3 (false marshal-capability statement in doc 13 #1, Low/Medium), REG-4/REG-6 (off-by-one
anchors in reconciliation artifacts, Low/Info), REG-5 (frozen-helper residue overstated,
Informational), REG-7 (blink kicks omission, Low). Full details and recommended corrections in
`regression-findings.md`.

## Outstanding correction requirements (conditions for unconditional acceptance)

1. **REG-1:** re-anchor the eight stale citations in docs 08 §2, 10 §1/§2/§4, 12 #6/#16 (verified
   actual values tabulated) and disclose the residue in `reconciliation/citation-verification.md`
   by correction note. This completes AUD-M8.
2. **REG-2:** fix the `$e` field list in doc 06 §1 (remove `target` as a field).
3. **REG-3:** correct the evidence statement in doc 13 #1 (host marshal *does* load the 3.12 code
   object; the blocker is the absence of a faithful 3.12 disassembly).
4. **REG-7:** add the blink-velocity jiggle kicks (3263–3264) to doc 06 §2, completing D-8.
5. **REG-4/REG-5/REG-6 (recommended, non-blocking):** correction notes for the `dh` line anchor,
   the frozen-helper residue description, and the `pigtailR` line cite in the reconciliation
   deliverables.

Items 1–4 are mechanical, localized documentation corrections; none requires new investigation,
and none alters any established technical conclusion.

## What is *not* required for acceptance

The remaining unresolved items (SpoutGL boolean semantics, MediaPipe matrix layout, frozen-helper
opcode identity, model/file provenance, machine-dependent extractor path, all runtime behavior)
are legitimate, honestly-scoped evidentiary boundaries. Per the assignment's standard, absolute
certainty is not required: established facts are accurate, uncertainties are represented as
uncertainties, and the only known research errors remaining are the localized corrections above.

## Integrity statements

- Reference distribution, `research/`, `audit/`, `reconciliation/` and `work/beautified/` were
  not modified by this audit (read-only; final `git status` shows only the new `closure-audit/`
  directory and `work/closure-audit/` scratch tooling as untracked additions).
- No reference binary or script was executed; frozen bytecode was analyzed by code-object
  introspection only.
- Privacy scan of all artifacts created by this assignment: no personal account names, home
  directory names, or identifying absolute paths; all paths are repository-relative,
  reference-root-relative or `~/`-relative. A scan of pre-existing corpus directories for such
  identifiers found none.
- Nothing was committed or pushed.