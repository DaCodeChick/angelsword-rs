# 07 — Reassessment of Unresolved Findings and Defect Observations

## A. The seven open unresolved findings (doc 13) + the closed item

| # | Item (doc 13) | Audit reassessment |
|---|---|---|
| 1 | Frozen `spout_sender.exe` bytecode vs `scripts/spout_sender.py` | **Substantially resolved (upgraded from Inferred).** The doc's stated blocker ("marshal-version incompatibility with host Python 3.15; static PYZ parse abandoned") is not a blocker: (a) the CArchive/PYZ parse succeeds with corrected layouts (audit tools; the PYZ TOC is an *uncompressed* marshalled list at the BE uint32 offset stored at PYZ bytes 8–12); (b) the `spout_sender` code object loads under Python **3.14**'s marshal. Comparison result: identical function set (7 functions), identical `co_names` per function, **all string constants identical** (3.12's dict-key tuple folding initially masks 10 keys — verified present as key tuples), all numeric constants identical (both magics, GL enums, limits). Residual gap: full bytecode/disassembly equivalence not demonstrated (no 3.12 disassembler available); no evidence of divergence exists. Recommended status: "Confirmed equivalent at constant/name/structure level; bytecode identity unproven". Also corrected: the module is a CArchive entry, not PYZ (AUD-L4). |
| 2 | Exact bundled `@mediapipe/tasks-vision` version | **Resolvable — the string exists.** `mediapipe.beauty.js:3154`: options-proto builder field 4 = `"1.3.0"` (`e = k(e, 4, Be("1.3.0"))`). This is the library version string embedded in the tasks-vision JS glue (consistent with the `^1.3.0` declaration; the resolved version is 1.3.0 or a 1.3.x whose embedded version string is 1.3.0). Doc 13's "no version string was located … lazy chunk was skimmed" is superseded: the string is in the chunk that was skimmed (AUD-L14-adjacent; recorded as a resolvable item rather than a doc error since interpretation requires upstream knowledge). |
| 3 | Stray 0-byte file under `resources/` | **Still Unresolved (origin); characterization corrected.** The name is the single byte `\x1b` (ESC), 0 bytes (AUD-L6). No runtime reference to it found in any first-party source (asar scan). Likely packaging artifact remains Inferred. |
| 4 | (closed) 40th part PNG | **Re-confirmed closed.** Independent set-difference: 39 manifest `file` values ↔ 39 `parts/` entries, exact both directions. |
| 5 | Security-audit tags [H-1]…[L-4] | **Remains Unresolved.** Tags verified present in `main.cjs`, `vbridgerServer.cjs` and `spout_sender.py` headers/bodies; no audit document in the distribution (full find). Cross-referencing impossible from shipped artifacts — correctly classified. |
| 6 | MediaPipe `face_landmarker.task` provenance | **Remains Unresolved.** File present (3,758,596 B); no embedded attestation checked by the audit beyond presence; the research's classification is appropriate. |
| 7 | Python-vs-PowerShell ZIP path on typical machines | **Remains Unresolved (machine-dependent), implementation verified.** Both extractors read in full; branch is `resolveAnyTrustedPython()` presence (main.cjs:1180–1181); fail-closed on Python rejection (no PowerShell fallthrough) ✓ as documented. |
| 9 | All dynamic claims source-derived | **Correctly retained.** The audit performed no execution either; runtime-sensitive items (spring feel, Spout fps under load, delegate choice, matrix-layout semantics) remain Unresolved by the same argument. |

Doc 13's numbering skips item 8 (cosmetic; AUD-I4).

## B. The 19 defect observations (doc 12) — item-by-item

| # | Observation | Audit verdict |
|---|---|---|
| 1 | Stray 0-byte file | **Confirmed present**; name characterization wrong (ESC, AUD-L6); origin still unresolved |
| 2 | `.DS_Store` in Windows dist | Confirmed present; macOS-repackaging inference remains plausible Inferred |
| 3 | No third-party license texts/NOTICE | **Confirmed** (find); nuance: Electron/Chromium/ws/SpoutGL licenses ARE bundled, and doc 12 #3's own wording lists them as bundled — internally consistent with doc 02 |
| 4 | `warn`/`closed` stdout events ignored by main | **Confirmed** (main.cjs:733–786 handles ready/resized/mode/stats/renamed/error only; py emits warn at sendImage-false and closed in finally) |
| 5 | Backpressure "drop-latest-wins" | **Partially confirmed / mislabeled** — see AUD-H3 (drop-new-while-busy, ack-on-drop, 250 ms bypass, 60 fps cap) |
| 6 | Resolution change alters capture camera aspect only | **Confirmed** (8496–8498: `g.resize` + `B.aspect` only; on-screen canvas keeps window aspect) |
| 7 | "Demo Speech" has no functionality | **Incorrect as stated** — audio absent ✓, but the button drives the idle-fallback pseudo-viseme cycle (AUD-M3) |
| 8 | `mouthSensitivity` duplicate state | **Confirmed** (6110 overwrite; 8011/8032/8765 co-setting; no independent reader found) |
| 9 | `he = ""` vestigial parts-base for built-in model | **Confirmed** (7814) |
| 10 | Ungated production QA API vs gated DevTools | **Confirmed** (41 hooks at 8637–8944, no gate; main.cjs DevTools gating 196–210) |
| 11 | Hotkey check-order claim | **Incorrect as stated** — custom-toggle map `Ee` is checked **before** `bi`/`mo` (8596–8623); the "custom wins" conclusion holds (AUD-L7) |
| 12 | Eye-cap asymmetry 1.14 vs 1.18 | **Confirmed** (5982 vs 7031–7032) |
| 13 | iFacial private-LAN enforcement source-derived | **Confirmed as documented** (`STRICT_IPV4_RE`/`isPrivateLanIpv4` at vbridgerServer.cjs:29/103; runtime untested — correctly caveated) |
| 14 | (corrected) 39=39 parts | **Re-confirmed** |
| 15 | Audit tags reference unshipped document | **Confirmed** (see A-5) |
| 16 | Web import session-only vs Electron persisted | **Confirmed** (blob-URL lifecycle 7906+/8177-region; UI "(Web session)!" string present) |
| 17 | Boot failure = console.error only | **Confirmed** (9024–9026) |
| 18 | Splash ≥250 ms clamp | **Confirmed** (7874 `Math.max(250, 1650 - n)`) |
| 19 | Landmarker closed/recreated per webcam session | **Confirmed** (`disposeLandmarker` in stop path; re-created via `initPromise` on start) |

Score: 15 confirmed, 2 partially/mischaracterized (#5, #1 — minor), 2 incorrect as stated (#7,
#11). The in-place correction of #14 (research self-correction) is validated.

## C. Reassessment of doc 00 "Verified" classifications (sampled)

The audit does not accept prior Verified labels. Sampled re-verification outcomes: asar
equivalence, versions, cookie, 39/39, protocol constants (numeric), main.cjs behaviors — all
hold. The following "Verified/exact" claims did **not** survive: head-pose formulas (AUD-H1),
sRGB texture claim (AUD-M2), zero-copy (AUD-H3), straight-alpha unconditional (AUD-M5),
spring parameter semantics (AUD-H2), "minFilter nearest" (AUD-L2), PYZ membership of the entry
module (AUD-L4), "full" inventory (AUD-M10). Verified-status reliability is therefore high but
not absolute; see the reliability assessment.