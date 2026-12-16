# 09 — Runtime and Non-functional Requirements

Requirement families **REQ-RUNTIME** (runtime behavior patterns) and **REQ-NFR** (non-functional).
No numeric performance, latency, hardware, or platform targets are invented; where the reference
establishes no measurable target, the requirement is marked as needing owner approval (DEC-09) or
future measurement. The standing caveat applies: **no reference runtime behavior was ever observed**
(research/13 #7/#10; UL-07) — reference numbers are source constants, not measured performance.

All requirements: approval status **Draft — pending owner review**.

## Runtime requirements

### REQ-RUNTIME-001 — Single simulation loop with clamped timestep
- **Statement**: Simulation MUST run on a display-refresh loop with dt clamped to [0.001, 0.05] s
  (frame-loop clamp) and per-spring clamping at 0.033 s (REQ-ANIM-001), so tab-resume or stalls
  cannot explode the simulation. A pause capability MUST exist (freezes simulation; loop
  bookkeeping continues).
- **Classification**: Reference-derived (reference pause is debug-API-only; shipping-UI pause is
  Proposed, DEC-12).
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

### REQ-RUNTIME-006 — Resource-bounded servers (conditional)
- **Statement**: If external tracking servers are retained (DEC-04), they MUST enforce the
  reference bounds: loopback bind (or per DEC-04 network policy), client/token caps, packet-size
  caps, parameter-batch caps, dangerous-key filtering, value clamping, and emission throttling
  (values in REQ-TRACK-002/004).
- **Classification**: Reference-derived; **Decision required** (DEC-04; includes the auto-approve
  default-ON security posture — DEF-14).
- **Evidence**: research/11 §1; research/07 §1/§3.
- **Dependencies**: DEC-04.
- **Acceptance**: Bound-enforcement tests under adversarial load.
- **Verification**: PROTO/STATE (future).

## Non-functional requirements

### REQ-NFR-001 — Real-time performance
- **Statement**: The application MUST sustain interactive real-time operation (render + tracking +
  output concurrently). **No numeric frame-rate, latency, or hardware target is established by the
  reference corpus** (nothing was executed — UL-07). Targets require owner approval (DEC-09) or
  benchmark definition in a later phase.
- **Classification**: Proposed (existence of the requirement) with target **Decision required**.
- **Evidence**: research/13 #10 (dynamic claims unmeasured); reference source constants
  (60 fps target, 800 ms FPS windows) are pacing settings, not guarantees.
- **Dependencies**: DEC-09.
- **Acceptance**: Per approved target: measured under defined workload.
- **Verification**: PERF (future).

### REQ-NFR-002 — Frame-output latency
- **Statement**: End-to-end capture-to-consumer latency is unmeasured for the reference; the
  architecture necessarily introduces ≥1 frame of readback overlap latency (REQ-OUTPUT-008). Any
  latency budget is a future measurement + owner decision (DEC-09).
- **Classification**: Evidence limited + Decision required.
- **Evidence**: research/09 §5 (AUD-L15).
- **Dependencies**: DEC-05, DEC-09, UL-02.
- **Acceptance**: Per approved budget: instrumented measurement.
- **Verification**: PERF (future).

### REQ-NFR-003 — Resource consumption
- **Statement**: The application SHOULD hold steady-state memory and GPU resource use flat across
  long runs (no leaks across model switches, tracking start/stop cycles, FX toggles). No numeric
  budget is established (DEC-09).
- **Classification**: Proposed (leak-freedom) / Reference-derived (disposal patterns exist —
  research/11 §2); budget **Decision required**.
- **Dependencies**: REQ-AVATAR-012, REQ-RUNTIME-004.
- **Acceptance**: Long-run measurement shows bounded resource curves.
- **Verification**: PERF (future).

### REQ-NFR-004 — Responsiveness
- **Statement**: UI interaction MUST remain responsive during tracking and output (the reference
  disables background throttling to keep rendering alive when backgrounded — a product behavior
  decision, not an obligation).
- **Classification**: Proposed; measurable criterion **Decision required** (DEC-09). Background-
  rendering policy is an open product question (fold into DEC-09 or DEC-11).
- **Evidence**: research/11 §1 (`backgroundThrottling:false`, main.cjs:951).
- **Dependencies**: DEC-09.
- **Acceptance**: Per approved criterion.
- **Verification**: PERF (future).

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
  removed (reference defect DEF-10: 41 ungated production hooks while DevTools itself is gated);
  IPC surfaces MUST verify caller trust (reference pattern: `isTrustedIpcEvent` on every handler).
- **Classification**: Reference-derived (trust-check pattern) + Proposed (gating — correcting the
  reference defect is a decision, DEF-10).
- **Evidence**: research/03 §1/§5; research/11 §1 (DevTools gating 196–210); research/12 #10.
- **Dependencies**: DEF-10.
- **Acceptance**: Production inspection shows no ungated debug API; untrusted IPC fixtures denied.
- **Verification**: INS; I/O (future).

### REQ-NFR-009 — Privacy
- **Statement**: Webcam and microphone data MUST be processed locally and MUST NOT leave the
  machine except through the user's explicitly configured tracking/output destinations; no
  telemetry, analytics, or network calls beyond the user-selected integrations exist in the
  reference (Verified: only LAN tracking and loopback IPC are outbound-capable paths —
  research/08 §1); angelsword-rs MUST maintain this property.
- **Classification**: Reference-derived + Proposed (explicit no-telemetry obligation).
- **Evidence**: research/08 §1 (no network calls to AI services; outbound paths enumerated).
- **Dependencies**: DEC-04/DEC-05 (define permitted egress).
- **Acceptance**: Network-capture inspection during normal operation shows only user-selected
  destinations.
- **Verification**: INS (future runtime).

### REQ-NFR-010 — Testability
- **Statement**: The application MUST expose (in test configurations, gated per REQ-NFR-008)
  deterministic stepping, input injection, and state export sufficient to verify every MAT/STATE
  acceptance criterion in this specification.
- **Classification**: Proposed (inferring the reference's QA practice, research/03 §5/10 §4).
- **Dependencies**: REQ-RUNTIME-003, REQ-UI-011.
- **Acceptance**: Each acceptance method in requirements/13 has a corresponding hook surface.
- **Verification**: INS.

### REQ-NFR-011 — Maintainability and dependency management
- **Statement**: The project SHOULD minimize third-party runtime dependencies and vendor only what
  a subsystem requires; every included dependency MUST have its license recorded (the reference
  shipped six-plus third-party components with **no** license texts or OSS notices — a compliance
  deficiency, DEF-03, not a pattern to inherit).
- **Classification**: Proposed (discipline) with reference-derived fact (compliance gap).
- **Evidence**: research/02 (licensing observations); research/12 #3.
- **Dependencies**: DEC-10 (licensing/attribution posture).
- **Acceptance**: Dependency inventory with license texts present in distribution.
- **Verification**: INS.

### REQ-NFR-012 — Accessibility
- **Statement**: No accessibility requirements are established by the reference (which is a
  mouse/keyboard-driven studio with no accessibility evidence either way). Any accessibility target
  (keyboard-only operation, contrast, screen-reader labels) is **Proposed** and needs owner
  direction.
- **Classification**: Proposed (open question); no obligation claimed.
- **Evidence**: absence of evidence in corpus (research/10 documents no accessibility features).
- **Dependencies**: DEC-11 (scope) / new DEC if owner wants accessibility.
- **Acceptance**: Unresolved — defined only after owner direction.
- **Verification**: Unresolved.

### REQ-NFR-013 — Platform and packaging
- **Statement**: Target platform(s), packaging format, code-signing, and update/distribution
  mechanism are **not established** by this phase. The reference is an unsigned Windows x64
  Electron distribution (README warns about SmartScreen — research/01 §1). All packaging questions
  are DEC-01/DEC-10.
- **Classification**: Decision required.
- **Dependencies**: DEC-01, DEC-10.
- **Acceptance**: Per DEC outcomes.
- **Verification**: Unresolved until DEC-01/10.

### REQ-NFR-014 — Licensing and attribution
- **Statement**: angelsword-rs's own license, attribution requirements for derived artwork
  (reference assets are first-party artwork of the original studio — reuse is **not** implied by
  this project's research phase), and third-party notices are open questions: DEC-10. No reference
  asset may be assumed reusable; the reference distribution's assets belong to Angel's Sword Studios
  and the research phase established no reuse rights.
- **Classification**: Decision required (and a hard constraint pending decision: **no reference
  assets, artwork, or branding in angelsword-rs artifacts without explicit authorization**).
- **Evidence**: research/02 §first-party table; reference README/package.json authorship.
- **Dependencies**: DEC-10.
- **Acceptance**: Per DEC outcome; interim rule enforced by review.
- **Verification**: INS (asset provenance review).