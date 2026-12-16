# 10 — Interface & Workflows

> Reconciled against `audit/`: Demo Speech description corrected (AUD-M3 — the button **does** drive animation via the idle-fallback pseudo-viseme cycle), line anchors re-verified where corrected.

Sources: `resources/extracted/dist/index.html` (UI shell) and `work/beautified/index.beauty.js` (all wiring). Line refs are beautified-bundle.

## 1. Layout

Single full-window canvas (`f`) with an overlay control drawer (`Me`, collapsible via chevron `Fe` and status badges `btn-spout-badge`/`btn-vbridger-badge`, 7967 — anchor corrected in the final correction pass, closure-audit REG-1), a splash overlay with progress text driven by `a(percent, label)` ("Loading Queri Lilibit…" 58% → "Preparing Studio Stage…" 92% → "Ready — Click anywhere or wait a moment…" 100%, 7868–7876 — anchor corrected, REG-1; `Math.max(250, 1650 − n)` at 7874), a bottom-left live HUD rebuilt at runtime (`te.replaceChildren()`, rows HeadX/HeadY/HeadZ/Gaze/EyeL-R/MouthOpen/Form-Fun/MouthX/Brows/Viseme updated every ~95 ms, 8940–8958, 9017–9023), and a top status chip cluster (scene chip, tracking chip `D`/`oe`, Spout chip `Bt`/`C`, mic level bar `qt`).

## 2. Control groups (Verified)

- **Camera**: 4 preset buttons (`tt` → `hi(preset)`: stage/vtuber/closeup/exploded); wheel zoom; exploded-view orbit.
- **Scene**: toggle `dt` switches street ↔ transparent (OBS) (8117–8119); transparent mode adds a CSS checkerboard (QA hook variants dark/light, 8899–8903).
- **Expressions**: chip row `Xe` (`data-expr`) → `Li(name)` sets preset + active classes (7668–7671).
- **Basic toggles**: `Ye` buttons (`data-toggle`) → `ui()` with per-model hiding; "Reset FX" button `Ve` (8126–8131).
- **Custom toggles**: dynamically built from manifest (`Ki()`, 7763–7800 — anchor corrected to match docs 03/04/06, closure-audit REG-1) with style classes, hotkey `<em>` labels (⇧ normalization), exclusive-group tooltips.
- **Model management**: two `<select>`s (built-in + imported merged, "(Imported)" suffix) `Je`/`lt`; Import ZIP (`at`/`et`) and Import Folder (`We`) buttons; Remove button `A` shown only for imported models (7654–7666, 8132–8160).
- **Audio**: volume slider `V` (0–100%), mute `Ne` (🔇/🔉/🔊 thresholds: muted or 0 → 🔇, <45% → 🔉, else 🔊, 7689 — anchor corrected, closure-audit REG-1).
- **Physics**: wind toggle `Ls` (also scales `wingFlutterScale` 1↔0.25), breathing toggle `vs` (persisted), gust+ear-twitch button `No` (8121–8125, 8095–8115, 8377).
- **Tracking panel**: mode select `Se`; per-mode sub-panels shown/hidden by `so()` (8258–8260):
  - VBridger: port field + Apply (`Bs`), auto-approve (`Ut`), status text;
  - VTS Mobile: IP/port fields + Connect/Disconnect (`ts`);
  - iFacial: port + allowed-IP + Start/Stop UDP (`Hs`);
  - Webcam: device select (populated by `Ii()`), show-video toggle `b`, Start/Stop `Ns`;
  - Mic: device select (`zi()`), gain slider `hs` (0.4–2.5), Start/Stop `Kt`, level bar.
- **Sensitivity sliders** (each persisted to localStorage, ranges enforced): head sens 0.2–1.8, mouth open 0–1.8, mouth pos/tilt 0–1.8, frown/smile bias −1..1, brow furrow 0.2–2.5, blush 0–2, viseme snap 0–1 (8000–8090). Calibration: "Set center" `Lt`, "Reset" `Ct`. Invert checkboxes: gaze X, pitch, roll; link-eyes `R`; mirror `U`; head/brows master `ie`.
- **Manual override drawer**: `Dt` checkbox; 16 sliders (`Pt()` factory) for head yaw/pitch/roll, eye L/R open, eye smile, gaze X/Y, mouth open, mouth form (±smile/frown), brow Y, brow furrow, funnel, shrug, mouth X, tongue; viseme buttons A/E/I/O/U toggle-style (press same vowel again → close); "Demo Speech" `li` toggle; "Clear manual" `Ho` resets all sliders (defaults incl. mouthForm 0.3) (8230–8340).
- **Spout panel**: enable checkbox `St` → `setSpoutEnabled`; compat/CPU-share checkbox `ss` → `setCompatMode` + `setSpoutCpuShare`; sender-name field `wt` + apply `Rt` → `setSpoutName`; resolution select `qs` ("WxH" string → `g.resize` + capture camera aspect); include-scene checkbox `At`. Status text includes OBS instructions ("Add Spout2 Capture → <name> → Composite: Default (Straight Alpha)") and a multi-GPU tip heuristic matching `intel|uhd|iris|hd graphics|microsoft basic|radeon(tm) graphics` in the reported GPU name (8300–8345).
- **Web fallback messaging**: without `window.cutelab.isElectron`, tracking panel switches to "Desktop Only" warnings (8346–8352).

## 3. Workflows

### 3.1 VTuber broadcast (primary)
1. Launch → splash → default model loads (URL `?model=` or localStorage `as_cutielab_active_model` or first registry entry).
2. Choose tracking source; VBridger/VTS-Mobile/iFacial run through main-process listeners; webcam/mic are fully local.
3. Optionally enable Spout2 sender; pick resolution/name; OBS consumes via Spout2 Capture with Straight Alpha.
4. Drive expressions via hotkeys/toggles; walk with A/D; reposition with middle-drag; double-middle-click resets.

### 3.2 Model import
Import ZIP/folder → validated (doc 08 §2) → installed under `userData/models/` → auto-selected → SFX preloaded → active model persisted.

### 3.3 Demo/manual posing
Manual-override sliders + viseme buttons (toggle semantics: pressing the active vowel again closes it; `Oi` helper 8110–8136) for keyposing without a tracker. **Demo Speech (corrected during reconciliation, audit AUD-M3)**: the `li` button (handler 8193) toggles a speech flag `H`, disables manual override, and relabels itself "Stop Speech"; while active, `H` is passed as `speechActive` to `computeIdleFallback` in the frame loop (8973), which drives a **procedural pseudo-viseme mouth cycle** (1356–1362: 6 steps of 0.52 s cycling A/E/I/O/U/closed with `pow(sin, 0.55)` envelopes plus head bob `sin(t·1.4)·0.14`). So the button animates the mouth without a tracker and without audio — but it is *not* inert, and there is **no speech synthesis or audio playback**. The earlier claim ("animates nothing by itself") was wrong (doc 12 #7).

## 4. Status/telemetry surface

`getStats()` (8921–8944 — anchor corrected, closure-audit REG-1) exposes appName "AS Adventurer CutieLab", model id/name, backdrop mode, model count, layer count, scene visibility, current camera, `isReceivingLive`, audio status, jump state, mouth sensitivities, and full current tracking frame — the shape of an automated smoke test.

## 5. URL/environment configuration

`?model=`, `?cam=` (stage|vtuber|closeup|exploded), `?toggle=` (comma list, force-on at boot), `?nosplash=1` — sourced from env `ASCUTIELAB_MODEL/CAM/CUSTOM_TOGGLE/NOSPLASH` (main.cjs:957–962; consumed index.beauty.js:7858–7880). Toggle list applies via `p.toggleCustomFx(id, true)` (7872–7875).