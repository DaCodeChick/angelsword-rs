# 01 — Product Scope

## Purpose

angelsword-rs is a re-engineered application in the class of the reference product
*AS Adventurer CutieLab v1.0.0*: a desktop "2.5D VTuber studio" that renders a layered-image anime
avatar, drives it from face-tracking sources (including local webcam and microphone input), and
emits composited video frames with alpha for consumption by external broadcast/compositing
applications (reference: research/14 "What the product is").

The reference establishes the product category, feature inventory, and behavioral baseline. It does
**not** by itself authorize any feature for angelsword-rs; scope commitments require owner
decisions (14-owner-decisions.md).

## Product boundaries (proposed draft)

In scope (pending DEC-01/DEC-02):

- Avatar representation from declarative manifests plus layered image assets.
- Real-time layered rendering of the avatar with transparency suitable for compositing.
- Procedural animation: spring physics, angle-rig evaluation, expressions, toggles, idle behavior.
- Face/head/eye tracking from external tracking applications and local webcam.
- Microphone-driven lip-sync (visemes).
- Model import with validation of externally authored packages.
- Frame output with alpha for external applications.
- A desktop user interface covering the reference workflow set.

Out of scope (established absence or owner-deferred):

- **Generative AI / in-app model authoring.** Verified absent from the reference (research/08 §1);
  no requirement proposes it. Any such feature would be new scope requiring explicit owner
  authorization (DEC-12).
- Model editing UI. The reference's authoring loop is external authoring + validated import +
  debug-hook verification (research/08 §4); an in-app editor is not a reference requirement.
- Speech synthesis / TTS. Verified absent; the reference's "Demo Speech" is a procedural mouth
  animation with no audio (research/06 §9, 10 §3.3).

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

## Known external integrations (reference establishes; treatment = owner decision)

- **Tracking peers**: VBridger (VTube Studio plugin protocol over WebSocket), VTube Studio Mobile
  (UDP polling), iFacialMocap (UDP listen) — research/07 §1–3.
- **Frame consumers**: Spout2 shared texture, consumed by OBS "Spout2 Capture" with Straight Alpha —
  research/09 §4, §7.
- Whether angelsword-rs must interoperate with these peers/consumers, and via which mechanisms, is
  DEC-04 (tracking interop) and DEC-05 (frame-output interop). The reference's Spout mechanism is
  one implementation of a general need: deliver synchronized RGBA frames to a compositing app.

## Platform context

The reference is a Windows x64 distribution; Spout2 is a Windows technology; several reference
behaviors (PowerShell fallback, Windows reserved names) are platform-specific (research/01, 02, 08).
Intended platform support for angelsword-rs is **not established** and is owner decision DEC-01. No
platform is assumed here beyond what DEC outcomes will fix.

## Scope categories

- **Approved scope**: none at the feature level yet. Owner-approved inputs so far: this assignment
  itself (Phase 2 requirements definition) and the accepted research baseline.
- **Proposed scope**: the boundary list above.
- **Excluded scope**: generative AI, in-app model editor, TTS (absent from reference; not proposed).
- **Deferred scope**: everything downstream of DEC-* resolutions.
- **Unresolved scope**: items blocked by UL-* evidence limits (requirements/12) — notably
  end-to-end frame orientation semantics and physical head-pose axis correspondence.

## Approval status

This document is a **draft product-scope statement**. No feature is committed. The owner review
resolves DEC-01 (platform), DEC-02 (compatibility degree), DEC-11 (initial release scope) and
DEC-12 (future functionality), after which a frozen scope baseline can be declared.