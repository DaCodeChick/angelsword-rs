# 11 — Runtime Behavior & Resource Management

> Reconciled against `audit/`: backpressure wording corrected (AUD-H3/D-4), TOCTOU claim softened (AUD-M11), PBO latency/self-heal added (AUD-L15), cleanup anchors re-verified.

## 1. Main process (main.cjs, vbridgerServer.cjs)

- **Window**: `backgroundThrottling: false` (keeps rAF/rendering at full rate when backgrounded, main.cjs:951); menu bar hidden; single window (`window-all-closed` → quit).
- **Spout helper lifecycle** (doc 09): spawn on enable; stdin binary frames with 16-byte header; `spoutWriteInFlight` gate — frames are **discarded while a write is pending, and the ack is emitted on every early-return path including drops**, so the renderer cannot wedge (corrected wording, audit AUD-H3/D-4: not "latest-wins queueing"); stdout JSON events `ready/resized/mode/stats/renamed/error` consumed, `warn`/`closed` emitted by the helper but **not handled** in main (doc 12); auto-restart ≤2 times after 1500 ms; clean shutdown = `quit` command then `kill()` after 400 ms grace.
- **Tracking server bounds** (vbridgerServer.cjs): loopback-only bind; WS port fallback chain 8001→8002→8003→8010 (main.cjs:1540); **auto-approve defaults ON** (main.cjs:644; vbridgerServer.cjs:241 `?? true`); 16 WS clients; 128 approved / 64 pending tokens; parameter batches ≤128 params; UDP packets ≤32 KiB; dangerous-key filter; float clamp ±1000; ≥8 ms between parameter emissions.
- **Import safety**: all import IPC gated by `isTrustedIpcEvent`; bounded copies (25 MB/file, 200 MB total, 300 files, 4 MB manifest); magic-byte + image-dimension validation on staged copies; atomic staging→rename install; `cutielab-model://` re-validates **path containment + extensions** at request time (main.cjs:1081–1110). The bounded copy mitigates TOCTOU source-swap attacks (comment tags `[M-3, M-5]`) but is characterized as a mitigation, not a proven absence of races (audit AUD-M11).
- **DevTools** gated behind trusted dev origin or `ASCUTIELAB_DEBUG=1` (main.cjs:196–210) — but the renderer's `window.__cutelabDebug` API (41 hooks, 8637–8944) is unconditional (doc 03 §5).

## 2. Renderer resource management

- **rAF loop**: single `requestAnimationFrame(fo)`; dt clamped to ≤50 ms so tab-resume doesn't explode springs (8966).
- **Pause**: `setPaused(true)` skips simulation but keeps the loop and timestamp bookkeeping current (8960–8964); no pause control is wired in the shipping UI (only via debug API).
- **Capture backpressure**: Spout readback gated by `ipcInFlight` (250 ms stale-bypass, 6557); double-buffered PBO pool (`this.pbos`) with one-frame readback latency and a permanent sync-readback fallback after 15 consecutive all-zero retrievals (`pboBroken`, 6567–6583); rate cap ≈60 fps (6442, 6558).
- **Media teardown**: webcam `In.stop()` (7109–7125) — session token invalidation (`sessionSeq`, 6861/6946/7109), rAF cancel, track stop, video element detach, landmarker `close()`; mic `zn.stop()` (7237+) — node disconnect, track stop, AudioContext close, viseme state reset. Mode switches stop the non-selected source.
- **Audio**: one-shot SFX buffer cache (`Yn`, 6600) with `clearCache()` (6688) on model switch (7792) and `stopAll(fade)` (6786) on reset/unload (8624, 8634, 8718).
- **Blob URLs**: every imported-model object URL revoked on model removal/switch/re-import (`Ei()` defined 7893) and on `beforeunload` (8633–8634).
- **GPU memory**: geometry/material/texture disposal in `Ln.dispose()`, backdrop `An.dispose()`, capture `g.dispose(renderer)` (teardown call 8634); `getMemoryInfo()` (8906–8919) surfaces `renderer.info` counts and JS heap.
- **Persistence footprint**: localStorage keys only (list in doc 03 §4); on-disk footprint limited to `userData/models/` for imports.

## 3. Concurrency & correctness patterns observed (Verified)

- Monotonic session/sequence tokens everywhere a stale async result could land: model load (`Ai`, 7787/7820), webcam start (`sessionSeq`, 6861/6946/7109), mic start (`sessionSeq`, 7200/7209/7237), IPC status races guarded by re-checks.
- Prototype-pollution defenses in three independent layers: renderer deep-clone `Mi()` (7322) strips `__proto__/constructor/prototype`; `ingestRawBatch` filters the same keys (5944); main process `DANGEROUS_KEYS` + `sanitizeManifest`.
- Import staging: copy-then-validate on the staged copy mitigates TOCTOU source-swap attacks (comment at main.cjs:984–1010 marked `Security [M-3, M-5]`) — recorded as a design mitigation, not a proven property (audit AUD-M11).

## 4. Startup sequence (Verified)

1. Electron boots, `createWindow()` loads `dist/index.html` with query params.
2. Renderer `Vn()` runs (9024): DOM refs → scene/camera/character construction → startup objects `p=Ln`, `k=An`, `d=Rn`, `g=En`, `L=Yn` (7471–7475) → UI wiring → initial model load `Es()` (fetch manifest via `cutielab-model://` or bundled registry URL) → splash progress → `requestAnimationFrame(fo)` (9022). Startup failure logs `console.error("AS Adventurer CutieLab failed to start:", h)` only (9024–9026).
3. `window.cutelab.getVBridgerStatus()` / `getSpoutStatus()` fetched and status subscriptions installed (8428 area, incl. `onSpoutAck(() => g.onFrameAck())`).
4. Tracking server starts per persisted mode (`io(_t, false)`).

## 5. Failure modes

- Model manifest fetch failure → status text "Failed to load manifest for …" (7905).
- MediaPipe GPU delegate failure → transparent CPU retry (6921–6935); webcam API unavailable → error surfaced in chip (8220–8224).
- Mic permission denial → `pi = error message`, chip "Mic: Error" (8246–8252 area).
- Spout helper error text surfaced via `lastError` in status ("Spout2: Warning", 8343).
- Startup exception → `console.error("AS Adventurer CutieLab failed to start:", h)` only; no user-visible error dialog for renderer boot failure (9024–9026).