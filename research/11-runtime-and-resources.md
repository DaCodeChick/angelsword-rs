# 11 — Runtime Behavior & Resource Management

## 1. Main process (main.cjs, vbridgerServer.cjs)

- **Window**: `backgroundThrottling: false` (keeps rAF/rendering at full rate when backgrounded, main.cjs:951); menu bar hidden; single window (`window-all-closed` → quit).
- **Spout helper lifecycle** (doc 09): spawn on enable; stdin binary frames with 16-byte header; `spoutWriteInFlight` gate → renderer frames dropped while a write is pending (latest-wins); stdout JSON events `ready/resized/mode/stats/renamed/error` consumed, `warn`/`closed` emitted by the helper but **not handled** in main (doc 12); auto-restart ≤2 times after 1500 ms; clean shutdown = `quit` command then `kill()` after 400 ms grace.
- **Tracking server bounds** (vbridgerServer.cjs): loopback-only bind; 16 WS clients; 128 approved / 64 pending tokens; parameter batches ≤128 params; UDP packets ≤32 KiB; dangerous-key filter; float clamp ±1000; ≥8 ms between parameter emissions.
- **Import safety**: all import IPC gated by `isTrustedIpcEvent`; bounded copies (25 MB/file, 200 MB total, 300 files, 4 MB manifest); magic-byte + image-dimension validation on staged copies; atomic staging→rename install; `cutielab-model://` re-validates extensions at request time (main.cjs:1081–1110).
- **DevTools** gated behind trusted dev origin or `ASCUTIELAB_DEBUG=1` (main.cjs:196–210) — but the renderer's `window.__cutelabDebug` API is unconditional (doc 03 §5).

## 2. Renderer resource management

- **rAF loop**: single `requestAnimationFrame(fo)`; dt clamped to ≤50 ms so tab-resume doesn't explode springs (8966).
- **Pause**: `setPaused(true)` skips simulation but keeps the loop and timestamp bookkeeping current (8960–8964); no pause control is wired in the shipping UI (only via debug API).
- **Capture backpressure**: Spout readback gated by `ipcInFlight`; PBO pool (`this.pbos`) reused on the async path (6553–6585).
- **Media teardown**: webcam `In.stop()` — session token invalidation, rAF cancel, track stop, video element detach, landmarker `close()` (7110–7125); mic `zn.stop()` — node disconnect, track stop, AudioContext close (7238–7251). Mode switches stop the non-selected source (8270–8277).
- **Audio**: one-shot SFX buffer cache with `clearCache()` on model switch and `stopAll(fade)` on reset/unload (7892–7894, 8633).
- **Blob URLs**: every imported-model object URL revoked on model removal/switch/re-import (`Ei()`, 8177–8182) and on `beforeunload` (8631–8637).
- **GPU memory**: geometry/material/texture disposal in `Ln.dispose()`, `Yn.dispose()`, `g.dispose(renderer)`; `getMemoryInfo()` surfaces `renderer.info` counts and JS heap (8917–8931).
- **Persistence footprint**: localStorage keys only (list in doc 03 §4); on-disk footprint limited to `userData/models/` for imports.

## 3. Concurrency & correctness patterns observed (Verified)

- Monotonic session/sequence tokens everywhere a stale async result could land: model load (`Ai`, 7891), webcam start (`sessionSeq`, 6946), mic start (`sessionSeq`, 7208), IPC status races guarded by re-checks.
- Prototype-pollution defenses in three independent layers: renderer deep-clone `Mi()` strips `__proto__/constructor/prototype` (7421–7427); `ingestRawBatch` filters the same keys (5944); main process `DANGEROUS_KEYS` + `sanitizeManifest`.
- Race-safe import: copy-then-validate on the staged copy eliminates TOCTOU (comment at main.cjs:988–990 marked `Security [M-3, M-5]`).

## 4. Startup sequence (Verified)

1. Electron boots, `createWindow()` loads `dist/index.html` with query params.
2. Renderer `Vn()` runs: DOM refs → scene/camera/character construction → audio engine → tracking mappers → UI wiring → initial model load `Es()` (fetch manifest via `cutielab-model://` or bundled registry URL) → splash progress → `requestAnimationFrame(fo)`.
3. `window.cutelab.getVBridgerStatus()` / `getSpoutStatus()` fetched and status subscriptions installed (8362–8398).
4. Tracking server starts per persisted mode (`io(_t, false)`, 8365).

## 5. Failure modes

- Model manifest fetch failure → status text "Failed to load manifest for …" (7905).
- MediaPipe GPU delegate failure → transparent CPU retry (6921–6935); webcam API unavailable → error surfaced in chip (8220–8224).
- Mic permission denial → `pi = error message`, chip "Mic: Error" (8246–8252 area).
- Spout helper error text surfaced via `lastError` in status ("Spout2: Warning", 8343).
- Startup exception → `console.error("AS Adventurer CutieLab failed to start:", h)` only; no user-visible error dialog for renderer boot failure (9024–9026).