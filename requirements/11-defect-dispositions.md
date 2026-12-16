# 11 — Original Defects and Dispositions

Source: `research/12-observed-defects.md` (19 recorded observations; corrections preserved in
place; audit-confirmed 15 confirmed / 2 partial / 2 corrected — see
`reconciliation/finding-dispositions.md`). Original observations, evidence classes, and defect
classifications are **preserved unchanged**; this document records the disposition of
each defect against the approved owner decisions and supplementary clarifications
(`16-owner-approval-record.md`), finalized in Phase 2C.

**No fix is designed here.** Defect identifiers DEF-01..DEF-19 correspond 1:1 to research/12
numbering.

Disposition vocabulary: **Retain** (reference behavior/pattern adopted as approved
requirement), **Correct — approved** (correction authorized by an explicit decision; deliberate
divergence), **Correction permitted** (improvement allowed but not obligation), **Deferred**
(treatment decided in principle; concrete application awaits a later phase), **Inapplicable**
(no applicable angelsword-rs context), **Pending clarification** (unused after Phase 2C — all
clarification questions Q-01..Q-04 are closed in the doc 16 supplementary section), **N/A**
(internal artifact with no observable contract).

| DEF | Observation (abridged) | Evidence | Disposition (final) | Decision basis | Compatibility implication / affected requirements |
|---|---|---|---|---|---|
| DEF-01 | Stray 0-byte file named `0x1B` under `resources/` | [V] (origin Unresolved, UL-06) | **N/A** | — (packaging residue; unchanged) | None; not an angelsword-rs artifact class. |
| DEF-02 | `.DS_Store` files in Windows distribution | [V] present; macOS packaging [I] | **N/A** | — (packaging hygiene; unchanged) | angelsword-rs packaging MUST NOT ship such residue (implicit good practice, reinforced by DEC-10 release obligations). |
| DEF-03 | No third-party license texts / OSS notices despite 6+ bundled components | [V] (research/02) | **Correct — approved** | DEC-10 (preserve licenses/notices/attribution; MIT; dependency licensing evaluated before adoption) | Deliberate improvement divergence; REQ-NFR-011, REQ-NFR-014. |
| DEF-04 | Helper emits `warn`/`closed` stdout events that main ignores | [V] | **Deferred** | DEC-05 (technologies deferred to evaluation) | Handling principle approved: any chosen output mechanism must handle or not emit such events; concrete application decided with the mechanism (technology evaluation). REQ-OUTPUT family. |
| DEF-05 | Drop-new-while-busy backpressure with ack-on-drop | [V] | **Retain** | DEC-02/05 (sound pattern; mechanism constants SHOULD-level) | REQ-OUTPUT-007 binding. |
| DEF-06 | Output-resolution change alters capture aspect only; broadcast framing can differ from preview | [V] | **Correct — approved** | DEC-08 (output-matching default; configurable fit/crop/letterbox; independent framing retained) | Intentional improvement divergence from the reference default; REQ-RENDER-010 amended, REQ-RENDER-014 new. |
| DEF-07 | "Demo Speech" label implies speech; behavior is silent mouth animation | [V] (corrected AUD-M3) | **Correct — approved** | CLAR (Q-03): user-facing label becomes "Speech Animation Preview"; behavior preserved, no audio | Approved intentional divergence (label only); not a compatibility surface. REQ-ANIM-012 formulas unaffected; historical research terminology retained. |
| DEF-08 | `config.mouthSensitivity` duplicated dead state | [V] | **N/A** | — (internal; unchanged) | None. |
| DEF-09 | Vestigial empty parts-base string in model loader | [V] | **N/A** | — (internal; unchanged) | None. |
| DEF-10 | Production build exposes 41 ungated debug/QA hooks (DevTools gated, API not) | [V] | **Correct — approved** | DEC-13 (advanced QA interfaces excluded from production; dev/test builds carry QA controls) | Deliberate security divergence; REQ-NFR-008, REQ-NFR-010, REQ-RUNTIME-003, REQ-MODEL-009, new REQ-NFR-015. |
| DEF-11 | Custom-toggle hotkeys dispatch **before** built-in digit maps → manifest can shadow built-ins | [V] (corrected AUD-L7) | **Retain — approved** (intentionally retained reference behavior); remappability **Correct — approved** (DEC-11) | CLAR (Q-01): reference dispatch precedence retained as the approved default, including manifest shadowing | Input-behavior compatibility preserved at the default binding set; REQ-INPUT-004 default precedence confirmed; REQ-INPUT-007 remappability layered on top. No built-in precedence or mandatory conflict resolution required. |
| DEF-12 | Eye-open cap asymmetry: mapper caps 1.14, webcam mapping caps 1.18 | [V] | **Retain — approved** (intentionally retained numerical behavior) | CLAR (Q-02): both verified reference values preserved in their respective contexts; not harmonized; not reinterpreted as an error | Numerical fidelity strengthened; regression vectors encode 1.14 (mapper) and 1.18 (webcam mapping) in their verified contexts. REQ-TRACK-007, REQ-TRACK-013; original evidence/provenance preserved; UL-05 unaffected. |
| DEF-13 | iFacial "private LAN only" enforcement source-derived, never runtime-tested | [S] (research/12 #13) | **Retain posture — approved with deferred verification** | DEC-04 (iFacialMocap retained; restricted-by-default network policy; protocol-specific source validation defined at architecture) | Restriction enforcement becomes an angelsword-rs obligation verified in implementation tests, not inherited uncertainty; REQ-TRACK-004, REQ-TRACK-018. |
| DEF-14 | Tracking server auto-approve defaults ON | [V] (main.cjs:644; `?? true` 241) | **Correct — approved** | DEC-04 (explicit connection approval by default where supported; automatic approval by default is an intentional divergence) | Deliberate security divergence; REQ-TRACK-002 amended, REQ-TRACK-018 new, REQ-UI-008, REQ-COMPAT-003. |
| DEF-15 | Code comments reference an unshipped "Independent Pre-Release Security Audit" `[H-1]…[L-4]` | [V] tags present; audit absent (UL-03) | **N/A** | — (provenance limitation only; unchanged) | None; angelsword-rs defines its own security baseline (REQ-NFR-007/008). |
| DEF-16 | Non-persistent host import path is session-only ("(Web session)!") | [V]; appears intentional | **Inapplicable** | DEC-01 (desktop-only scope: macOS/Windows/Linux; no web-session host) | REQ-MODEL-008 superseded; single persistent import behavior (REQ-MODEL-005) is the sole obligation. |
| DEF-17 | Renderer startup failure logs to console only; no user-visible error | [V] | **Correct — approved** | DEC-13 (production troubleshooting information obligation) — visibility of startup failure is within that obligation | Improvement divergence; REQ-UI-013, REQ-NFR-015. |
| DEF-18 | Splash auto-dismiss clamped ≥250 ms (brief splash even on fast machines) | [V] | **N/A** | — (cosmetic; unchanged) | No compatibility surface; no decision needed. |
| DEF-19 | MediaPipe landmarker closed and fully recreated on every webcam stop/start | [V] | **Correction permitted** (non-binding optimization) | DEC-09 context (re-init cost relevant to benchmarking); full-release guarantee remains binding | REQ-INPUT-006 guarantee unchanged; keep-alive/pooling is an implementation option, not an obligation. |

## Summary (Phase 2C — final)

- **Correct — approved**: DEF-03, DEF-06, DEF-07, DEF-10, DEF-14, DEF-17 (6). Each is a
  documented intentional divergence; none is a blanket correction — each cites its specific
  decision (DEC-10, DEC-08, CLAR-Q-03, DEC-13, DEC-04, DEC-13).
- **Retain** (incl. retained posture with deferred verification): DEF-05, DEF-11, DEF-12, DEF-13
  (4). DEF-11 and DEF-12 are intentionally retained reference behavior/input-numerics per
  CLAR (Q-01)/(Q-02).
- **Correction permitted** (non-binding): DEF-19 (1).
- **Deferred**: DEF-04 (1) — resolves with the DEC-05 technology choice.
- **Pending clarification**: none — Q-01..Q-04 closed by owner decision (doc 16 supplementary
  section); no Phase 2B provisional default remains active.
- **Inapplicable**: DEF-16 (1) — superseded by DEC-01 scope.
- **N/A**: DEF-01, DEF-02, DEF-08, DEF-09, DEF-15, DEF-18 (6).

All 19 dispositions reviewed and closed. The general permission to correct defects under DEC-02
was **not** treated as blanket approval: the six approved corrections each rest on a specific
decision, and the three formerly individual dispositions were resolved by explicit owner
clarification (two retained as reference behavior, one label corrected).