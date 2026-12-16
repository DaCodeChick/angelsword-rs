# Final Assessment

## 1. State after reconciliation

- Starting state: HEAD `bceba53` (audit committed), clean tree. **No commits or pushes made**; all
  changes are working-tree modifications to `research/` (15 docs), one regenerated artifact
  (`work/analysis/inventory_full.txt`), and the new `reconciliation/` directory. The reference
  distribution and `audit/` were not modified.
- Every audit finding (37) and cross-document discrepancy (8) was independently re-verified against
  primary evidence before acceptance. Result: **33 accepted** (several accepted-and-expanded with
  additional evidence), **4 partially accepted**, **0 rejected**.
- The two partial acceptances of substance both correct the *audit*, not the research: the spring
  inventory is **35**, not the audit's 33 (AUD-H2/L12 direction confirmed, count corrected); and
  the frozen-helper equivalence claim required qualification — name/structure equivalence holds,
  but residual scalar-constant differences (16/80/64/4 vs 2; `main`'s stats-key tuple) keep
  opcode-level identity Unresolved.
- All renderer citations in docs 03–12 were re-anchored (not just the audited samples); the
  audit's own two sample anchors (Mi, Un) were found slightly off and the corrected values
  (7322, 7384) are now used.

## 2. Confidence profile of the corrected corpus

| Area | Post-reconciliation confidence | Basis |
|---|---|---|
| Main-process architecture, IPC, Spout supervision, import pipeline | **High** | Unminified, commented source read end-to-end; re-confirmed at every cited line. |
| Wire protocol (frame/command headers, magic, validation, ack policy) | **High** | Two independent implementations (main.cjs + spout_sender.py) agree; handler body re-read line-by-line. |
| End-to-end frame orientation | **Medium** | Renderer side Verified; SpoutGL boolean semantics statically unreachable (unresolved #8). |
| Renderer math (springs, eye curve, head shaping, classifier, camera) | **High** for formulas as written; **Medium** for physical interpretation where upstream layout conventions are unattested (head-pose matrix layout, unresolved #9). |
| Texture/blending characterization | **High** | Constant decode re-derived from the vendor export + GL tables, not trusted from either prior pass. |
| Frozen-helper equivalence | **Medium** | Name/structure Verified; opcode identity Open with known residual diffs. |
| Distribution inventory | **High** | Regenerated complete listing (187 files) with provenance. |
| All dynamic behavior | **Not claimed** | Nothing was executed; every runtime claim remains source-derived. |

The audit's overall verdict — that the corpus was "fit to serve as formula-level reference material
only after the corrections in 05-findings are folded back" — is now satisfied: all corrections have
been folded back, with two audit numbers themselves corrected in the process.

## 3. Finding-count reconciliation (audit 08 vs audit 05)

The audit's 08-reliability quantitative table states **"Incorrect: 14 (3 High, 5 Medium, 6 Low)"**.
Deriving counts directly from the committed findings doc (`audit/05-findings.md`, the only
authoritative enumeration):

- **Total findings: 37** — High 3 (AUD-H1…H3), Medium 11 (AUD-M1…M11), Low 16 (AUD-L1…L16),
  Informational 7 (AUD-I1…I7).
- Findings whose Classification contains "Incorrect" (broad count): **20**
  — High: H1, H2, H3 (3). Medium: M1, M2, M3, M4 (mixed "Partially Confirmed / Incorrect"), M8,
  M10 (6). Low: L1–L9, L11, L12 (11).
- The "14 (3/5/6)" figure is reproduced exactly by the **narrow** set classified verbatim
  `Incorrect` or `Incorrect (localized)`:
  - High 3: H1, H2*, H3* (*H2/H3 are "Incorrect + Omitted" — included under either reading only if
    compound labels count as Incorrect; under the narrowest reading they are the 3 Highs cited).
  - Medium 5: M1, M2, M3, M8, M10 — excluding M4 (mixed classification).
  - Low 6: L1, L2, L3, L7, L8, L9 — excluding the five qualified-incorrect Lows
    (L4 "evidence attribution", L5 "count", L6 "characterization", L11, L12 "count").
- Both readings are recorded here so downstream readers can trace which enumeration any quoted
  total came from. The audit files are immutable and were not edited; this reconciliation note is
  the authoritative count source going forward.
- Note: this reconciliation pass adds **one net correction to the audit's own numbers** (spring
  count 33 → 35) and **one qualification** (frozen-helper constant equality), both documented in
  `finding-dispositions.md`.

## 4. Residual risk statement

1. **No dynamic verification exists or is claimed.** Any statement about what the application
   *does at runtime* (frame orientation end-to-end, spring feel, delegate selection, OBS
   compositing) is inference from source and is labeled as such in the docs.
2. **Two upstream conventions are unattested in-distribution** (SpoutGL boolean semantics;
   MediaPipe matrix layout). Formula-level claims are exact; their physical interpretation is
   conditional on those conventions.
3. **Frozen-helper equivalence** is name/structure-level; the residual scalar differences may
   indicate a slightly different source revision than `scripts/spout_sender.py`, or benign
   compiler folding — undecidable without a 3.12 disassembler.
4. **Beautified-line citations** are only as stable as the beautification; `.orig` copies remain
   canonical and the audit verified semantics preservation.
5. Everything else previously recorded as Verified has been re-checked at its citation site during
   this pass; no contradictory evidence was found anywhere in the corpus.

## 5. Deliverable checklist

- [x] `research/00–14` corrected in place, corrections marked inline with finding IDs; prior
      claims preserved via strike-through where the doc convention required it (docs 12 #7, 13 #1–2).
- [x] `reconciliation/README.md` — scope, method, starting state, summary.
- [x] `reconciliation/finding-dispositions.md` — all 37 findings + 8 discrepancies + defect/
      unresolved reassessments, each with disposition and independent verification.
- [x] `reconciliation/correction-matrix.md` — 39 corrections with old/new claims, triggers, evidence.
- [x] `reconciliation/citation-verification.md` — full re-anchoring record beyond audit samples.
- [x] `reconciliation/unresolved-findings.md` — consolidated open items (10, of which 1 resolved,
      1 partially resolved).
- [x] `reconciliation/final-assessment.md` — this document, including the derived count
      reconciliation.
- [x] `work/analysis/inventory_full.txt` regenerated (187 files) with provenance header;
      original recoverable from Git at `bceba53`.
- [x] No commits, no pushes; reference root and `audit/` untouched; no untrusted binaries executed.