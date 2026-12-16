# Discrepancy Closure Matrix — all 8 original cross-document discrepancies

Each discrepancy (audit/06) was independently re-checked across the corrected corpus.

## D-1 — `An` vs `Yn` role labels (docs 03/05/06/11) — **Closed**
Primary evidence: `An` (6294) backdrop manager; `Yn` (6600) WebAudio engine; startup objects at
7471–7475; teardown at 8634 (`L.stopAll(0), L.clearCache(), …, k.dispose()`). All four docs now
assign the same identities, and the frame-loop step labeling (`An.update` for the backdrop, `k.update`
at 8997) is consistent in docs 03 §3 and 05 §1. No residual swapped usage found by grep.

## D-2 — "Demo Speech" (docs 08 vs 10 vs 12) — **Closed**
All three docs now describe the same verified chain (flag `H` → `speechActive` → idle-fallback
pseudo-viseme cycle; no audio). Doc 12 #7 preserves the superseded claim via strike-through;
doc 08 §3 no longer conflates the `Oi` viseme-button tables with the demo cycle; doc 10 §3.3
states the corrected behavior with the corrected anchors (8193, 8973, 1356–1362 — all re-verified).

## D-3 — Magic-label inconsistency (docs 00 vs 09) — **Closed**
Docs 00 and 09 now use identical canonical labeling: hex constants + LE wire bytes
(`0x43544C42` → `42 4C 54 43`; `0x4354434D` → `4D 43 54 43`), with ASCII readings demoted to
convenience labels. Arithmetic re-verified. No third convention remains.

## D-4 — Backpressure terminology (docs 05/09/11/12/14) — **Closed**
Grep across `research/` finds "latest-wins"/"drop-latest-wins" only in historical/strike-through
context; all five docs now state "drop-new-while-busy with ack-on-drop" plus the 250 ms stale
bypass and 60 fps cap. Doc 14's "two independent artifacts" evidence-strength overstatement was
also withdrawn with the genuinely dual-attested items enumerated (see D-7 note).

## D-5 — Depth limits (doc 04 "≤4" vs doc 08 "≤6") — **Closed**
Both limits verified as distinct and real: extractor rejects entries with `len(segs) > 6`
(main.cjs.orig:1201 Python path, :1244 PowerShell path); bounded-copy staging walk caps at
`depth > 4` (:1014–1015). Docs 04 §5 and 08 §2 now explain the distinction explicitly.

## D-6 — Serve-time re-validation wording (docs 03/11 vs 08) — **Closed**
Primary evidence: `protocol.handle(MODEL_SCHEME, …)` (main.cjs.orig:1081–1110) re-checks path
containment and the extension allowlist only. Docs 03 §1, 08 §2 and 11 §1 now all state
containment + extension at serve time, content validated once at staging. Wording harmonized.

## D-7 — "Verified exact formulas" self-certification — **Closed**
The head-pose block is corrected (AUD-H1 closure), the classifier completed (AUD-M7), and doc 14's
"recovered exactly" claim is now explicitly qualified ("head-pose formulas corrected during
reconciliation; matrix-layout semantics Unresolved"). The remaining "Verified exact formulas"
label in doc 07 §4 applies to the blendshape→param mapping (6991–7060), which this audit
spot-verified as exact (EyeOpenLeft/Right at 7033–7034; JawOpen dead-zoned chain at 7004–7007;
brow synthesis at 7050–7056 match the documented coefficients). The self-certification pattern is
no longer contradicted by any sampled formula.

## D-8 — Completeness self-assessment vs observed omissions — **Partially closed**
Doc 00 statuses were re-scoped to "source-complete, not behavior-complete" ✓, and most enumerated
omissions were folded in and verified: dual-target capture (M5), classifier edge cases (M7),
auto-approve/port chain (M9), `cameraPresets`/`baseOpacity` (L13/L14), `-`/despair hotkey (L10),
PBO latency/self-heal (L15), spring inventory (H2/L12), targetFps/250 ms (H3).
**However**, D-8 explicitly enumerated "blink-driven jiggle kicks" among the undocumented
behaviors, and that behavior is still absent from every research doc: `tn.update` at 3263–3264
kicks `lashBncL/R` and `clJigY` on blink velocity (`eyeOpen > 0.72 && rate > 3.5 →
kick(min(3.5, rate·0.28))` / `kick(min(2.8, rate·0.22))`; also the head/walk/gaze finite-difference
feedforward terms at 3255–3262, partially covered by doc 06 §2's output description but not the
blink kicks). Grep confirms no mention in `research/` or `reconciliation/`. Tracked as
REG-7 (partial D-8 residue, Low).

## Summary

- **Closed: 7** (D-1…D-7)
- **Partially closed: 1** (D-8 — blink-driven jiggle kicks remain undocumented)