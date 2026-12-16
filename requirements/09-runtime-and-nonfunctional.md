# 09 — Runtime and Non-functional Requirements

Requirement families **REQ-RUNTIME** (runtime behavior patterns) and **REQ-NFR** (non-functional).
Performance posture is settled by DEC-09: provisional targets refined through benchmarking —
nominal 60 FPS output target (not an unconditional guarantee), continued operation while
minimized/unfocused, enforceable budgets from empirical results. Platform scope (DEC-01),
licensing/distribution (DEC-10), accessibility (DEC-11), and QA posture (DEC-13) are settled as
recorded in `16-owner-approval-record.md`. **No enforceable numeric performance target exists yet**;
none may be invented. The standing caveat applies: **no reference runtime behavior was ever
observed** (research/13 #7/#10; UL-07) — reference numbers are source constants, not measured
performance.

All requirements: **approval status per `17-requirement-dispositions.md`**.

## Runtime requirements

### REQ-RUNTIME-001 — Single simulation loop with clamped timestep
- **Statement**: Simulation MUST run on a display-refresh loop with dt clamped to [0.001, 0.05] s
  (frame-loop clamp) and per-spring clamping at 0.033 s (REQ-ANIM-001), so tab-resume or stalls
  cannot explode the simulation. A **user-facing pause control** MUST exist in shipping builds
  (DEC-11 item 8): freezing the simulation while loop bookkeeping continues, exposed as a normal
  UI control (REQ-UI-006), not a debug-only API.
- **Classification**: Reference-derived (pause semantics; reference pause was debug-API-only);
  shipping-UI pause approved by DEC-11.
- **Evidence**: research/03 §3 (8966–8971); research/11 §2 (`setPaused` 8960–8964).
- **Dependencies**: REQ-ANIM-001.
- **Acceptance**: A simulated long stall produces no state explosion; pause/resume is exact.
- **Verification**: STATE.

### REQ-RUNTIME-002 — Async race protection
- **Statement**: Every asynchronous operation whose result could land after supersession (model
  load, webcam start, mic start) MUST be guarded by session/sequence tokens so stale results are
  discarded.
- **Classification**: Reference-derived (pattern Verified in three independent sites).
- **Evidence**: research/11 §3 (`Ai` 7787/7820; `sessionSeq` 6861/6946/7109, 7200/7209/7237).
- **Dependencies**: REQ-AVATAR-011, REQ-TRACK-005/008.
- **Acceptance**: Race-condition tests (rapid start/stop/switch cycles) never apply stale results.
- **Verification**: STATE (future harness).

### REQ-RUNTIME-003 — Deterministic simulation stepping (testability anchor)
- **Statement**: The simulation MUST be steppable with fixed dt and injectable inputs (tracking
  batch, visemes, physics kicks) so behavior is reproducible outside real time — the property the
  reference's QA surface demonstrates (41 hooks: `stepPhysics`, `setParams`, `ingestRaw`, etc.).
- **Classification**: Reference-derived (property demonstrated by the reference QA surface); the
  reference's *exposure in production* is a defect (DEF-10), not an obligation.
- **Evidence**: research/03 §5 (8637–8944); research/12 #10.
- **Dependencies**: REQ-NFR-010.
- **Acceptance**: Identical input sequences produce identical state series (bit-level for
  floating-point paths or declared tolerance).
- **Verification**: MAT/I-O (future harness).

### REQ-RUNTIME-004 — Full teardown on shutdown
- **Statement**: On shutdown the application MUST release all devices (webcam, mic), audio
  contexts, output sessions/helpers, GPU resources, and session file handles; no orphan processes
  or held devices may remain.
- **Classification**: Reference-derived.
- **Evidence**: research/03 §6 (beforeunload teardown 8633–8634); research/09 §6 (helper quit/kill);
  research/11 §2.
- **Dependencies**: REQ-OUTPUT-009, REQ-TRACK-005/006.
- **Acceptance**: Post-exit inspection shows no child processes or device holds.
- **Verification**: WF (future, OS-level checks).

### REQ-RUNTIME-005 — Persistence footprint
- **Statement**: Persistent state MUST be limited to: user settings, and imported model packages
  under a user-data area. No other writable locations are required by the reference.
- **Classification**: Reference-derived.
- **Evidence**: research/11 §2 ("localStorage keys only … footprint limited to `userData/models/`").
- **Dependencies**: REQ-UI-012, REQ-MODEL-005.
- **Acceptance**: Inspection shows writes confined to the declared areas.
- **Verification**: INS.

### REQ-RUNTIME-006 — Resource-bounded servers
- **Statement**: The external tracking servers (all three integrations, per DEC-04) MUST enforce
  the reference bounds — client/token caps, packet-size caps, parameter-batch caps, dangerous-key
  filtering, value clamping, and emission throttling (values in REQ-TRACK-002/004) — under the
  DEC-04 network policy (REQ-TRACK-018): configurable bind scope, restricted by default, explicit
  connection approval by default where supported.
- **Classification**: Reference-derived (bounds) with approved DEC-04 network-policy amendments
  (DEF-14 corrected).
- **Evidence**: research/11 §1; research/07 §1/§3.
- **Dependencies**: DEC-04.
- **Acceptance**: Bound-enforcement tests under adversarial load.
- **Verification**: PROTO/STATE (future).

## Non-functional requirements

### REQ-NFR-001 — Real-time performance
- **Statement**: The application MUST sustain concurrent tracking, animation, rendering, and
  broadcast output while broadcasting, **even when minimized or unfocused** (DEC-09). Nominal
  output target: **60 FPS — provisional**, not an unconditional guarantee across all hardware,
  output resolutions, or avatar complexities. Enforceable frame-rate, latency, and pacing budgets
  are established from benchmarking of the reference and native builds (DEC-09); no benchmark has
  been performed and no threshold may be invented.
- **Classification**: Owner-decision derived (DEC-09) with reference pacing constants as context;
  numeric thresholds deferred.
- **Evidence**: DEC-09; research/13 #10 (dynamic claims unmeasured); reference source constants
  (60 fps target, 800 ms FPS windows) are pacing settings, not guarantees.
- **Dependencies**: DEC-09 (settled; benchmarking pending; reference benchmarking requires the
  DEC-06 controlled-measurement conditions).
- **Acceptance**: Per benchmark-established targets: measured under defined workloads including
  minimized/unfocused broadcasting and coexistence with streaming/gaming workloads.
- **Verification**: PERF (deferred).

### REQ-NFR-002 — Frame-output latency
- **Statement**: End-to-end capture-to-consumer latency is unmeasured for the reference; the
  architecture necessarily introduces ≥1 frame of readback overlap latency (REQ-OUTPUT-008). The
  latency budget is established from empirical benchmarking (DEC-09); none exists yet and none may
  be invented.
- **Classification**: Evidence limited + deferred numerical thresholds (DEC-09).
- **Evidence**: research/09 §5 (AUD-L15).
- **Dependencies**: DEC-05 (settled), DEC-09 (benchmarking pending), UL-02 (not blocking).
- **Acceptance**: Per benchmark-established budget: instrumented measurement.
- **Verification**: PERF (deferred).

### REQ-NFR-003 — Resource consumption
- **Statement**: The application SHOULD hold steady-state memory and GPU resource use flat across
  long runs (no leaks across model switches, tracking start/stop cycles, FX toggles). Memory and
  GPU budgets are established from empirical benchmarking (DEC-09); no ceiling exists yet and none
  may be invented.
- **Classification**: Proposed (leak-freedom) / Reference-derived (disposal patterns exist —
  research/11 §2); budgets deferred to benchmarking (DEC-09).
- **Dependencies**: REQ-AVATAR-012, REQ-RUNTIME-004.
- **Acceptance**: Long-run measurement shows bounded resource curves.
- **Verification**: PERF (future).

### REQ-NFR-004 — Responsiveness
- **Statement**: UI interaction MUST remain responsive during tracking and output, and tracking,
  animation, rendering, and broadcast output MUST continue **while broadcasting, even when
  minimized or unfocused** (DEC-09 — the reference's background-throttling-disabled behavior is
  approved as product behavior). The measurable responsiveness criterion comes from benchmarking
  (DEC-09).
- **Classification**: Owner-decision derived (DEC-09); reference context: research/11 §1
  (`backgroundThrottling:false`, main.cjs:951).
- **Dependencies**: DEC-09 (settled; measurable criterion deferred).
- **Acceptance**: Per benchmark-established criterion, including minimized/unfocused operation.
- **Verification**: PERF (deferred).

### REQ-NFR-005 — Reliability
- **Statement**: Single-subsystem failure (one tracking source, output helper, inference delegate)
  MUST NOT take down the application; failure must degrade to the documented fallback or error
  state (REQ-OUTPUT-009, REQ-TRACK-005 CPU fallback, REQ-UI-013).
- **Classification**: Reference-derived (pattern Verified across subsystems).
- **Evidence**: research/11 §5; research/07 §4; research/09 §6.
- **Dependencies**: REQ-UI-013.
- **Acceptance**: Fault-injection tests per subsystem.
- **Verification**: STATE/WF (future).

### REQ-NFR-006 — Determinism and numerical stability
- **Statement**: Given identical inputs and step schedule, simulation state MUST be reproducible
  (REQ-RUNTIME-003); all normalizations/clamps documented in this specification (spring bounds,
  response-curve caps, packet clamps) MUST hold under extreme inputs (NaN, ±inf, ±1000-range
  tracking floats — reference clamps at ±1000 at the server boundary).
- **Classification**: Reference-derived (clamps) + Proposed (global determinism discipline).
- **Evidence**: research/07 §1 (float clamp ±1000); research/06 §1 (dt clamps).
- **Dependencies**: REQ-RUNTIME-003.
- **Acceptance**: Extreme-input fuzz suite produces no NaN propagation into rendered state.
- **Verification**: MAT (future).

### REQ-NFR-007 — Security: input sanitization
- **Statement**: All externally supplied data (tracking parameter keys/values, manifests, rigs,
  archive entries, hotkey strings) MUST be sanitized against prototype-pollution and injection
  patterns at every trust boundary (reference implements three independent layers).
- **Classification**: Reference-derived (pattern Verified).
- **Evidence**: research/11 §3 (`Mi()` 7322; `ingestRawBatch` filter 5944; `DANGEROUS_KEYS` +
  `sanitizeManifest`).
- **Dependencies**: REQ-TRACK-011, REQ-MODEL-003/004.
- **Acceptance**: `__proto__`/`constructor`/`prototype` key fixtures rejected at each boundary.
- **Verification**: I/O (fixtures).

### REQ-NFR-008 — Security: privileged surface minimization
- **Statement**: Debug/QA and developer surfaces present in production builds MUST be gated or
  removed — **resolved (DEC-13)**: advanced QA manipulation interfaces are excluded from
  production builds (the reference's 41 ungated production hooks, DEF-10, are corrected); IPC
  surfaces MUST verify caller trust (reference pattern: `isTrustedIpcEvent` on every handler).
- **Classification**: Reference-derived (trust-check pattern) + DEC-13-approved gating.
- **Evidence**: research/03 §1/§5; research/11 §1 (DevTools gating 196–210); research/12 #10.
- **Dependencies**: DEF-10.
- **Acceptance**: Production inspection shows no ungated debug API; untrusted IPC fixtures denied.
- **Verification**: INS; I/O (future).

### REQ-NFR-009 — Privacy
- **Statement**: Webcam and microphone data MUST be processed locally and MUST NOT leave the
  machine except through the user's explicitly configured tracking/output destinations; no
  telemetry, analytics, or network calls beyond the user-selected integrations exist in the
  reference (Verified: only LAN tracking and loopback IPC are outbound-capable paths —
  research/08 §1); angelsword-rs MUST maintain this property, with permitted egress equal to the
  user-selected integrations under the DEC-04 restricted-by-default network policy.
- **Classification**: Reference-derived + Proposed (explicit no-telemetry obligation), approved;
  network defaults per DEC-04.
- **Evidence**: research/08 §1 (no network calls to AI services; outbound paths enumerated).
- **Dependencies**: REQ-TRACK-018, REQ-OUTPUT family (permitted egress definition).
- **Acceptance**: Network-capture inspection during normal operation shows only user-selected
  destinations; defaults expose no unintended egress.
- **Verification**: INS (future runtime).

### REQ-NFR-010 — Testability
- **Statement**: The application MUST expose, **in development and test builds** (DEC-13),
  deterministic stepping, controlled input injection, and state inspection sufficient to verify
  every MAT/STATE acceptance criterion in this specification; production builds expose no advanced
  QA manipulation interface (REQ-NFR-008).
- **Classification**: Proposed (inferring the reference's QA practice, research/03 §5/10 §4);
  build gating approved by DEC-13.
- **Dependencies**: REQ-RUNTIME-003, REQ-UI-011.
- **Acceptance**: Each acceptance method in requirements/13 has a corresponding hook surface.
- **Verification**: INS.

### REQ-NFR-011 — Maintainability and dependency management
- **Statement**: The project SHOULD minimize third-party runtime dependencies and vendor only what
  a subsystem requires; every included dependency MUST have its license recorded (the reference
  shipped six-plus third-party components with **no** license texts or OSS notices — a compliance
  deficiency, DEF-03, corrected per DEC-10); **dependency licensing compatibility with the MIT
  project license MUST be evaluated before adoption** (DEC-10).
- **Classification**: Proposed (discipline) with reference-derived fact (compliance gap);
  attribution posture approved by DEC-10.
- **Evidence**: research/02 (licensing observations); research/12 #3.
- **Dependencies**: DEC-10 (settled).
- **Acceptance**: Dependency inventory with license texts present in distribution; license-
  compatibility assessment recorded for each dependency before adoption.
- **Verification**: INS.

### REQ-NFR-012 — Accessibility
- **Statement**: **Resolved (DEC-11)**: standard desktop accessibility is binding first-release
  scope — keyboard navigation of all functionality, accessible control labels, and readable
  interface design. Enhanced accessibility (screen-reader optimization beyond labels, contrast
  customization, motion-reduction options, alternative input) is **partially deferred**
  (FC-07, `18-future-candidates.md`): not mandatory initial-release acceptance criteria; to be
  considered in future architecture/UI planning without imposing unspecified features now.
  Architecture SHOULD avoid unnecessary barriers to future accessibility improvement (DEC-11).
- **Classification**: Owner-decision derived (DEC-11); the reference establishes no accessibility
  behavior either way (research/10).
- **Dependencies**: DEC-11 (settled).
- **Acceptance**: Keyboard-only operation of the full control surface; every control exposes an
  accessible label; interface text meets readable-design criteria (specific readability criteria
  to be enumerated in UI planning — technology-independent).
- **Verification**: WF; INS (impl-test phase).

### REQ-NFR-013 — Platform and packaging
- **Statement**: **Resolved (DEC-01)**: target platforms are macOS, Windows, and Linux; Apple
  Silicon macOS is the primary development and initial stable release target; Windows and Linux
  are eventual supported platforms; simultaneous initial releases are not required.
  **Unspecified (owner-acknowledged open sub-item)**: minimum OS versions and additional CPU
  architectures — to be pinned before platform implementation work. Packaging formats, code
  signing/notarization, and distribution channels are deferred (DEC-10); public source
  distribution and platform-appropriate downloadable releases are required (DEC-10).
- **Classification**: Owner-decision derived (DEC-01/DEC-10).
- **Dependencies**: DEC-01, DEC-10 (settled; signing/packaging deferred).
- **Acceptance**: First stable release builds and runs on Apple Silicon macOS; subsequent
  platform support per DEC-01; min-version/architecture decisions recorded before platform work.
- **Verification**: Runtime observation (impl-test/release phase).

### REQ-NFR-014 — Licensing and attribution
- **Statement**: **Resolved (DEC-10)**: the project license is **MIT**; applicable third-party
  licenses, copyright notices, and attribution MUST be preserved (REQ-NFR-011); artwork and
  branding are independent; compatible user-supplied avatar packages are accepted; **no
  unauthorized reference artwork or proprietary resources are bundled** (the reference assets
  belong to Angel's Sword Studios; the research phase established no reuse rights — this hard
  constraint stands). Public source distribution and platform-appropriate downloadable releases
  are required; signing/notarization/packaging technologies and release channels are deferred.
- **Classification**: Owner-decision derived (DEC-10).
- **Evidence**: research/02 §first-party table; reference README/package.json authorship.
- **Dependencies**: DEC-10 (settled).
- **Acceptance**: License file present and MIT; dependency notices complete; asset-provenance
  review shows no reference artwork or branding in repository artifacts.
- **Verification**: INS (asset provenance review).

### REQ-NFR-015 — Production diagnostics (new — DEC-13)
- **Statement**: Production builds MUST expose useful runtime statistics, tracking status, output
  status, and troubleshooting information to the user (see REQ-UI-011/013). Diagnostic output
  MUST comply with project privacy requirements (AGENTS.md sanitization rules; REQ-NFR-009):
  diagnostics MUST NOT expose personal identifiers or private absolute paths. Advanced QA
  manipulation interfaces MUST NOT be present in production builds (REQ-NFR-008). This
  intentionally corrects the reference's ungated production QA exposure (DEF-10) while keeping
  production useful for troubleshooting.
- **Classification**: Owner-decision derived (DEC-13).
- **Evidence**: `16-owner-approval-record.md` DEC-13; reference contrast: research/03 §5,
  research/12 #10, research/12 #17.
- **Dependencies**: REQ-UI-011, REQ-UI-013, REQ-NFR-008/009/010.
- **Acceptance**: Production build presents runtime statistics, tracking/output status, and
  actionable troubleshooting information; no advanced QA interface present; diagnostic output
  passes a privacy scan.
- **Verification**: INS; WF (impl-test phase).