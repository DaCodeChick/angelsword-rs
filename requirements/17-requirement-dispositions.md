# 17 — Requirement Dispositions and Approval Status

Per-requirement reconciliation of all requirement identifiers against the thirteen approved
owner decisions (`16-owner-approval-record.md`). This document is the authoritative record of
**approval status**; requirement statements, evidence, and anchors remain in docs 02–10 and
`13-traceability-matrix.md`. Evidence classification (reference-derived / proposed / evidence
limited) is preserved as drafted and is **separate** from approval status: a reference-derived
requirement is approved only to the extent the cited owner decision supports.

## Approval status vocabulary

| Status | Meaning |
|---|---|
| **Approved — binding** | Obligation authorized by an explicit owner decision; verifiable through implementation tests, inspection, or existing mathematical evidence. |
| **Approved — deferred verification** | Obligation authorized; acceptance depends on controlled reference measurements, external fixtures, or platform interoperability testing that has not been performed. |
| **Approved — deferred numerical thresholds** | Obligation authorized; enforceable numeric thresholds await DEC-09 benchmarking. No threshold may be invented. |
| **Pending owner clarification** | A focused question would remain open; the drafted reference behavior would stand as the provisional default. *(Unused after Phase 2C — Q-01..Q-04 are all closed; retained for vocabulary completeness.)* |
| **Superseded** | Replaced by an owner decision outcome; identifier preserved, not deleted (see §Superseded and inapplicable). |
| **Excluded — not required** | Explicitly recorded as carrying no obligation. |

Deferred future functionality (DEC-12) carries **no requirement identifiers**; see
`18-future-candidates.md` (FC-*).

## Table conventions

- "Decisions" column lists the DEC entries (or supplementary CLAR entries) that establish the approval.
- Notes record only what changed in this consolidation or what boundary applies; unmarked
  rows are approved as drafted under the umbrella decisions DEC-01/DEC-02 (and DEC-11 for
  first-release inclusion).
- Verification methods are as recorded in `13-traceability-matrix.md`; "impl-test" means a
  deterministic implementation test in the future test phase.

## REQ-AVATAR (02-avatar-and-assets.md) — 13 original + 1 new

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| AVATAR-001 | DEC-02/03 | Format contract per DEC-03. | Approved — binding |
| AVATAR-002 | DEC-03 | Visual acceptance deferred (UL-07 baseline pending). | Approved — deferred verification |
| AVATAR-003 | DEC-03 | Arithmetic binding; VIS deferred. | Approved — deferred verification |
| AVATAR-004 | DEC-03 | INS binding; VIS deferred. | Approved — deferred verification |
| AVATAR-005 | DEC-03 | **Resolved**: exact semantic vocabulary inherited as part of the preserved layer semantics (format contract). No redefinition without breaking DEC-03 compatibility. | Approved — binding |
| AVATAR-006 | DEC-02/03 | — | Approved — binding |
| AVATAR-007 | DEC-03 | Rig schema preserved. | Approved — binding |
| AVATAR-008 | DEC-03/06 | Parameter contract binding; visual acceptance blocked on controlled baseline (UL-08). | Approved — deferred verification |
| AVATAR-009 | DEC-03/11 | Custom toggles in first-release scope. | Approved — binding |
| AVATAR-010 | DEC-03 | Camera presets preserved as manifest semantics. | Approved — binding |
| AVATAR-011 | DEC-02 | — | Approved — binding |
| AVATAR-012 | DEC-09 | Quantified thresholds deferred to benchmarking; no-leak pattern binding. | Approved — deferred numerical thresholds |
| AVATAR-013 | DEC-03 | **Resolved**: reference-format packages load directly (backward compatibility binding); canonical fixture unchanged. | Approved — deferred verification (visual equivalence pending baseline) |
| AVATAR-014 | DEC-03 | **NEW**. Documented format extensions: angelsword-rs MAY extend the avatar package format; extensions MUST be documented, MUST NOT break reference-format package loading, and forward compatibility with the original application is not required. Versioning/schema mechanics deferred to architecture. Provenance: DEC-03 ("Permit documented angelsword-rs format extensions"). | Approved — binding |

## REQ-RENDER (03-rendering.md) — 13 original + 1 new

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| RENDER-001 | DEC-06 | Stacking fidelity binding; visual comparison pending baseline. | Approved — deferred verification |
| RENDER-002 | DEC-02/05/06 | Alpha semantics binding (also DEC-05 output obligation). MAT-verifiable now. | Approved — binding |
| RENDER-003 | DEC-06 | Color-split fidelity binding; pixel-consequence claims pending baseline. Documented corrections permitted. | Approved — deferred verification |
| RENDER-004 | DEC-06 | Sampling fidelity binding at SHOULD level; immaterial differences permitted; VIS deferred. | Approved — deferred verification |
| RENDER-005 | DEC-07 | Deformation semantics binding. | Approved — binding |
| RENDER-006 | DEC-07 | Bilinear atlas blending binding (MAT). | Approved — binding |
| RENDER-007 | DEC-06 | Mask semantics binding; alignment check visual, deferred. | Approved — deferred verification |
| RENDER-008 | DEC-06/07 | Exact preset constants binding (source-verified table; impl-test, no baseline needed). | Approved — binding |
| RENDER-009 | DEC-06 | **Resolved**: interaction constants preserved under faithful reproduction; documented corrections permitted. | Approved — binding |
| RENDER-010 | DEC-08 | **Amended**: independence of preview/capture framing retained; the reference's default (capture-aspect-only) is no longer the default — output-matching default per REQ-RENDER-014. Documented intentional divergence from reference behavior. | Approved — binding |
| RENDER-011 | DEC-02 | — | Approved — binding |
| RENDER-012 | DEC-02 | — | Approved — binding |
| RENDER-013 | DEC-06/11 | **Resolved**: decorative particle field is in first-release scope (DEC-11 item 6); VIS deferred. | Approved — deferred verification |
| RENDER-014 | DEC-08 | **NEW**. Configurable preview/capture framing: output-matching default; independent framing permitted; configurable fit/crop/letterbox; avatar proportions preserved across aspect ratios; framing differences predictable and documented. Provenance: DEC-08. Intentional improvement over reference default behavior. | Approved — binding |

## REQ-ANIM (04-animation-and-deformation.md) — 15

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| ANIM-001 | DEC-07 | Integrator binding as stated (numerical fidelity). | Approved — binding |
| ANIM-002 | DEC-07 | **Resolved**: 35-channel table + constants binding; transcription from bundle 3189–3223 is future work. | Approved — binding |
| ANIM-003 | DEC-07 | — | Approved — binding |
| ANIM-004 | DEC-07 | Wind signal form binding; scheduler constants preserved under numerical fidelity (SHOULD-level feel allowances from the draft are superseded by DEC-07's preserve-constants default; corrections need documented review). | Approved — binding |
| ANIM-005 | DEC-07 | — | Approved — binding |
| ANIM-006 | DEC-07 | Coupling table binding; VIS deferred. | Approved — binding |
| ANIM-007 | DEC-07 | — | Approved — binding |
| ANIM-008 | DEC-07 | — | Approved — binding |
| ANIM-009 | DEC-07/11 | Expression/toggle set in first-release scope. | Approved — binding |
| ANIM-010 | DEC-06/11 | **Resolved**: FX overlay set in first-release scope (DEC-11 item 6); VIS deferred. | Approved — deferred verification |
| ANIM-011 | DEC-07 | — | Approved — binding |
| ANIM-012 | DEC-07 + CLAR (Q-03) | **Resolved (Q-03)**: user-facing label "Speech Animation Preview" (approved divergence, DEF-07 corrected); formulas and cycle behavior binding as drafted. | Approved — binding |
| ANIM-013 | DEC-07 | — | Approved — binding |
| ANIM-014 | DEC-02 | — | Approved — binding |
| ANIM-015 | DEC-03 | **Resolved**: data-derived values are the SHOULD-level default (imported user packages per DEC-03); retaining hardcoded bundled-model parity requires an explicit documented decision, not silence. | Approved — binding (SHOULD level) |

## REQ-TRACK (05-tracking-and-input.md) — 17 original + 1 new

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| TRACK-001 | DEC-04 | **Resolved**: all five sources required. | Approved — binding |
| TRACK-002 | DEC-04 | **Amended**: VTS-plugin WebSocket server required with reference bounds, EXCEPT connection approval is explicit-by-default (DEF-14 corrected) and network bind scope is configurable/restricted-by-default (REQ-TRACK-018). Protocol-specific authorization/source-validation detail deferred to architecture. | Approved — binding |
| TRACK-003 | DEC-04 | Required; verification blocked on packet-format fixture acquisition (evidence task). | Approved — deferred verification |
| TRACK-004 | DEC-04 | Required; private-LAN/allowlist restriction aligns with DEC-04 restricted-by-default; enforcement detail in architecture (DEF-13 posture retained). | Approved — binding |
| TRACK-005 | DEC-04 | Required; landmarker provenance/model choice deferred to technology evaluation (UL-04); behavior contract binding. | Approved — binding |
| TRACK-006 | DEC-07 | Arithmetic binding. **UL-05 still blocks** physical axis semantics — must not be fabricated; resolve via upstream documentation or authorized controlled measurement. | Approved — deferred verification (axis semantics only) |
| TRACK-007 | DEC-07 + CLAR (Q-02) | **Resolved (Q-02)**: 1.18 webcam cap intentionally retained in its verified context (DEF-12 retained; not harmonized); regression vectors encode the reference value. | Approved — binding |
| TRACK-008 | DEC-07 | Binding. | Approved — binding |
| TRACK-009 | DEC-07 | Binding. | Approved — binding |
| TRACK-010 | DEC-07 | Binding. | Approved — binding |
| TRACK-011 | DEC-04/07 | Binding. | Approved — binding |
| TRACK-012 | DEC-07 | Binding. | Approved — binding |
| TRACK-013 | DEC-07 + CLAR (Q-02) | **Resolved (Q-02)**: 1.14 mapper cap intentionally retained (DEF-12 retained); requirement binds as drafted. | Approved — binding |
| TRACK-014 | DEC-07 | Binding. | Approved — binding |
| TRACK-015 | DEC-07 | Binding. | Approved — binding |
| TRACK-016 | DEC-02 | Binding. | Approved — binding |
| TRACK-017 | DEC-07 | Defaults binding as defaults; tunability retained. | Approved — binding |
| TRACK-018 | DEC-04 | **NEW**. Network exposure policy: all externally reachable tracking interfaces are configurable and restricted by default (loopback/private scope default); explicit connection approval by default where the protocol supports it; no automatic approval by default. Provenance: DEC-04. Intentional security divergence from reference default. | Approved — binding |

## REQ-INPUT (05-tracking-and-input.md) — 6 original + 1 new

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| INPUT-001 | DEC-02 | — | Approved — binding |
| INPUT-002 | DEC-02 | — | Approved — binding |
| INPUT-003 | DEC-02 | — | Approved — binding |
| INPUT-004 | DEC-02/11 + CLAR (Q-01) | **Resolved (Q-01)**: reference dispatch precedence (custom-toggle shadowing of built-ins) retained as the approved default (DEF-11 retained); maps user-remappable via REQ-INPUT-007; no built-in precedence or mandatory conflict resolution required. | Approved — binding |
| INPUT-005 | DEC-04 | — | Approved — binding |
| INPUT-006 | DEC-04 | Full-release guarantee binding; keep-alive optimization permitted, not required (DEF-19). | Approved — binding |
| INPUT-007 | DEC-11 | **NEW**. User-remappable hotkeys: all hotkey bindings (built-in digit map, R, walk/rotate, manifest custom toggles) MUST be user-remappable and the mapping persisted. Provenance: DEC-11 item 7. | Approved — binding |

## REQ-MODEL (06-model-creation-and-import.md) — 10

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| MODEL-001 | DEC-01/11 | Native desktop pickers on all three platforms. | Approved — binding |
| MODEL-002 | DEC-03/11 | Format contract; Windows-reserved-name rule applies on Windows. | Approved — binding |
| MODEL-003 | DEC-02/11 | Hardening binding; platform-specific name rules per platform. | Approved — binding |
| MODEL-004 | DEC-02 | Validation binding; "meet or exceed" reference mitigation stands. | Approved — binding |
| MODEL-005 | DEC-02/11 | Single persistent import behavior (see MODEL-008 disposition). | Approved — binding |
| MODEL-006 | DEC-02 | — | Approved — binding |
| MODEL-007 | DEC-02/11 | — | Approved — binding |
| MODEL-008 | DEC-01 | **Superseded/inapplicable**: DEC-01 fixes desktop-only scope; the session-only "web host" import path has no applicable host. Single persistent import behavior (REQ-MODEL-005) is the sole obligation; DEF-16 closed as inapplicable. Identifier preserved, not deleted. | Superseded |
| MODEL-009 | DEC-13 | **Resolved**: supported authoring-loop verification exists via the development/test-build QA surface (deterministic loading/inspection); production builds expose no advanced QA interface. | Approved — binding |
| MODEL-010 | DEC-11 | Approved as part of approved import workflows (actionable, user-visible errors). | Approved — binding |

## REQ-OUTPUT (07-frame-output-and-interoperability.md) — 10 original + 1 new

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| OUTPUT-001 | DEC-05 | — | Approved — binding |
| OUTPUT-002 | DEC-05/08 | RGBA8 + envelope binding; discrete preset list SHOULD-level; framing interaction per REQ-RENDER-014. | Approved — binding |
| OUTPUT-003 | DEC-05/06 | Alpha semantics binding ("Preserve correct alpha semantics"). | Approved — binding |
| OUTPUT-004 | DEC-05 | **Amended**: reference-parity orientation no longer required (UL-02 released from compatibility-blocking status); define/document/verify self-consistent orientation remains binding for every supported mechanism. | Approved — binding |
| OUTPUT-005 | DEC-02 | — | Approved — binding |
| OUTPUT-006 | DEC-09 | Cap structure binding; nominal 60 FPS target provisional, benchmarks pending. | Approved — deferred numerical thresholds |
| OUTPUT-007 | DEC-05 | Backpressure pattern binding for the chosen mechanism. | Approved — binding |
| OUTPUT-008 | DEC-05 | Readback-overlap/self-healing pattern binding (SHOULD-level as drafted). | Approved — binding |
| OUTPUT-009 | DEC-05 | Lifecycle/recovery pattern binding; concrete timers SHOULD-level. | Approved — binding |
| OUTPUT-010 | DEC-05 | Consumer guidance required per platform/mechanism (content platform-appropriate; wording free). | Approved — binding |
| OUTPUT-011 | DEC-05/01/11 | **NEW**. Platform-appropriate broadcast output: transparent frame output to OBS/compatible compositors on all supported desktop platforms; Windows Spout2 compatibility retained; suitable macOS and Linux output capabilities provided (mechanisms deferred to technology evaluation); correct alpha and documented, verified orientation on every platform. Provenance: DEC-05. | Approved — deferred verification (platform interop tests) |

## REQ-UI (08-interface-and-workflows.md) — 14

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| UI-001 | DEC-02 | — | Approved — binding |
| UI-002 | DEC-11 | Primary workflow in first release. | Approved — binding |
| UI-003 | DEC-11 | — | Approved — binding |
| UI-004 | DEC-02 | — | Approved — binding |
| UI-005 | DEC-02 | — | Approved — binding |
| UI-006 | DEC-11 | Includes the user-facing animation pause control (with REQ-RUNTIME-001). | Approved — binding |
| UI-007 | DEC-02 | — | Approved — binding |
| UI-008 | DEC-04 | **Resolved**: all per-source panels exist (all three external integrations retained); VBridger panel reflects explicit-approval default (no auto-approve-by-default). | Approved — binding |
| UI-009 | DEC-07 | — | Approved — binding |
| UI-010 | DEC-05 | Controls platform-appropriate; CPU-share/compat toggle exists only if the chosen Windows mechanism has an analog. | Approved — binding |
| UI-011 | DEC-13 | **Amended**: status surface is a production diagnostics obligation (REQ-NFR-015); state export split per DEC-13 (production diagnostics vs dev/test inspection). | Approved — binding |
| UI-012 | DEC-02 + CLAR (Q-04) | **Resolved (Q-04)**: applicable server-side configuration (tracking ports, output sender name) persists across restarts — intentional divergence from the reference's session scope; DEC-04 network posture unaffected; persistence mechanism deferred to architecture. | Approved — binding |
| UI-013 | DEC-13 | **Resolved**: startup-failure visibility approved as part of production troubleshooting obligations (DEF-17 corrected). | Approved — binding |
| UI-014 | DEC-02 | — | Approved — binding |

## REQ-RUNTIME (09-runtime-and-nonfunctional.md) — 6

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| RUNTIME-001 | DEC-11 | **Amended**: pause is a user-facing shipping control (first-release scope), not debug-only. | Approved — binding |
| RUNTIME-002 | DEC-02 | — | Approved — binding |
| RUNTIME-003 | DEC-13 | Deterministic stepping required in development/test builds; not exposed in production (DEF-10 corrected). | Approved — binding |
| RUNTIME-004 | DEC-02 | — | Approved — binding |
| RUNTIME-005 | DEC-02 | — | Approved — binding |
| RUNTIME-006 | DEC-04 | **Resolved**: servers retained for all three integrations; bounds binding plus DEC-04 network policy (REQ-TRACK-018). | Approved — binding |

## REQ-NFR (09-runtime-and-nonfunctional.md) — 14 original + 1 new

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| NFR-001 | DEC-09 | **Amended**: nominal 60 FPS output target recorded as provisional; concurrent tracking+animation+rendering+output while broadcasting is binding; enforceable budgets from benchmarking. Not an unconditional guarantee. | Approved — deferred numerical thresholds |
| NFR-002 | DEC-09 | Latency budget from empirical benchmarking; none invented. | Approved — deferred numerical thresholds |
| NFR-003 | DEC-09 | Leak-freedom binding; memory/GPU ceilings from benchmarking. | Approved — deferred numerical thresholds |
| NFR-004 | DEC-09 | **Resolved**: background/minimized continuation while broadcasting is a binding product behavior; measurable criterion from benchmarking. | Approved — deferred numerical thresholds |
| NFR-005 | DEC-02 | — | Approved — binding |
| NFR-006 | DEC-07 | Clamps and determinism discipline binding. | Approved — binding |
| NFR-007 | DEC-02 | — | Approved — binding |
| NFR-008 | DEC-13 | **Resolved**: gating/production restriction of advanced QA surfaces approved (DEF-10 corrected); trusted-IPC verification binding. | Approved — binding |
| NFR-009 | DEC-04/10 | **Amended**: local processing + no telemetry binding; permitted egress = user-selected integrations only, restricted by default (DEC-04). | Approved — binding |
| NFR-010 | DEC-13 | **Resolved**: QA hook surface required in development/test builds, absent from production. | Approved — binding |
| NFR-011 | DEC-10 | **Resolved**: license/notice preservation binding (DEF-03 corrected); dependency license compatibility evaluated before adoption. | Approved — binding |
| NFR-012 | DEC-11 | **Resolved**: standard desktop accessibility binding (keyboard navigation, accessible control labels, readable interface design) as first-release acceptance criteria; enhanced accessibility deferred (FC-07) and not mandatory. | Approved — binding |
| NFR-013 | DEC-01/10 | **Resolved**: macOS + Windows + Linux; Apple Silicon macOS primary/first-stable; min OS versions and extra architectures unspecified (open sub-item, pinned before platform work); signing/packaging deferred (DEC-10). | Approved — binding |
| NFR-014 | DEC-10 | **Resolved**: MIT project license; independent artwork/branding; no bundled unauthorized reference artwork; public source + downloadable releases; user-supplied compatible packages accepted. | Approved — binding |
| NFR-015 | DEC-13 | **NEW**. Production diagnostics: production builds expose runtime statistics, tracking status, output status, and troubleshooting information; diagnostics comply with privacy requirements; no advanced QA manipulation interface in production. Provenance: DEC-13. | Approved — binding |

## REQ-COMPAT (10-compatibility.md) — 8

| ID | Decisions | Notes | Approval status |
|---|---|---|---|
| COMPAT-001 | DEC-03 | Backward-compatible loading binding; extended format per REQ-AVATAR-014; forward compatibility not required. | Approved — binding (visual equivalence verification deferred) |
| COMPAT-002 | DEC-03 | Full key inventory + semantics binding; extensions documented additively only. | Approved — binding |
| COMPAT-003 | DEC-04 | All three protocols required; compatibility standard = functional with two documented divergences (explicit-approval default, restricted-by-default network). UDP fixtures pending. | Approved — deferred verification (interop fixtures) |
| COMPAT-004 | DEC-07 | Numerical equivalence (option a) selected; deterministic regression contract; DEF-12 pending. | Approved — binding |
| COMPAT-005 | DEC-06 | Faithful reproduction; pixel-identity not mandatory; thresholds pending controlled baseline measurements. | Approved — deferred verification |
| COMPAT-006 | DEC-05 | Platform-appropriate interop; Windows Spout2 retained; orientation self-consistent; byte-level protocol identity not required. | Approved — deferred verification (platform interop tests) |
| COMPAT-007 | DEC-11/08 | Goal-level workflow compatibility with approved improvements (framing default, remappable hotkeys, pause control). | Approved — binding |
| COMPAT-008 | DEC-02 | **Excluded — not required**: no settings-migration obligation; no UI visual reproduction obligation. Q-04 (settings persistence, doc 16) does not alter this: persistence concerns angelsword-rs's own configuration only. | Excluded — not required |

## Superseded and inapplicable identifiers

| ID | Disposition | Basis |
|---|---|---|
| REQ-MODEL-008 | Superseded/inapplicable — preserved, not deleted | DEC-01 desktop-only scope removes the session-only host path; REQ-MODEL-005 is the sole persistence obligation. DEF-16 closed as inapplicable. |

No other identifier was deleted, renumbered, or silently dropped. Original count 126; after
consolidation: 126 preserved + 6 new = **132** identifiers (1 approved-as-superseded and
1 excluded are counted within the 132). Phase 2C introduced no new identifiers; it closed the
four supplementary clarifications (Q-01..Q-04, doc 16) by amending the notes above.

## New-requirement provenance summary

| New ID | Provenance (decision) |
|---|---|
| REQ-AVATAR-014 | DEC-03 (documented format extensions) |
| REQ-RENDER-014 | DEC-08 (configurable framing, output-matching default) |
| REQ-TRACK-018 | DEC-04 (network policy, explicit approval defaults) |
| REQ-OUTPUT-011 | DEC-05 (platform-appropriate broadcast output) |
| REQ-INPUT-007 | DEC-11 (user-remappable hotkeys) |
| REQ-NFR-015 | DEC-13 (production diagnostics) |

New requirements carry no reference evidence citation by design: their authority is the
owner decision, not the reference corpus. Evidence classification for all six: owner-decision
derived (a stated sub-class of Approved; not reference-derived).