# 07 — Frame Output and Interoperability

Requirement family **REQ-OUTPUT**. The reference's user-facing purpose: deliver real-time RGBA
frames **with alpha** of the rendered character (optionally composited with the scene) to an
external compositing application (OBS via Spout2, "Straight Alpha"). The Spout2 mechanism, the
stdin-framed Python helper, and the binary magic constants are **one implementation** of that
purpose.

Frame-output interoperability is settled by DEC-05: platform-appropriate broadcast interoperability
on all supported desktop platforms; **Windows Spout2 compatibility retained**; suitable
platform-specific capabilities on macOS and Linux (technologies deferred to evaluation); correct
alpha semantics preserved; frame orientation explicitly defined, documented, and verified — exact
reproduction of incidental reference orientation transformations is **not** required (UL-02 is
not a blocking compatibility requirement).

All requirements: **approval status per `17-requirement-dispositions.md`**.

## Output contract

### REQ-OUTPUT-001 — Frame content and camera parity
- **Statement**: Each emitted frame MUST depict the scene state at the capture instant, rendered
  with the camera pose active at that instant (capture camera mirrors the display camera), at the
  configured output resolution.
- **Classification**: Reference-derived.
- **Evidence**: research/05 §5 (pose copy 9006–9009); research/09 §2.
- **Dependencies**: REQ-RENDER-012.
- **Acceptance**: State-introspection parity test: capture camera pose == display camera pose at
  send time.
- **Verification**: STATE.

### REQ-OUTPUT-002 — Pixel format
- **Statement**: Frames MUST be RGBA8, `width·height·4` bytes, dimensions within
  1..3840 × 1..2160 (reference validation envelope), with configurable output resolution from a
  defined set (reference: 1024×1024, 1280×720 default, 1920×1080, 2560×1440).
- **Classification**: Reference-derived (format and envelope); the discrete preset list is
  SHOULD-level (continuous configuration is an acceptable divergence under DEC-05).
- **Evidence**: research/09 §2 (validation), §7 (resolution select in `index.html`; handler
  8496–8498).
- **Dependencies**: —
- **Acceptance**: Dimension/format validation tests at envelope boundaries; oversize buffer
  rejection.
- **Verification**: I/O.

### REQ-OUTPUT-003 — Alpha semantics by composition mode
- **Statement**: The output alpha semantics MUST be well-defined and documented per mode:
  **character-only** captures are true straight alpha (achieved in the reference by an
  un-premultiply blit `straightRgb = clamp(rgb/a, 0, 1)`); **scene-inclusive** captures are opaque
  premultiplied composites (alpha ≈ 1 where the backdrop draws). The Straight-Alpha consumer
  guidance applies exactly to character-only output.
- **Classification**: Reference-derived.
- **Evidence**: research/05 §5 (dual targets `rtPremul`/`rtStraight`, selection 6565); research/09
  §7 (corrected AUD-M5).
- **Dependencies**: REQ-RENDER-002, REQ-UI-010 (include-scene control).
- **Acceptance**: Synthetic-pixel test: character-only output over transparent region has
  rgb ≤ alpha (straight); scene-inclusive output has alpha ≈ 1 over scene pixels.
- **Verification**: MAT; I/O (deferred to runtime phase).

### REQ-OUTPUT-004 — Frame orientation contract
- **Statement**: The vertical row orientation of emitted frames MUST be explicitly defined by
  angelsword-rs and matched by its consumer guidance. **Resolved (DEC-05)**: exact reproduction of
  incidental reference orientation transformations is not required; the reference cannot supply the
  correct end-to-end answer anyway (GPU readback is bottom-up; the helper-side boolean's semantics
  are not statically recoverable — research/13 #8; UL-02). The obligation is normative and binding
  for every supported output mechanism: define, test, and document orientation for the chosen
  mechanism; reference-matching orientation is not a compatibility claim.
- **Classification**: Proposed (define-and-test obligation), approved under DEC-05. Reference
  parity: intentionally not required.
- **Evidence**: research/09 §2 (AUD-M6 correction); research/13 #8.
- **Dependencies**: DEC-05 (settled); technology evaluation (mechanism choice).
- **Acceptance**: A known asymmetric test image exits the output pipeline with the documented,
  correct orientation, per platform/mechanism.
- **Verification**: VIS/I-O (impl-test phase; per mechanism).

### REQ-OUTPUT-005 — Audio exclusion
- **Statement**: Frame output carries video+alpha only; no audio is multiplexed into frames
  (reference-verified absence). Audio behavior belongs to the SFX engine (REQ-ANIM-014), not the
  output pipeline.
- **Classification**: Reference-derived.
- **Evidence**: research/09 §7 (verified absence in frame payload schema).
- **Dependencies**: —
- **Acceptance**: Frame payload schema contains no audio fields.
- **Verification**: INS.

## Pacing, backpressure, failure

### REQ-OUTPUT-006 — Frame pacing
- **Statement**: Output MUST be rate-capped near the target frame rate (reference: `targetFps=60`
  with minimum inter-send interval `(1000/max(15, targetFps))·0.92 ≈ 15.3 ms`). End-to-end
  achievable frame rate under load is unmeasured (UL-07); no reference fps guarantee exists.
- **Classification**: Reference-derived (cap structure); **DEC-09 resolved**: nominal 60 FPS
  output target recorded as **provisional** (not an unconditional guarantee across hardware,
  resolutions, or avatar complexities); enforceable pacing/latency budgets from benchmarking.
- **Evidence**: research/09 §5 (6442, 6558); research/13 #10 (dynamic claims unmeasured).
- **Dependencies**: DEC-09 (settled; benchmarking pending).
- **Acceptance**: Measured inter-frame interval ≥ cap; effective fps reported (reference emits
  ~1 Hz stats); benchmark results establish enforceable targets.
- **Verification**: PERF (future measurement).

### REQ-OUTPUT-007 — Backpressure: drop-new-while-busy with ack-on-drop
- **Statement**: The output pipeline MUST NOT queue unboundedly. The reference policy — **discard
  new frames while a transfer is in flight, and acknowledge every disposition including drops** so
  the producer cannot wedge — is a sound reference pattern that angelsword-rs SHOULD adopt
  equivalently for whatever mechanism DEC-05 selects (stale-bypass resilience: reference bypasses
  its in-flight gate after 250 ms so a lost acknowledgement cannot deadlock the pipeline).
- **Classification**: Reference-derived (pattern); mechanism-specific constants (250 ms) are
  SHOULD-level implementation details, not protocol obligations.
- **Evidence**: research/09 §5 (corrected AUD-H3/D-4); research/12 #5; research/11 §2.
- **Dependencies**: DEC-05.
- **Acceptance**: Under sustained producer faster-than-consumer load, pipeline throughput is bounded
  by consumer rate, no frame is queued unboundedly, and a deliberately lost ack does not wedge
  emission (stale-bypass analog).
- **Verification**: STATE; PERF (future).

### REQ-OUTPUT-008 — Readback latency and self-healing
- **Statement**: If GPU pixel readback is used, the pipeline SHOULD overlap readback with the next
  frame (accepting ≤1 frame of latency) and MUST include a failure path to synchronous readback if
  async readback persistently returns no data (reference: 15 consecutive all-zero retrievals latch
  a permanent synchronous fallback; 7×7 visible-pixel sampling gate).
- **Classification**: Reference-derived (SHOULD-level pattern).
- **Evidence**: research/05 §5, research/09 §5 (AUD-L15; PBO double-buffer, `pboBroken` latch).
- **Dependencies**: DEC-05 (architecture-phase choice).
- **Acceptance**: Simulated persistent-zero readback triggers the fallback and emission continues.
- **Verification**: STATE (future harness).

### REQ-OUTPUT-009 — Output-session lifecycle and recovery
- **Statement**: The output session MUST support enable/disable at runtime, configurable sender/
  stream identity, and MUST recover from output-process failure with bounded automatic restarts
  (reference: ≤2 restarts after 1500 ms; counter resets on ready) and clean shutdown (graceful quit
  command then forced termination after 400 ms). Status (including last error, path-redacted) MUST
  be visible to the user.
- **Classification**: Reference-derived (lifecycle pattern); concrete restart counts/timings are
  SHOULD-level.
- **Evidence**: research/09 §6 (restart policy, redaction, shutdown); research/11 §1.
- **Dependencies**: DEC-05.
- **Acceptance**: Kill the output helper mid-session → bounded restart or surfaced error; disable →
  clean teardown; no path leakage in error text.
- **Verification**: STATE; WF (future).

### REQ-OUTPUT-010 — Consumer guidance
- **Statement**: The application MUST surface consumer setup guidance for the selected output
  mechanism (reference: OBS "Add Spout2 Capture → `<sender name>` → Composite Mode: Default
  (Straight Alpha)") plus a low-quality-GPU hint heuristic (reference matches integrated-GPU name
  patterns to advise CPU-share mode).
- **Classification**: Reference-derived (guidance content); exact wording is free; guidance is
  platform-appropriate per DEC-05 (Spout2 guidance applies to the Windows mechanism).
- **Evidence**: research/10 §2 (Spout panel instructions; GPU heuristic 8300–8345); research/09 §3
  (CPU-share fallback behavior).
- **Dependencies**: REQ-UI-010, REQ-OUTPUT-011.
- **Acceptance**: Guidance text present per platform/mechanism and consistent with implemented
  alpha semantics (REQ-OUTPUT-003).
- **Verification**: INS; WF.

## Transport mechanism record (reference only — not an obligation)

For traceability, the reference mechanism (retained here so future phases can evaluate DEC-05
options against it; **no requirement obliges its reproduction**):

- Renderer → main IPC (`spout:frame`) with typed-array payload, validated and re-assembled into a
  reused packet buffer (buffer reuse; **not** zero-copy — pixels cross GPU readback, structured
  clone, and one copy; research/09 §5, AUD-H3).
- Main → helper: stdin binary frames, 16-byte little-endian header — frame magic `0x43544C42`
  (wire `42 4C 54 43`), command magic `0x4354434D` (wire `4D 43 54 43`); commands `quit`, `rename`,
  `set_cpu_share` (JSON ≤4096 B); helper → main newline-JSON status (`ready/resized/mode/stats/
  renamed/error`; `warn`/`closed` emitted but ignored by main — DEF-04) (research/09 §2–3).
- Helper: Spout2 shared texture via SpoutGL 0.1.2; GPU interop when ready, CPU-share otherwise
  (auto-fallback; first-frame mode re-application quirk handled); name sanitizer
  `^[A-Za-z0-9 _.-]{1,64}$`; default sender name `AS_Adventurer_CutieLab`; error messages emit only
  exception type names (non-leaky) (research/09 §3–4).
- Frozen-exe vs script equivalence: Verified at name/structure/content level; opcode-level identity
  Unresolved (UL-01) — relevant only if technology evaluation chooses to study the helper as a source.

### REQ-OUTPUT-011 — Platform-appropriate broadcast output (new — DEC-05)
- **Statement**: The application MUST provide transparent avatar frame output to OBS and
  compatible compositing applications on **all supported desktop platforms** (DEC-01 set):
  **Windows Spout2 compatibility is retained**; suitable platform-specific output capabilities
  MUST be provided on macOS and Linux (specific technologies deferred to technology evaluation).
  Correct alpha semantics (REQ-OUTPUT-003) and explicitly defined, documented, verified frame
  orientation (REQ-OUTPUT-004) apply to every platform mechanism. First stable release scope per
  DEC-11 (Apple Silicon macOS; Windows/Linux follow per DEC-01).
- **Classification**: Owner-decision derived (DEC-05) with reference-derived Windows Spout2 anchor
  (research/09).
- **Evidence**: `16-owner-approval-record.md` DEC-05; research/09 §4/§7 (Spout2 consumer workflow).
- **Dependencies**: REQ-OUTPUT-001..010, DEC-01 (settled), technology evaluation (deferred).
- **Acceptance**: Per platform: a compositing application (OBS or documented compatible app)
  consumes the output with correct alpha and orientation per the platform's documented contract;
  Windows path is Spout2-capture compatible.
- **Verification**: Platform-specific interoperability tests (deferred).