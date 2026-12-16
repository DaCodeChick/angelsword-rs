# 18 — Future Candidates and Deferred Accessibility

Deferred functionality register per DEC-12 and the partially deferred accessibility element of
DEC-11. **Nothing in this document is a committed implementation requirement, a first-release
dependency, or a requirement identifier.** FC-nn identifiers exist only for stable reference;
each candidate requires separate requirements analysis and explicit owner authorization before
implementation (DEC-12 stipulation). No speculative abstractions, dependencies, or
infrastructure may be introduced to accommodate these candidates.

## Future functionality candidates (DEC-12)

| ID | Candidate | Status | Notes / evaluation gate |
|---|---|---|---|
| FC-01 | Integrated avatar and rig editor | Deferred candidate | Reference has no editor (research/08 §1, Verified absence). Would interact with the REQ-AVATAR format contract (including REQ-AVATAR-014 extensions) and the authoring loop (REQ-MODEL-009). Evaluate only if/when authorized. |
| FC-02 | AI-assisted avatar creation | Deferred candidate | Generative capability is absent from the reference; any such feature is new scope with its own research, privacy, and licensing analysis needs (interacts REQ-NFR-009 no-telemetry posture and DEC-10 dependency licensing). |
| FC-03 | Speech synthesis / TTS integration | Deferred candidate | Reference "Demo Speech" is silent procedural animation (research/06 §9, 10 §3.3). A future TTS feature would be net-new audio functionality interacting REQ-ANIM-012/013/014; not analyzed here. |
| FC-04 | Plugin and scripting support | Deferred candidate | Would introduce a new trust boundary requiring security requirements (REQ-NFR-007/008 baseline) and a licensing policy (DEC-10). No placeholder infrastructure authorized. |
| FC-05 | Multiple simultaneous avatars | Deferred candidate | Conflicts with current single-model assumptions across REQ-AVATAR-011/012, REQ-RENDER, REQ-OUTPUT (single capture stream), and performance targets (DEC-09). Evaluate holistically if authorized. |
| FC-06 | Additional tracking sources | Deferred candidate | DEC-04 fixes the initial integration set (VTS plugin, VTS Mobile, iFacialMocap, webcam, mic). New sources would need protocol research and network-policy conformance (REQ-TRACK-018). |

## Partially deferred accessibility (DEC-11)

**Binding now** (first stable release, REQ-NFR-012): standard desktop accessibility —
keyboard navigation, accessible control labels, readable interface design.

**Deferred** (not mandatory initial-release acceptance criteria):

| ID | Item | Status | Notes |
|---|---|---|---|
| FC-07 | Enhanced accessibility (e.g. screen-reader optimization beyond labels, high-contrast/visual customization, motion-reduction options, alternative input schemes) | Partially deferred | The reference establishes no accessibility behavior either way (absence of evidence, research/10). DEC-11 directs: consider enhanced accessibility during future architecture and UI planning, and avoid unnecessary architectural barriers to it — but do not impose unspecified features as acceptance criteria. Whether and which enhanced features become requirements is a future owner decision. |

## Boundary rules

1. No requirement in docs 02–10 depends on any FC item; no FC item may be cited as justification
   for design commitments in the architecture phase beyond the explicit DEC-11 note that
   architecture should avoid *unnecessary barriers* to future accessibility improvement.
2. Promotion path for any FC item: owner authorization → independent requirements analysis
   (evidence, acceptance criteria, compatibility implications) → owner approval → baseline
   amendment recorded per `16-owner-approval-record.md` record-keeping rules.