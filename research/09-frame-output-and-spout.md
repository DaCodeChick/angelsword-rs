# 09 — Frame Output and Spout Integration

> Reconciled against `audit/`: command-magic wire bytes corrected (AUD-L1), frame-orientation claim made precise (AUD-M6), backpressure rewritten (AUD-H3/D-4), "zero-copy" claim corrected (buffer reuse, not zero-copy), PYZ membership corrected (AUD-L4), frozen-helper equivalence upgraded with qualifications.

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
- The frozen exe is a PyInstaller onedir build containing the same program; **corrected during reconciliation (AUD-L4)**: `spout_sender` is a **CArchive top-level entry** (typeFlag `s`, 6,179 B stored), *not* a PYZ module — the PYZ holds `SpoutGL*` + stdlib/bootloader only (`audit/artifacts/pyz_toc.txt`, 112 modules). The `.py` even branches on `sys.frozen` for its sys.path scrub, corroborating it is the frozen source (**Verified** structure).
- Frozen-vs-source equivalence — **upgraded during reconciliation, residue corrected in the final correction pass (closure-audit REG-5)**: code-object-level comparison (the audit's extracted `spout_sender_frozen.pyc` loaded via the host interpreter's `marshal` — deserialization succeeds; compared against a `compile()` of `scripts/spout_sender.py`) shows identical function sets (`query_gl_renderer`, `sanitize_sender_name`, `main`, … — plus `__annotate__` present only in the live compile, an artifact of the host interpreter ≥3.14), identical `co_names`, and both protocol magics (`0x43544C42`, `0x4354434D`) present. **Residual differences are representational, not content-level**: the frozen-only scalars {16, 80, 64, 4} are all literal constants in the shipped source (header-read size, bytes-per-pixel, GPU-name cap, sender-name cap); the live-only `2` sits in the host-generated `__annotate__`; the frozen stats-key tuple has **9** strings exactly equal to the shipped source's stats dict (the previously counted tenth, `message`, belongs to the separate error/warn dict tuple). Equivalence therefore holds at **name/structure/content** level (Verified); **opcode-level identity remains Unresolved** solely because no faithful Python 3.12 disassembly is available (the host marshal loads the code object; host-version `dis` is not a faithful 3.12 disassembly).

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
| 0 | magic | `0x43544C42` (LE wire bytes `42 4C 54 43`; BE ASCII "CTLB") | `0x4354434D` (LE wire bytes `4D 43 54 43` = "MCTC"; BE ASCII "CTCM") — **corrected during reconciliation (AUD-L1)**: the earlier note derived the command magic's wire bytes incorrectly ("BLTC"+1 ⇒ `4D 43 54 42`); `0x4354434D` + 1 is not the frame magic, the two constants are unrelated in the low byte |
| 4 | frame: width / cmd: payload length (bytes) | width | len |
| 8 | frame: height / cmd: 0 | height | 0 |
| 12 | frame: invert flag (1/0) / cmd: 0 | invert | 0 |

- Frame packet then followed by `width*height*4` bytes, RGBA8. **Orientation (corrected during reconciliation, AUD-M6)**: the renderer reads back with `glReadPixels`/`readRenderTargetPixels`, which returns rows in **bottom-up** order (first row = bottom of the image); the renderer passes `invert = true` (hardcoded `!0`, 6578/6581) and the packet therefore carries **bottom-up rows**. Whether the helper's `sender.sendImage(buf, w, h, GL_RGBA, invert, 0)` boolean is interpreted as "rows are flipped/inverted" or "flip them before upload" cannot be resolved statically — the `_spoutgl.cp312-win_amd64.pyd` pybind11 signature is not recoverable without execution. The earlier claim ("top-left origin … so the helper receives bottom-up rows") was self-contradictory; end-to-end vertical orientation is therefore **Partially-Unresolved** pending the SpoutGL signature.
- Color space: see §7 (straight-alpha claim is conditional on `includeScene`).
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

## 5. Backpressure and synchronization — rewritten during reconciliation (audit AUD-H3/D-4)

The policy is **drop-new-while-busy with ack-on-drop**, not "latest-wins queueing":

- **Main process** (`ipcMain.on('spout:frame')`, main.cjs:1453–1512): validates (`isTrustedIpcEvent`, 1..3840×1..2160, exact `w·h·4` length), then assembles into the reusable `spoutPacketBuf` (16-byte LE header via `writeUInt32LE` at offsets 0/4/8/12 + `buf.copy(…, 16)`). **Every early-return path — including `spoutWriteInFlight` drops and validation failures — still emits the ack** (`spout:ack` to the renderer). While a stdin write is pending, new frames are discarded, not queued.
- **Renderer** (`En.captureAndSend`, 6553–6585): `if (ipcInFlight && now − ipcSentTs < 250) return;` — skips capture while an IPC frame is in flight, **but a stale in-flight frame older than 250 ms no longer blocks** (lost-ack resilience). On send: `ipcInFlight = true`. `onSpoutAck` → `onFrameAck()` (8428) clears the flag; acks also arrive for dropped frames, so the renderer cannot wedge.
- **Rate cap**: `targetFps = 60` (6442); minimum inter-send interval `(1000/max(15, targetFps))·0.92 ≈ 15.3 ms` (6558).
- **Buffer handling (corrected, AUD-H3)**: main reuses one `spoutPacketBuf` (reallocated only on size change) — this is **buffer reuse, not zero-copy**: pixels are (a) read back from the GPU into `pixelBuf`, (b) structured-cloned across the IPC boundary, (c) `buf.copy`'d into the packet buffer, then (d) written to stdin. The earlier "zero-copy per frame" claim was wrong.
- **PBO path latency (AUD-L15)**: the renderer's WebGL2 path is double-buffered — readback of frame N overlaps retrieval of frame N−1, adding one frame of latency by design; 15 consecutive all-zero retrievals permanently latch `pboBroken` and switch to synchronous readback (6567–6583; doc 05 §5).
- `readRenderTargetPixels` (CPU compat mode) or the PBO path is selected renderer-side; both feed the same IPC.

## 6. Error handling / restart / shutdown

- Helper exit with nonzero code while enabled ⇒ up to **2 automatic restarts** after 1500 ms (`spoutRestartCount < 2`); counter resets on `ready`.
- stderr text is path-redacted (`redactHostPaths`) into `lastError` and broadcast.
- `stdin` error sets `spoutWriteInFlight=true` permanently for that proc (frames skipped until restart).
- Shutdown: `spout:set-enabled false` or `window-all-closed` ⇒ `stopSpoutProcess()`: sends `quit`, then force-`kill()` after 400 ms grace.

## 7. Capabilities / limits

- Max frame 3840×2160; UI offers 1024×1024, 1280×720 (default), 1920×1080, 2560×1440 (index.html `select-spout-res`; renderer handler 8496–8498 — capture camera aspect only, doc 12 #6).
- Color (qualified during reconciliation, AUD-M5): the **character-only** capture path renders into `rtStraight` via an un-premultiply blit (`straightRgb = clamp(rgb/a, 0, 1)`, shader `Tn`, 6564–6565) → true straight RGBA8, matching the OBS "Composite Mode: Default (Straight Alpha)" guidance. The **scene-inclusive** path renders into `rtPremul` with clear alpha 1 (6563) → an opaque premultiplied composite where the backdrop is drawn (alpha≈1 over scene pixels); the Straight-Alpha guidance applies to the character layers over transparent regions. `invert=true` is hardcoded at both send sites (6578/6581).
- No audio over Spout (video+alpha only; audio params exist in tracking API but are not sent to Spout — **Verified** absence in frame payload schema).