# 12 — Observed Defects & Anomalies

Observations only — no fixes proposed (per scope). Classification: **[V]** Verified in shipped artifacts.

## 1. Distribution packaging anomalies

1. **[V]** Stray 0-byte file with a name resembling a newline/whitespace sequence directly under `resources/` (doc 01). Origin unknown (Unresolved, doc 13 #3).
2. **[V]** `.DS_Store` files present in the Windows distribution (doc 01) — **Inferred**: packaging was performed on macOS and archives re-created without excluding metadata; consistent with the reference root name and folder layout.
3. **[V]** No third-party license texts, NOTICE, or OSS attribution file anywhere in the distribution, despite bundling three.js (MIT), MediaPipe tasks-vision (Apache-2.0), `ws` (MIT), SpoutGL (BSD-3), CPython (PSF), PyInstaller (GPLv2-or-later with BOE), and Electron (MIT/etc.) (doc 02). Compliance-relevant observation.

## 2. Runtime/protocol observations

4. **[V]** `spout_sender.py` emits `warn` and `closed` stdout events, but `main.cjs` only parses `ready/resized/mode/stats/renamed/error`; `warn`/`closed` are silently ignored (main.cjs stdout handler vs spout_sender.py emit sites — doc 09). A helper that logs a warning and stays alive produces no main-process reaction beyond the generic line parser.
5. **[V]** Spout frame backpressure is **drop-latest-wins**: while `spoutWriteInFlight`, new renderer frames are discarded rather than queued (main.cjs:1460; renderer `ipcInFlight` mirror, index.beauty.js:6578). Under sustained load the effective Spout FPS is bounded by helper consumption rate; `stats` events report actual fps.
6. **[V]** Capture resolution changes (`g.resize`) mutate the **capture camera aspect only** (index.beauty.js:8623–8627) — the on-screen canvas keeps window aspect; a non-16:xxx selection therefore yields a differently-framed broadcast than the preview. Observable behavior, not necessarily a defect.
7. **[V]** "Demo Speech" button (`li`) contains **no speech synthesis or audio playback**; it merely toggles `manualOverride` off and relabels itself (index.beauty.js:8341–8343). The label implies functionality that does not exist in v1.0.0.
8. **[V]** `config.mouthSensitivity` is maintained as a duplicate of `mouthOpenSensitivity` (set together at 8032, 8765; overwritten from `mouthOpenSensitivity` inside `mapMouthFromRaw`, 6110) — dead/duplicated state, never read independently.
9. **[V]** In `Es()` (model loader), the built-in-model branch sets `he = ""` (parts base URL) and it is passed to `p.load(...)`; imported-in-session models therefore load with an empty parts-base while their fileUrls map already holds absolute blob/protocol URLs. Consistent with usage (fileUrls take precedence), but the empty string is vestigial.
10. **[V]** `window.__cutelabDebug` / `window.asCutieLabRuntime` QA API (≈40 hooks incl. `setPaused`, `loadCustomManifestForQa`, `ingestRaw`) is present in the production build and reachable from DevTools without any gate (index.beauty.js:8643+), while main-process DevTools themselves are gated (main.cjs:209). Inconsistent debug surface.
11. **[V]** Keyboard handling: the hotkey dispatcher checks `n.code in bi` / `n.key in mo` **before** the custom-toggle map for Shift+digits, and custom-toggle hotkeys win over basic toggles; no conflict observed, but `bi`/`mo` maps are not exported for user remapping (hardcoded).
12. **[V]** Eye-open over-open cap asymmetry: response curve allows values up to 1.14 (`M`, 5982) while webcam mapping clamps `EyeOpen*` to 1.18 (7031–7032) — benign, but the two caps differ.
13. **[V]** The iFacial UDP listener defaults to accepting "private LAN IPs only" when no allowed-IP is set (status text, 8336–8341); enforcement detail lives in vbridgerServer.cjs `STRICT_IPV4_RE`/allowlist logic (doc 07 §3). Verified as documented behavior; the phrase "private LAN" enforcement itself was source-derived, not runtime-tested.
14. ~~40 part PNGs vs 39 manifest layers~~ — **Corrected**: set-difference of manifest layer `file` values against `parts/` shows exact 1:1 coverage (39 = 39, no orphans either direction). The earlier "40 parts" figure was a counting error in the research notes, not a distribution anomaly.
15. **[V]** `main.cjs` header comments reference an "Independent Pre-Release Security Audit" with finding tags `[H-1]…[L-4]` (e.g., `[H-1, H-3, M-1]` at the ZIP extractor, `[M-3, M-5]` at bounded copy). The audit document itself is **not** shipped; the tags cannot be cross-referenced (doc 13 #5).
16. **[V]** Web-session import creates blob URLs but **does not persist** imported models (session-only), whereas the Electron path persists to `userData/models/`. Behavior differs by host; UI message says "(Web session)!" (8237), so this appears intentional.

## 3. Robustness observations (non-defects, recorded for completeness)

17. **[V]** Renderer startup failure produces only a `console.error` (9024–9026); no crash dialog.
18. **[V]** Splash auto-dismiss minimum is clamped to ≥250 ms (`Math.max(250, 1650 - elapsed)`, 7884) — on very fast machines the splash is briefly visible by design.
19. **[V]** MediaPipe landmarker is **closed on every `stop()`** and re-created on next start (7110–7125) — repeated webcam on/off cycles pay full WASM/model init cost each time (behavioral cost observation).