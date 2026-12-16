# 14 — Project-Owner Decision Register

Consolidated register of every significant unresolved product/scope decision. No option is selected
here. Technology selections (languages, frameworks, libraries, rendering APIs) are deliberately
**excluded** — they belong to the subsequent technology-evaluation phase; DEC-05 is scoped to
product-level interoperability outcomes, not mechanism choice.

Status of all entries: **Open — pending owner decision.**

---

## DEC-01 — Target platform support

- **Question**: Which platforms must angelsword-rs support (Windows-only, Windows + macOS/Linux,
  web-hosted session)?
- **Reference evidence**: Reference is Windows x64 only; Spout2, PowerShell fallback, Windows
  reserved-name rules are platform-specific (research/01, 02, 08). The reference's web-fallback
  import path suggests non-persistent hosting was contemplated (research/12 #16).
- **Why it matters**: Determines packaging (REQ-NFR-013), import persistence behavior
  (REQ-MODEL-008/DEF-16), which reference behaviors are even meaningful, and feasibility of
  Spout2-class output (DEC-05).
- **Options** (product-level): (a) Windows-only parity focus; (b) cross-desktop; (c) desktop +
  web-session tier; (d) other.
- **Consequences**: (a) simplest, enables Spout-class output natively; (b) widens test matrix,
  some reference behaviors (Spout, PowerShell path) become meaningless; (c) two import/persistence
  behaviors to define; (d) n/a.
- **Affected**: REQ-MODEL-008, REQ-NFR-013, REQ-OUTPUT family (via DEC-05), REQ-RUNTIME-005.

## DEC-02 — Overall compatibility ambition

- **Question**: What degree of compatibility with the reference product is a project goal —
  behavioral parity where cheap, contract-level compatibility, or "inspired-by" with free
  reinvention?
- **Reference evidence**: The corpus defines a complete behavioral baseline (research/00–14) but no
  user-base or ecosystem data.
- **Why it matters**: Sets the bar for every REQ-COMPAT dimension and how much of the reference's
  incidental behavior (quirks, defaults, session-vs-persistent settings split — REQ-UI-012) is
  inherited.
- **Options**: (a) strict behavioral parity (all verified behavior, defects included unless
  separately dispositioned); (b) contract-level (formats, protocols, output alpha semantics) with
  free internal behavior; (c) inspiration only.
- **Consequences**: (a) maximum fidelity work + defect decisions everywhere; (b) pragmatic middle;
  (c) fastest but loses returning-user value.
- **Affected**: all REQ-COMPAT-001..08; REQ-UI-012 (settings persistence split).

## DEC-03 — Existing avatar asset compatibility

- **Question**: Must externally authored "reference-format" avatar packages (manifest + parts +
  optional rig/sprites) load and behave compatibly, including the exact semantic layer vocabulary
  and per-model camera presets? May angelsword-rs ship or accept reference artwork?
- **Reference evidence**: Schema fully documented (research/04); third-party ecosystem unknown;
  bundled-avatar hardcoded coupling exists in the reference (research/06 §7, DEF-relevant
  REQ-ANIM-015); reference artwork is third-party IP (research/02).
- **Why it matters**: Determines whether REQ-AVATAR-002..010 are a binding external format contract
  or an internal design; drives REQ-ANIM-015 (palette-independent derivation vs hardcoded parity).
- **Options**: (a) full schema compatibility + accept reference-format packages; (b) compatible
  schema, no reference artwork shipped; (c) new format, one-time converter; (d) new format only.
- **Consequences**: (a)/(b) freeze the schema as public contract; (c) conversion work; (d) no
  existing packages usable. Shipping reference artwork additionally requires explicit IP
  authorization (interacts DEC-10).
- **Affected**: REQ-AVATAR-001..010, REQ-AVATAR-013, REQ-COMPAT-001/002, REQ-ANIM-015, REQ-MODEL-002.

## DEC-04 — External tracking interoperability and server posture

- **Question**: Which external tracking peers must work (VBridger/VTS-plugin WebSocket, VTS Mobile
  UDP, iFacialMocap UDP, none)? If retained: bind scope (loopback vs LAN), and is connection
  auto-approve default ON (reference) or OFF?
- **Reference evidence**: Three protocols with verified server bounds (research/07 §1–3);
  auto-approve default ON (main.cjs:644; DEF-14); LAN-only enforcement source-derived (DEF-13).
- **Why it matters**: Largest single scope lever after output; drives REQ-TRACK-002..004,
  REQ-RUNTIME-006, UI panels (REQ-UI-008), and the security baseline.
- **Options**: (a) all three peers; (b) VBridger/VTS-plugin only (best-documented protocol);
  (c) local sources only (webcam + mic), no network servers; (d) subset per owner.
- **Consequences**: (a)/(b) require protocol conformance work + fixtures (UDP formats undocumented
  in corpus); (c) removes an entire server subsystem and its attack surface; auto-approve OFF is a
  deliberate safety divergence from the reference default.
- **Affected**: REQ-TRACK-001..004, REQ-RUNTIME-006, REQ-UI-008, DEF-13, DEF-14, COMPAT-003.

## DEC-05 — Frame-output interoperability

- **Question**: What must frame output achieve: (a) Spout2 compatibility so OBS Spout2-Capture works
  as documented; (b) "any mechanism OBS/compositing apps support" (owner picks candidates in tech
  evaluation); (c) internal-only preview with output deferred? Independently: must frames be
  orientation-identical to the reference pipeline (currently Unresolved, UL-02), or is a
  well-documented self-consistent contract sufficient?
- **Reference evidence**: Purpose and alpha semantics verified (research/09); mechanism is one
  PyInstaller-helper implementation; end-to-end orientation Partially-Unresolved (research/13 #8).
- **Why it matters**: Defines the product's core deliverable contract (REQ-OUTPUT family) and the
  technology-evaluation brief; orientation question must be answered regardless (REQ-OUTPUT-004).
- **Consequences**: (a) constrains mechanism choice on Windows; (b) maximizes freedom, requires
  per-mechanism alpha/orientation documentation; (c) shrinks initial scope sharply.
- **Affected**: REQ-OUTPUT-001..010, REQ-UI-010, COMPAT-006, DEF-04, NFR-002.

## DEC-06 — Visual fidelity expectations (and baseline authorization)

- **Question**: (1) What visual fidelity is required — pixel-class parity with the reference render,
  functional equivalence ("same 2.5D look and alpha correctness"), or free art direction within the
  format? (2) Since the reference was never executed (UL-07), does the owner authorize obtaining a
  runtime/visual baseline (executing the reference under controlled conditions, or other approved
  means), or are compatibility claims limited to verified formulas/contracts?
- **Reference evidence**: Rendering semantics verified as source (research/04/05); procedural mouth
  shader visually unverified (UL-08); no reference imagery exists in the evidence base.
- **Why it matters**: Determines whether REQ-RENDER/REQ-ANIM-010 visual criteria are binding, and
  whether any visual compatibility claim can ever be accepted.
- **Options**: (1a) parity / (1b) functional equivalence / (1c) free; (2a) authorize baseline
  capture / (2b) contract-level claims only.
- **Consequences**: Parity without a baseline is unverifiable — (1a) forces (2a); (1b)+(2b) is
  coherent and cheapest; camera/interaction constants (REQ-RENDER-008/009) bind only under parity.
- **Affected**: REQ-RENDER-003/004/009, REQ-ANIM-010, COMPAT-005, all VIS acceptance criteria.

## DEC-07 — Animation behavior compatibility degree

- **Question**: Is animation compatibility numerical (same equations + same 35-spring constant table
  + same coupling coefficients, verifiable by deterministic test vectors) or functional (same
  qualitative motion)? Includes treatment of the eye-open cap asymmetry (DEF-12: 1.14 vs 1.18) and
  smoothing defaults (REQ-TRACK-017).
- **Reference evidence**: Full mathematics verified as source (research/06/07); "felt behavior"
  never observed (UL-07).
- **Why it matters**: Numerical equivalence is testable now and freezes the constant tables as
  contracts; functional equivalence frees implementation but abandons cross-checkability of the
  richest verified evidence in the corpus.
- **Affected**: REQ-ANIM-001..009, REQ-TRACK-012..017, COMPAT-004, DEF-12.

## DEC-08 — Capture-vs-preview framing behavior

- **Question**: Should the output-resolution/aspect behavior keep the reference's
  capture-camera-aspect-only semantics (broadcast framing can differ from preview — DEF-06), or
  adopt preview-matching framing (letterbox/crop/fit options)?
- **Reference evidence**: research/12 #6 (8496–8498); classified "observable behavior, not
  necessarily a defect".
- **Why it matters**: User-visible streaming behavior; small implementation cost either way but
  must be chosen before output work.
- **Affected**: REQ-RENDER-010, REQ-OUTPUT-002, COMPAT-006.

## DEC-09 — Performance, latency, and resource targets

- **Question**: What measurable targets apply: render/output frame rate, end-to-end output latency
  budget, memory/GPU ceilings, UI responsiveness criterion, and background-rendering policy
  (reference keeps rendering alive when backgrounded)?
- **Reference evidence**: None measured (UL-07); source constants (60 fps pacing, 250 ms gate,
  restart timers) are configuration, not guarantees.
- **Why it matters**: REQ-NFR-001..004 currently have no acceptance thresholds; PERF methods cannot
  be written into test plans without them.
- **Options**: owner-set targets, or "measure reference first" (requires DEC-06(2a) authorization),
  or "define on first working build".
- **Affected**: REQ-NFR-001..004, REQ-OUTPUT-006, REQ-AVATAR-012, NFR-002 latency budget.

## DEC-10 — Licensing, attribution, and distribution

- **Question**: (1) angelsword-rs license; (2) third-party attribution/notice policy (reference
  shipped none — DEF-03); (3) distribution/packaging/signing expectations; (4) explicit ruling on
  reuse of reference assets/artwork/branding (interacts DEC-03).
- **Reference evidence**: research/02 (license inventory, missing notices); reference assets are
  Angel's Sword Studios IP; research grants no reuse rights.
- **Why it matters**: Hard legal constraint: **no reference assets may enter angelsword-rs
  artifacts without authorization** (REQ-NFR-014 interim rule); dependency policy (REQ-NFR-011).
- **Affected**: REQ-NFR-011, REQ-NFR-013, REQ-NFR-014, DEF-03, DEC-03 artwork question.

## DEC-11 — Initial release scope

- **Question**: Which subsystems ship in the first release: full workflow set (broadcast, import,
  manual posing, all FX), or a reduced core (e.g. webcam tracking + transparent output + basic
  toggles)? Includes: hotkey remappability (reference: hardcoded — Proposed extension), shipped
  pause control (reference: debug-only), decorative FX set (REQ-ANIM-010/RENDER-013), accessibility
  expectations (REQ-NFR-012), and hotkey-order quirk treatment (DEF-11).
- **Reference evidence**: Full workflow inventory research/10; all features Verified present in
  reference.
- **Why it matters**: Determines the acceptance surface of phase 3+ and which REQ-UI/ANIM items are
  binding for v1.
- **Affected**: REQ-UI family scope, REQ-ANIM-010, REQ-RENDER-013, REQ-INPUT-004, REQ-NFR-012,
  COMPAT-007, DEF-11, DEF-18.

## DEC-12 — Future functionality beyond the reference

- **Question**: Is any functionality beyond the reference's established inventory wanted —
  generative/AI-assisted model creation, in-app model editing, TTS/speech, plugin/scripting,
  multi-avatar? (The reference contains none — research/08 §1; this register does not propose any.)
- **Why it matters**: Prevents silent scope creep; any "yes" is new requirements work with its own
  research/evidence needs.
- **Affected**: scope baseline (01-product-scope); currently-excluded items remain excluded until
  answered.

## DEC-13 — Debug/QA surface in production

- **Question**: Should angelsword-rs ship a gated debug/verification interface (deterministic
  stepping, state export, manifest-load hook) in production builds, or restrict it to test builds
  only? (Reference defect DEF-10: 41 hooks ungated in production.)
- **Reference evidence**: research/03 §5, research/12 #10; QA hooks demonstrably enabled the
  reference's authoring/QA loop (research/08 §4).
- **Why it matters**: Tension between testability (REQ-NFR-010, REQ-MODEL-009) and exposure
  (REQ-NFR-008); affects every STATE/MAT verification strategy.
- **Options**: (a) gated production surface (auth/env flag); (b) test-builds-only; (c) none.
- **Affected**: REQ-MODEL-009, REQ-NFR-008, REQ-NFR-010, REQ-RUNTIME-003, DEF-10.

---

## Decision interdependency notes

- DEC-06(2) gates **all** visual acceptance criteria (UL-07).
- DEC-01 gates DEC-05 feasibility and DEF-16 treatment.
- DEC-02 is the umbrella: DEC-03..08 refine it per dimension and can be answered independently.
- DEC-09 and DEC-13 both affect the future test-harness design (not designed here).