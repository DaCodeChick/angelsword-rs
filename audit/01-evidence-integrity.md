# 01 — Evidence Integrity and Independent Distribution Inventory

Reference root: `/Users/schala/Downloads/AS_Adventurer_CutieLab_v1.0.0_Windows_x64` (immutable).
All line references to `index.beauty.js` are to the committed `work/beautified/index.beauty.js`.

## 1. Independent distribution inventory

- 187 files, 432 MB total (audit `find` count).
- Top level: Electron launcher exe (250,796,032 B; PE32+ x64; **Authenticode certificate data
  directory empty ⇒ unsigned**, independently confirmed; subsystem n/a), Chromium resource packs,
  ANGLE/DirectX/Vulkan DLLs, `electron_wer.dll` (425,472 B ✓ doc 01), `ffmpeg.dll`, ICU/V8
  snapshots, `locales/` (**55 files** ✓ doc 01), `LICENSE.electron.txt`, `LICENSES.chromium.html`,
  `README.md` (3,150 B ✓), `resources/`.
- `resources/`: `app.asar` (29,037,008 B ✓), `extracted/` (79 files), `icon.ico` (55,882 B ✓),
  `scripts/spout_sender.py` (9,668 B ≈ "~9 KB" ✓), `spout_sender/spout_sender.exe` (1,712,568 B ✓),
  `spout_sender/_internal/` (python312.dll, 8 stdlib `.pyd` + `_spoutgl.cp312-win_amd64.pyd`,
  `base_library.zip`, `libcrypto-3.dll`, `libffi-8.dll`, VCRUNTIME DLLs, `SpoutGL/`,
  `spoutgl-0.1.2.dist-info/`, `spoutgl.libs/`), and one **0-byte file whose name is the single
  byte `\x1b` (ESC)** — docs describe it as "newline-ish"; it is the ESC control character
  (neither newline 0x0A nor whitespace). See finding AUD-L6.
- `spout_sender.exe` PE: subsystem = 3 (console) ✓ doc 01.

## 2. app.asar ↔ extracted/ equivalence — CONFIRMED (independent)

Own asar parser (`audit/tools/asar_verify.py`): header pickle parsed independently, all 79 entries
located by (size, offset), **SHA-256 of every asar payload compared with the extracted file**:

```
asar entries: 79; sha256-identical: 79; mismatched: 0; missing in extracted: 0
extras in extracted (not in asar): 0
```

This upgrades doc 00/01's "size+content" comparison to an independent cryptographic comparison.
Claim status: **Confirmed**.

## 3. Beautified-artifact integrity — CONFIRMED with citation caveat

- All six `*.orig.*` files are byte-identical to their distribution originals (`cmp`): 
  `main.cjs`, `preload.cjs`, `vbridgerServer.cjs`, `index-DvIjVhCJ.js`,
  `three-vendor-Nwh9m0gS.js`, `mediapipe-lazy-DZH30SZJ.js`.
- Beautification is **semantics-preserving**: after stripping all whitespace outside strings,
  template literals, regex literals and comments, the character streams of `*.orig.js` and
  `*.beauty.js` are identical for all three bundles (`tools/token_compare.mjs`; lengths
  302,898 / 462,474 / 142,406). No token, punctuation, string content or numeric literal was
  altered, so line renumbering cannot change evaluation semantics (no ASI-relevant character was
  inserted or removed).
- `index.beauty.js` has exactly **9,026 lines** (no trailing newline; `awk END{NR}` = 9026) ✓ docs.
- **Caveat (AUD-M8):** many line citations in the research docs do not match the committed
  beautified file, systematically in the region beyond ≈ line 7300 (samples in §5 below and
  AUD-M8). Citations to `main.cjs` and to class-header lines of the bundle are exact.

## 4. Version, dependency and packaging verifications

| Claim | Doc | Result |
|---|---|---|
| Electron 45.7.0, Chromium 156.0.8078.129 | 00/01/02 | **Confirmed** (exe strings: `Chrome/156.0.8078.129 Electron/45.7.0`) |
| Launcher unsigned | 01 | **Confirmed** (empty certificate data directory; README also states unsigned) |
| three.js r172 | 00/02 | **Confirmed** (`revision: "172"`, `three.beauty.js`; MIT license header present in vendor chunk) |
| ws declared ^8.18.0 | 00/01 | Confirmed; **bundled version is 8.23.1** (`node_modules/ws/package.json`) — docs never record the exact bundled version (informational, AUD-I1) |
| ws LICENSE 1,183 B | 02 | **Confirmed** |
| @mediapipe/tasks-vision ^1.3.0, bundled version unresolved | 02/13 | Declaration confirmed; **unresolved #2 is resolvable**: the string `"1.3.0"` is embedded in the lazy chunk at `mediapipe.beauty.js:3154` (`e = k(e, 4, Be("1.3.0"))`, options-proto field 4). See AUD-L14/06-… |
| SpoutGL 0.1.2, BSD-3, Jason Lai; license in dist-info | 02 | **Confirmed** (METADATA + `dist-info/licenses/LICENSE`); note: the frozen `SpoutGL` package code lives in `_internal/SpoutGL/__init__.py` as a 354-byte delvewheel shim ending `from ._spoutgl import *`; the classes come from the compiled `_spoutgl.cp312-win_amd64.pyd` |
| PyInstaller cookie `pkglen=1342904, toc=1342368, tocLen=448, pyver=312`, cookie @1,712,480 | 00/01 | **Confirmed exactly** (BE `!8sIIii64s` parse, audit tools) |
| "_internal contains 10 CPython .pyd extension modules" (lists 8 names) | 01 | **Incorrect count**: 8 stdlib `.pyd` are listed and present; total `.pyd` in `_internal` is 9 including `_spoutgl` (AUD-L5) |
| PYZ contains "entry module spout_sender plus SpoutGL, SpoutGL.enums, SpoutGL.helpers and ~110 stdlib" | 00/09 | **Partially incorrect**: PYZ contains exactly `SpoutGL`, `SpoutGL.enums`, `SpoutGL.helpers` + 109 stdlib/bootloader modules (112 total). `spout_sender` is a **CArchive** entry (typeFlag `'s'`, 6,179 B compressed), not a PYZ member (AUD-L4) |
| No NumPy/PIL in frozen bundle | 01 | Confirmed (PYZ module list) |
| No NOTICE/OSS attribution anywhere; bundled licenses = Electron, Chromium, ws, SpoutGL only | 02/12 | **Confirmed** (full `find` for notice/license/copying/authors) |
| First-/third-party classification | 00/02 | **Confirmed** by inspection (vendor license header, package ownership, code character) |
| CArchive TOC (10 entries) | — | audit-extracted: struct, pyimod01–04, pyiboot01, pyi_rth_inspect, spout_sender, pyi-contents-directory, PYZ.pyz |

## 5. Renderer-bundle citation-accuracy sample (stratified)

Exact matches (cited line contains the cited symbol/behavior): `qi`@630, `evalCh`@1041, `Va`@1122,
`computeIdleFallback`@1313, `sn`@3348, pigtail springs @3202–3204, gust/ear schedulers @3265,
`triggerJump`@4802, per-id coupling @5743, `captureAndSend`@6553, `sendSpoutFrame`@6578,
mouth-sprite inset @360–373, angle-rig atlas defaults @4766, `setClearColor`@9004, HUD @9017.

Off-target citations (content exists, cited line does not):

| Doc claim | Cited | Actual |
|---|---|---|
| `Mi()` deep-clone, depth cap 16 (doc 03 §2) | 7427 | 7333 |
| `Wn` extension allowlist (doc 03 §2) | 7443 | 7360 |
| `Un` particle factory (doc 03 §2) | 7463 | 7383 |
| camera preset table `ii` (docs 03/05) | 7444–7461 | 7361–7381 |
| viseme tables `Oi` (doc 04 §4) | 8298–8320 | ≈8110–8136 |
| `onSpoutAck` wiring (docs 05/09) | 8388 | 8428 |
| `__cutelabDebug` start (docs 03/12) | 8643 | 8637 |
| `loadCustomManifestForQa` (doc 08 §4) | 8857–8880 | 8787+ |
| capture-resolution/aspect sync (docs 05/12) | 8623–8627 | 8496–8498 |
| hotkey maps (doc 07 §7) | 8470–8530 | `mo` @8583 |
| gust button (doc 06 §2) | 8377 | 8194–8195 |
| `defaultScene` handling (doc 04 §1) | 7917 | 7821 |

`main.cjs` citations checked (238, 305, 434, 460, 931–978, 984–990, 1161–1341, 1081–1110) are exact.
The mixed accuracy pattern indicates citations were not all taken from the committed beautified
revision; several are approximate. See AUD-M8.

## 6. Frozen-helper static extraction (new evidence)

`tools/pyinstaller_extract.py` + `tools/frozen_module_diff.py` (run under Python 3.14):

- CArchive TOC parsed; `spout_sender` payload extracted to `artifacts/spout_sender_frozen.pyc`
  (raw marshalled 3.12 code object, 11,696 B).
- PYZ TOC (112 modules) extracted to `artifacts/pyz_toc.txt`.
- The frozen module loads with Python 3.14's `marshal` and was compared per-function against
  `compile()` of the shipped `spout_sender.py`:
  - Identical function set: `<module>`, `query_gl_renderer`, `sanitize_sender_name`, `emit`,
    `read_exact`, `read_exact_into`, `apply_share_mode`, `main` (host additionally has 3.14's
    `__annotate__` artifact, expected).
  - All `co_names` sets identical per function.
  - All string constants identical (the 10 apparent "missing" dict keys in `main` are folded by the
    3.12 compiler into key-tuple constants such as `('type','senderName','gpuName','gldxReady','cpuShare')`).
  - Numeric constants identical: `0x43544C42`=1129595725, `0x4354434D`=1129598018, `6408` (GL_RGBA),
    `7937` (GL_RENDERER), `4096`, `3840`, `2160`, `16`, `80`, `64`, `1.0`.
- This resolves research unresolved item #1 far beyond its prior "protocol constants match" basis;
  see `07-unresolved-and-defect-reassessment.md`. Bytecode-level identity is not formally proven
  (no 3.12 disassembler on host), but there is no evidence of divergence at the constant, name or
  structure level.