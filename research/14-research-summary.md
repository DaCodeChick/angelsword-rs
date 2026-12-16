# 14 — Research Summary

**Subject:** *AS Adventurer CutieLab v1.0.0* (Angel's Sword Studios), Windows x64 distribution — Electron/Three.js "2.5D VTuber Studio".
**Method:** exhaustive static analysis of the immutable reference root; minified bundles beautified into out-of-tree working copies; no binaries executed. All substantive claims are cited to reference-relative paths and beautified-line numbers in docs 01–13.

## What the product is

A single-window Electron 45.7.0 application that renders a layered PNG "2.5D" anime avatar (built-in model *Queri Lilibit*, 39 manifest layers + 39 part textures, 1:1) with Three.js r172, drives it from five face-tracking sources, and broadcasts the result to OBS via a Spout2 shared-texture pipe implemented by a PyInstaller-frozen Python helper.

## Architecture in one paragraph

Main process (`main.cjs`, 1,564 lines) owns the window (context-isolated, sandboxed), a hardened model-import pipeline (zip/folder → validated staging → `userData/models/` → `cutielab-model://` scheme), an embedded loopback tracking server (WS :8001 VBridger/VTS protocol + UDP :21412 VTS-Mobile + UDP :49983 iFacialMocap), and a Spout helper supervisor (binary stdin frames, magic `0x43544C42`/`0x4354434D`, JSON stdout, ack-based latest-wins backpressure, ≤2 auto-restarts). Preload exposes a minimal `window.cutelab` bridge. The renderer (single 305 KB bundle, 9,026 beautified lines) contains the entire avatar system: subdivided-plane part layers with a custom shader stack, a keyframed yaw/pitch **angle rig** with per-part vertex lattices and multi-view atlas blending, a procedural SDF mouth with 5-vowel visemes plus sprite-sheet alternative, ~20 spring-driven physics channels (wind gusts, pigtails, ears, jump squash/stretch), 16 basic + manifest-declared custom toggles with SFX, tracking-parameter mapping with alias resolution for four upstream protocols, webcam tracking via offline MediaPipe FaceLandmarker (GPU→CPU fallback), and microphone lip-sync via a hand-tuned FFT viseme classifier.

## Key findings by area

- **Distribution (01, 02):** app.asar (29 MB) byte-identical to `extracted/` (Verified); Electron 45.7.0/Chromium 156; three r172, MediaPipe tasks-vision ^1.3.0, ws 8.x in-app; Python 3.12 + SpoutGL 0.1.2 + PyInstaller in `spout_sender/`; **no license texts or OSS notices shipped** despite six+ third-party components.
- **Avatar format (04):** declarative JSON manifest (normalized-canvas layer rects, pivots, subdivision, groups, z-order) + optional angle-rig JSON (keyframe lattices, tint/rim/z tracks) + optional mouth sprite sheets; import limits 300 files/25 MB/200 MB/4 MB manifest, layers 3–120.
- **Rendering (05):** transparent WebGL canvas over CSS backdrop; street mode = 5-plane parallax; four camera presets with exponential smoothing; Spout capture uses a mirrored camera + PBO or synchronous readback, straight-alpha RGBA8, invert=true.
- **Animation (06):** fully procedural — no clips or skeleton; springs + per-id layer coupling + angle-rig evaluation + expression/toggle envelopes.
- **Tracking (07):** five sources converge on one parameter mapper with documented sign conventions, response curves (eye-open smoothstep 0.14–0.64 then +34%/unit capped 1.14; head-angle normalization ÷22/16/30), calibration offsets, and per-axis sensitivity/invert/mirror controls; MediaPipe blendshape→param formulas and mic viseme classifier recovered exactly.
- **AI (08):** none generative. Only ML is MediaPipe face landmarks; the "viseme AI" is fixed-weight FFT heuristics. Model creation is external authoring + validated import; a QA hook (`loadCustomManifestForQa`) evidences the dev loop.
- **Interface (10):** drawer-based control surface; extensive localStorage persistence; URL/env bootstrapping (`ASCUTIELAB_MODEL/CAM/CUSTOM_TOGGLE/NOSPLASH`).
- **Runtime (11):** drop-latest-wins frame pipeline, session-token async guards, three-layer prototype-pollution defense, TOCTOU-safe import staging, landmarker closed/recreated per webcam session.
- **Defects/anomalies (12):** 19 recorded observations (one later corrected in place) — helper `warn`/`closed` events ignored; "Demo Speech" has no speech; production QA debug API ungated; missing OSS notices; macOS packaging residue; duplicated `mouthSensitivity` state; capture-vs-preview aspect divergence.
- **Unresolved (13):** 7 open items (1 closed by correction), chiefly frozen-exe/source equivalence (Inferred), exact tasks-vision version, and the unshipped security audit referenced by code comments.

## Evidence integrity notes

- Everything classified **Verified** was confirmed by two independent artifacts (e.g., main.cjs ↔ spout_sender.py protocol constants; asar ↔ extracted tree) or by direct inspection of shipped source.
- No runtime behavior was observed; all dynamic claims (fps, spring feel, delegate choice) remain source-derived/inferred and are flagged as such.
- Reference root was never modified; all artifacts live under `research/` and `work/` in `/Users/schala/Documents/GitHub/angelsword-rs/`.