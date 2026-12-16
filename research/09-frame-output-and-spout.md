# 09 — Frame Output and Spout Integration

All claims **Verified** against source unless marked Inferred. Files:
- `resources/extracted/electron/main.cjs` (spawner/supervisor)
- `resources/scripts/spout_sender.py` (bridge implementation)
- `resources/spout_sender/spout_sender.exe` + `_internal/` (frozen bridge)
- `resources/extracted/electron/preload.cjs` + `index.html` (renderer side, cross-ref doc 05/07 for capture loop)

## 1. Process model

- On app ready, if `spoutEnabled` (default `true`), main calls `startSpoutProcess()` (main.cjs ~L718).
- Preference order:
  1. **Bundled exe**: `<resources>/spout_sender/spout_sender.exe`, spawned with `--name=<sanitized>` and optional `--cpu-share`; stdio pipes; `windowsHide`; cwd = exe dir. Selected when the file exists, is a regular file and not a symlink.
  2. **Python fallback**: trusted system `python.exe` (see doc 02) run as `python -E scripts/spout_sender.py --name=… [--cpu-share]` with `PYTHONSAFEPATH=1`. Error status if neither exists: "Python 3.10+ with SpoutGL not found…".
- The frozen exe is a PyInstaller onedir build of the same module (`spout_sender` entry present in embedded PYZ TOC); the `.py` even branches on `sys.frozen` for its sys.path scrub, corroborating it is the frozen source (**Verified** structure; bytecode identity **Inferred**).
- Relationship: `spout_sender.exe` ⇄ `scripts/spout_sender.py` are the same program; the exe removes the need for a user Python install (README claim confirmed by `startSpoutProcess` logic).

## 2. Wire protocol (renderer → main → helper)

### Renderer → main (IPC)
`window.cutelab.sendSpoutFrame(width, height, invert, rgbaBytes)` → `ipcRenderer.send('spout:frame', {width,height,invert,rgbaBytes})` (preload.cjs L34-36). `rgbaBytes` is a structured-cloneable typed array (main validates `Buffer.isBuffer` or `ArrayBuffer.isView`). Renderer replies gated by `spout:ack` events (backpressure; see §5).

### Renderer → main validation (main.cjs `ipcMain.on('spout:frame')`)
- Trusted top-level frame + trusted app URL required (`isTrustedIpcEvent`).
- Drops frame if `!spoutEnabled || !spoutProc || !stdin.writable || spoutWriteInFlight`.
- `width,height` integers in `1..3840 × 1..2160`; buffer length must be exactly `width*height*4`.
- Packet assembled into reusable `spoutPacketBuf`: 16-byte header + RGBA bytes.

### Main → helper (stdin binary frames)
Header = four little-endian uint32:

| Offset | Field | Frame packet | Command packet |
|---|---|---|---|
| 0 | magic | `0x43544C42` ("B L T C" LE ⇒ bytes `42 4C 54 43` = "BLTC") | `0x4354434D` ("BLTC"+1 ⇒ "BLCM" bytes `4D 43 54 42`) |
| 4 | frame: width / cmd: payload length (bytes) | width | len |
| 8 | frame: height / cmd: 0 | height | 0 |
| 12 | frame: invert flag (1/0) / cmd: 0 | invert | 0 |

- Frame packet then followed by `width*height*4` bytes, row-major, **RGBA8, straight (non-premultiplied) alpha**, top-left origin with `invert=true` sent by renderer so the helper receives bottom-up rows expected by Spout/GL convention (renderer passes `invert=1` at the only call site, index bundle L6578/6581).
- Command JSON payloads (≤4096 B enforced in helper): `{"cmd":"quit"}`, `{"cmd":"rename","name":…}`, `{"cmd":"set_cpu_share","enabled":bool}`.

### Helper → main (stdout JSON line protocol)
Newline-delimited JSON objects; main parses `type`:

| type | Fields | Effect in main |
|---|---|---|
| `ready` | senderName, gpuName, gldxReady, cpuShare | running=true; resets restart counter |
| `resized` | width, height | status update |
| `mode` | gpuName, gldxReady, cpuShare | status update |
| `stats` | width,height,fps,framesSent,gpuName,gldxReady,cpuShare | ~1 Hz stats broadcast |
| `renamed` | senderName | status update |
| `error` | message | path-redacted `lastError` |
| `warn`, `closed` | — | emitted by helper; `warn`/`closed` are **ignored** by main (no handler branch) — minor observation (doc 12) |

All status changes are re-broadcast to the renderer as `spout:status` (topbar badge + drawer detail).

## 3. Helper behavior (spout_sender.py)

- Sanitizes `--name` (`^[A-Za-z0-9 _.-]{1,64}$`, else default `AS_Adventurer_CutieLab`).
- Creates SpoutGL `SpoutSender`, `createOpenGL()` (own GL context); queries `opengl32.glGetString(GL_RENDERER)` for `gpuName` (strips `/PCIe/SSE2` suffix, ≤80 chars); queries `sender.isGLDXReady()`.
- **CPU-share auto-fallback**: if GL/DX interop is not ready, forcibly engages CPU-share mode (`setAutoShare(False)` + `setCPUshare(True)`), regardless of `--cpu-share`.
- Share-mode re-application quirk handled explicitly: "Spout2 SDK resets CPUshare during first OpenSpout() inside sendImage()" → after the first frame in a new sender state (`mode_applied_post_init=False`), the mode is re-applied and the frame re-sent if CPU-share was wanted.
- Main loop: reads 16-byte header → dispatches command vs frame; reallocates `frame_buf` only on size change; `sender.sendImage(frame_buf, w, h, GL_RGBA, invert, 0)`; counts frames; emits `stats` every ≥1.0 s with fps = frames/elapsed.
- On `quit`/EOF/bad magic/bad dims: emits error/closed, `releaseSender()`, `closeOpenGL()`.
- Error messages emit only exception **type names** (`f"Spout helper error: {type(exc).__name__}"`) — deliberately non-leaky.

## 4. Sender registration / naming

- Default sender name `AS_Adventurer_CutieLab` (main.cjs `DEFAULT_SPOUT_NAME`); matches README OBS instructions.
- Live rename: UI → `spout:set-name` → sanitizer → `{"cmd":"rename"}` → helper releases & re-registers sender, resets size state, emits `renamed`.
- Receiver interaction: pure Spout2 shared-texture (DX/GL interop when GPU-ready; CPU memory share otherwise). No app-specific receiver protocol.

## 5. Backpressure and synchronization

- Renderer sets `spoutWriteInFlight=true` before `stdin.write`; cleared in the write callback, at which point main also sends `spout:ack`; renderer's `onFrameAck` (bundle L8428) gates the next capture. While a write is in flight, incoming frames are dropped (latest-wins), so the pipeline cannot queue unbounded IPC.
- Single reusable packet buffer in main (`spoutPacketBuf`) — zero-copy per frame after first allocation of a given size.
- `readRenderTargetPixels` (CPU compat mode) or GPU readback path is selected renderer-side (doc 05); both feed the same IPC.

## 6. Error handling / restart / shutdown

- Helper exit with nonzero code while enabled ⇒ up to **2 automatic restarts** after 1500 ms (`spoutRestartCount < 2`); counter resets on `ready`.
- stderr text is path-redacted (`redactHostPaths`) into `lastError` and broadcast.
- `stdin` error sets `spoutWriteInFlight=true` permanently for that proc (frames skipped until restart).
- Shutdown: `spout:set-enabled false` or `window-all-closed` ⇒ `stopSpoutProcess()`: sends `quit`, then force-`kill()` after 400 ms grace.

## 7. Capabilities / limits

- Max frame 3840×2160; UI offers 1024×1024, 1280×720 (default), 1920×1080, 2560×1440 (index.html `select-spout-res`).
- Color: RGBA8 straight alpha; OBS guidance = "Composite Mode: Default (Straight Alpha)".
- No audio over Spout (video+alpha only; audio params exist in tracking API but are not sent to Spout — **Verified** absence in frame payload schema).