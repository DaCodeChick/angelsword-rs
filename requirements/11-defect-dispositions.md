# 11 — Original Defects and Dispositions

Source: `research/12-observed-defects.md` (19 recorded observations, corrections preserved in
place; audit-confirmed 15 confirmed / 2 partial / 2 corrected — see
`reconciliation/finding-dispositions.md`). Each item gets: original behavior, evidence class,
user-visible consequence, compatibility implication of preserving it, whether changing it is a
deliberate divergence, and whether the owner must decide.

**No fix is designed here.** "Fix proposed" means only that correction is recommended for a later
phase. Defect identifiers DEF-01..DEF-19 correspond 1:1 to research/12 numbering.

Disposition vocabulary: **Preserve pattern** (adopt as requirement), **Diverge (recommended)**
(correction proposed; deliberate behavioral divergence if adopted), **N/A** (internal artifact with
no observable contract), **Owner decision** (cannot be dispositioned without DEC input).

| DEF | Observation (abridged) | Evidence | User-visible consequence | Preserve needed for compatibility? | Divergence if changed? | Disposition / decision |
|---|---|---|---|---|---|---|
| DEF-01 | Stray 0-byte file named `0x1B` under `resources/` | [V] (origin Unresolved, UL-06) | None | No — packaging residue, no behavior | N/A | **N/A** — excluded; not an angelsword-rs artifact class |
| DEF-02 | `.DS_Store` files in Windows distribution | [V] present; macOS packaging [I] | None | No | N/A | **N/A** — packaging hygiene; angelsword-rs packaging MUST NOT ship such residue (implicit good practice) |
| DEF-03 | No third-party license texts / OSS notices despite 6+ bundled components | [V] (research/02) | Legal/compliance exposure for distributors | No | Yes (improvement) | **Diverge (recommended)**: include licenses/notices (REQ-NFR-011). Owner: **DEC-10** |
| DEF-04 | Helper emits `warn`/`closed` stdout events that main ignores | [V] | Helper warnings invisible; only `error` surfaces | Only if DEC-05 replicates the helper verbatim — not required | Yes (improvement) | **Diverge (recommended)** if an output helper exists: handle or don't emit. Tied to DEC-05 |
| DEF-05 | Drop-new-while-busy backpressure with ack-on-drop | [V] | Bounded fps under load; no wedging | It is the *policy*, not a defect | N/A | **Preserve pattern** → REQ-OUTPUT-007 |
| DEF-06 | Output-resolution change alters capture aspect only; broadcast framing can differ from preview | [V] | Stream framed differently than on-screen preview for non-matching aspect | Observable reference behavior; compat only matters if matching reference framing is required (DEC-05/06) | Yes either way — both behaviors are defensible | **Owner decision — DEC-08** (intended feature vs defect to fix; e.g. letterbox/crop options) |
| DEF-07 | "Demo Speech" label implies speech; behavior is silent mouth animation | [V] (corrected AUD-M3) | Confusing label; no audio exists | No | Yes (rename/clarify) | **Diverge (recommended)**: honest labeling. No decision needed unless owner wants the exact reference label |
| DEF-08 | `config.mouthSensitivity` duplicated dead state | [V] | None | No — internal | N/A | **N/A** — internal cleanup; no observable contract |
| DEF-09 | Vestigial empty parts-base string in model loader | [V] | None | No — internal | N/A | **N/A** — internal cleanup |
| DEF-10 | Production build exposes 41 ungated debug/QA hooks (DevTools gated, API not) | [V] | Attack/cheat surface; inconsistent security posture | No | Yes (improvement) | **Owner decision — DEC-13 (required for REQ-NFR-008/REQ-MODEL-009)**: gate, remove, or retain (testability benefit vs exposure) |
| DEF-11 | Custom-toggle hotkeys dispatch **before** built-in digit maps → manifest can shadow built-ins | [V] (corrected AUD-L7) | Bindings depend on manifest content; order surprise | Only under strict input-behavior compatibility (DEC-07/11) | Yes either way | **Owner decision (minor)**: preserve order for compatibility or redefine; recommend documenting whichever is chosen. No standalone DEC (fold into DEC-11) |
| DEF-12 | Eye-open cap asymmetry: mapper caps 1.14, webcam mapping caps 1.18 | [V] | None benign in practice | Under numerical equivalence (DEC-07 option a): preserve both | Yes (harmonize = divergence) | **Decision required — DEC-07** (numerical vs functional equivalence determines treatment) |
| DEF-13 | iFacial "private LAN only" enforcement source-derived, never runtime-tested | [S] (research/12 #13) | Security posture unverified in reference | Only if DEC-04 retains iFacial interop | N/A | Conditional on **DEC-04**; enforce explicitly if retained (REQ-TRACK-004) |
| DEF-14 | Tracking server auto-approve defaults ON | [V] (main.cjs:644; `?? true` 241) | Peer apps connect without user approval by default | No | Yes (default-OFF is safer divergence) | **Owner decision — DEC-04** (security posture of retained servers) |
| DEF-15 | Code comments reference an unshipped "Independent Pre-Release Security Audit" `[H-1]…[L-4]` | [V] tags present; audit absent (UL-03) | None | No | N/A | **N/A** — provenance limitation only; no angelsword-rs implication |
| DEF-16 | Non-persistent host import path is session-only ("(Web session)!") | [V]; appears intentional | Imports vanish on restart in that host | Only if angelsword-rs has an equivalent host (DEC-01) | N/A until DEC-01 | **Decision required — DEC-01/REQ-MODEL-008** |
| DEF-17 | Renderer startup failure logs to console only; no user-visible error | [V] | User sees dead window on boot failure | No | Yes (improvement) | **Diverge (recommended)** → REQ-UI-013 startup-failure visibility (Proposed) |
| DEF-18 | Splash auto-dismiss clamped ≥250 ms (brief splash even on fast machines) | [V] | Cosmetic | No | Yes (cosmetic) | **N/A / minor** — cosmetic; per DEC-11 scope. No standalone decision |
| DEF-19 | MediaPipe landmarker closed and fully recreated on every webcam stop/start | [V] | Re-init cost per session (seconds-class WASM/model init, unmeasured) | No | Yes (improvement: keep-alive or pool) | **Diverge (recommended)** as optimization; keep full-release guarantee (REQ-INPUT-006). No owner decision needed |

## Summary

- Preserve pattern: DEF-05 (→ REQ-OUTPUT-007).
- Divergence recommended (no owner blocker): DEF-03*, DEF-04*, DEF-07, DEF-17, DEF-19 (*tied to
  DEC-05/DEC-10 respectively).
- N/A (internal or packaging): DEF-01, DEF-02, DEF-08, DEF-09, DEF-15, DEF-18.
- **Owner decision required**: DEF-03/DEC-10 (licensing), DEF-06/DEC-08 (capture framing),
  DEF-10/DEC-13 (debug surface), DEF-12/DEC-07 (numerical equivalence scope), DEF-13+DEF-14/DEC-04
  (tracking server posture), DEF-16/DEC-01 (host-dependent persistence), DEF-11 (minor, folded
  into DEC-11).

No defect is automatically promoted to a mandatory fix, and no defect is automatically preserved:
each disposition above is a draft position for owner review.