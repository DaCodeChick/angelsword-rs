# 06 — Cross-Document Discrepancy Analysis

Discrepancies **within** the research corpus (independent of the primary-evidence findings, which
are catalogued in `05-findings.md`).

## D-1 — An vs Yn role labels (docs 03/05/06/11 vs each other)
Doc 03 §2 assigns An="audio/SFX", Yn="backdrop"; doc 06 §8 calls the audio engine "L (An-adjacent)"
while doc 03's frame-loop section calls the backdrop updater "Yn.update"; doc 05 §1/§2 use Yn for
the backdrop manager; doc 11 lists "Yn.dispose()". The corpus is internally inconsistent about
which symbol owns which subsystem, and both attributions are contradicted by primary evidence
(finding AUD-M1). Downstream: any reader reconstructing the module map from docs 03+05+06 alone
will wire audio to the frame loop and vice versa.

## D-2 — "Demo Speech" functionality (docs 08 vs 10 vs 12)
Doc 08 §3: "demo speech button drives fixed viseme tables". Doc 10 §3.3: "Demo Speech animates
nothing by itself … actual speech synthesis is not present". Doc 12 #7 [V]: "contains no speech
synthesis or audio playback; it merely toggles … label implies functionality that does not
exist". These three cannot all be true. Primary evidence (AUD-M3): the button toggles a
speech-active flag that drives a fixed pseudo-viseme cycle in the idle fallback; no audio is
played; the viseme *buttons* (Oi) separately drive fixed tables. Docs 10/12 are wrong about
animation; doc 08 conflates two mechanisms.

## D-3 — Magic-label inconsistency (doc 00 vs doc 09)
Doc 00: magics labeled "CTLB" (frame) and "CTCM" (command) — big-endian ASCII readings of the
uint32 constants. Doc 09: the same frame constant is labeled with its little-endian wire bytes
"BLTC" (correct), while the command constant is mis-derived as "BLTC"+1 / bytes `4D 43 54 42`
(wrong; actual wire bytes `4D 43 54 43`). The corpus uses two incompatible naming conventions for
one protocol field, and doc 09's command row is arithmetically wrong (AUD-L1).

## D-4 — Backpressure terminology (docs 05/09/11/12/14)
All five documents repeat "latest-wins"/"drop-latest-wins", while none of them documents the
actual mechanisms (drop-new-while-busy with ack-on-drop; renderer 250 ms stale bypass; 60 fps
target cap). The repeated label propagates a single misreading across the corpus rather than
independent corroboration — note doc 14's "Evidence integrity" section counts multi-document
agreement as verification strength ("confirmed by two independent artifacts"), which does not
hold when downstream docs cite upstream docs.

## D-5 — Depth limits (doc 04 "≤4" vs doc 08 "≤6")
Not an error: the two documents describe different stages (folder-copy path segment/copy depth ≤4
in main.cjs:380–382/1014–1015 vs ZIP extractor entry depth ≤6 at main.cjs:1198/1247). Recorded
here because a reader comparing the docs without the code would see a contradiction; the corpus
does not explain the distinction.

## D-6 — Serve-time re-validation wording (docs 03/11 vs doc 08)
Docs 03 §1 and 11 §1 say the model scheme "re-checks the extension allowlist" (accurate);
doc 08 §2 says "re-validation at request time" without qualification, which in context (following
a paragraph about magic-byte validation) implies content re-validation. Primary evidence:
extension + containment only (main.cjs:1081–1131). Wording harmonization needed (AUD-M11).

## D-7 — "Verified exact formulas" vs actual formula accuracy (doc 07 vs primary evidence)
Doc 00's quick-reference and doc 14 assert formulas were "recovered exactly"; the head-pose block
in doc 07 is not (AUD-H1), and the head-angle pipeline ordering is wrong (AUD-M4). The corpus's
self-certification pattern does not guarantee formula-level correctness.

## D-8 — Completeness self-assessment vs observed omissions
Doc 00 marks docs 03–11 "✅ Complete". The audit located behavior absent from every document:
rtPremul/rtStraight/blit capture architecture (AUD-M5), PBO latency/self-heal (AUD-L15), targetFps
cap and 250 ms bypass (AUD-H3), auto-approve default + port chain (AUD-M9), `cameraPresets` and
`baseOpacity` schema keys (AUD-L13/14), classifier edge cases (AUD-M7), `-`/despair hotkey
(AUD-L10), blink-driven jiggle kicks and 33-spring inventory (AUD-H2/L12). Reading coverage
("9,026 lines read end-to-end") does not imply documentation coverage; the corpus conflates them
in doc 00's status table.