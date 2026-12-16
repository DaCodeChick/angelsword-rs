# 01 — Product Scope

**Phase 2B status: scope approved.** Owner decisions DEC-01 (platforms), DEC-02 (compatibility
ambition), DEC-11 (initial release scope), and DEC-12 (future functionality) are recorded in
`16-owner-approval-record.md`; requirement-level status in `17-requirement-dispositions.md`.

## Purpose

angelsword-rs is a re-engineered application in the class of the reference product
*AS Adventurer CutieLab v1.0.0*: a desktop "2.5D VTuber studio" that renders a layered-image anime
avatar, drives it from face-tracking sources (including local webcam and microphone input), and
emits composited video frames with alpha for consumption by external broadcast/compositing
applications (reference: research/14 "What the product is").

The reference establishes the product category, feature inventory, and behavioral baseline.
Scope commitments require owner decisions (14-owner-decisions.md / 16-owner-approval-record.md);
those decisions are now recorded.

## Product boundaries (approved)

In scope (DEC-01, DEC-02, DEC-11):

- Avatar representation from declarative manifests plus layered image assets.
- Real-time layered rendering of the avatar with transparency suitable for compositing.
- Procedural animation: spring physics, angle-rig evaluation, expressions, toggles, idle behavior.
- Face/head/eye tracking from external tracking applications and local webcam.
- Microphone-driven lip-sync (visemes).
- Model import with validation of externally authored packages.
- Frame output with alpha for external applications.
- A desktop user interface covering the reference workflow set.

Out of scope / deferred (DEC-12; register `18-future-candidates.md`):

- **Generative AI / in-app model authoring.** Verified absent from the reference (research/08 §1);
  recorded as deferred future candidate FC-02 (AI-assisted creation) / FC-01 (editor) — not
  committed, not first-release scope.
- Model editing UI. The reference's authoring loop is external authoring + validated import +
  debug-hook verification (research/08 §4); an in-app editor is deferred candidate FC-01.
- Speech synthesis / TTS. Verified absent; the reference's "Demo Speech" is a procedural mouth
  animation with no audio (research/06 §9, 10 §3.3); deferred candidate FC-03.

## Feature inventory (from accepted research)

| Subsystem | Reference evidence | Requirements doc |
|---|---|---|
| Avatar representation & model lifecycle | research/04 | 02 |
| Rendering & camera | research/05 | 03 |
| Animation & deformation | research/06 | 04 |
| Tracking & input | research/07 | 05 |
| Model import | research/04 §5, 08 | 06 |
| Frame output | research/09, 05 §5 | 07 |
| Interface & workflows | research/10 | 08 |
| Runtime behavior | research/03, 11 | 09 |

## Known external integrations (approved for interoperability)

- **Tracking peers**: VBridger (VTube Studio plugin protocol over WebSocket), VTube Studio Mobile
  (UDP polling), iFacialMocap (UDP listen) — research/07 §1–3. **All three retained** (DEC-04),
  with restricted-by-default network policy and explicit-approval defaults (REQ-TRACK-018).
- **Frame consumers**: Spout2 shared texture, consumed by OBS "Spout2 Capture" with Straight Alpha —
  research/09 §4, §7. Spout2 compatibility retained **on Windows**; platform-appropriate output
  on macOS/Linux required (DEC-05, REQ-OUTPUT-011); mechanisms deferred to technology evaluation.
- The reference's Spout mechanism is one implementation of a general need: deliver synchronized
  RGBA frames to a compositing app.

## Platform context (approved — DEC-01)

The reference is a Windows x64 distribution; Spout2 is a Windows technology; several reference
behaviors (PowerShell fallback, Windows reserved names) are platform-specific (research/01, 02,
08). Approved platform scope: **macOS, Windows, and Linux**; Apple Silicon macOS is the primary
development and initial stable release target; Windows and Linux are eventual supported
platforms (no simultaneous initial releases required). Minimum OS versions and additional CPU
architectures remain unspecified (open sub-item, `19-baseline-readiness.md`).

## Scope categories (Phase 2B)

- **Approved scope**: the boundary list above, per DEC-01/02/11, including the DEC-11 initial
  stable release feature list (recorded in `16-owner-approval-record.md` DEC-11) on Apple
  Silicon macOS.
- **Proposed scope**: none outstanding — all draft proposals were resolved by the decisions.
- **Excluded scope**: none absolute; generative AI, in-app editor, and TTS are deferred
candidates (FC-01..03), not prohibitions.
- **Deferred scope**: DEC-12 candidates and partially deferred enhanced accessibility
  (`18-future-candidates.md`); signing/packaging technology (DEC-10).
- **Unresolved scope**: items blocked by UL-* evidence limits (requirements/12) — notably
  physical head-pose axis correspondence (UL-05); frame orientation is no longer unresolved for
  compatibility purposes (DEC-05 released UL-02 from blocking status).

## Approval status

The product-scope baseline is **approved per DEC-01/02/11/12** and consolidated in
`16-owner-approval-record.md`. Baseline freeze is an owner act (`19-baseline-readiness.md`).