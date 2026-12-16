# 13 — Requirements Traceability Matrix

Every requirement ID, its evidence citation (research corpus document/section), the primary-evidence
anchor where a precise equation/constant/protocol field matters, verification method, and
classification flags. "DR-flag" = reference-derived but carries a decision cross-reference;
"DEC-nn" points into `14-owner-decisions.md` (outcomes in `16-owner-approval-record.md`);
"UL-nn" into `12-evidence-limitations.md`.

**Phase 2B note**: the Class column preserves the Phase 2A evidence classification; DEC flags
marked "DR"/"EL" there are now **resolved** — per-requirement approval status and amendments are
authoritative in `17-requirement-dispositions.md`. The six new requirements (AVATAR-014,
RENDER-014, TRACK-018, OUTPUT-011, INPUT-007, NFR-015) are owner-decision derived (provenance:
`16-owner-approval-record.md`), not reference-derived; their rows cite the decision instead of a
research anchor.

**Phase 2C note**: no identifiers, evidence rows, or anchors changed. The four supplementary
clarifications (Q-01..Q-04, doc 16) were closed with no matrix impact — the amended requirements
(REQ-INPUT-004, REQ-TRACK-007/013, REQ-ANIM-012, REQ-UI-012) keep their existing rows, anchors,
and citations.

Anchor convention: renderer line numbers refer to the beautified reference bundle as cited by the
corpus (`work/beautified/index.beauty.js`); `main.cjs`/`vbridgerServer.cjs`/`spout_sender.py` lines
as cited by the corpus. Anchors are traceability aids; the research corpus remains authoritative.

## REQ-AVATAR (02-avatar-and-assets.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| AVATAR-001 | research/04 opening, §1/§3/§5 | manifest 13,823 B | STATIC-ASSET; WF | RD |
| AVATAR-002 | research/04 §1.1 | 242, 255–256 | STATIC-ASSET; VIS | RD |
| AVATAR-003 | research/04 §1.1 | 960×1280 canvas; w=0.6625→636 px | MAT; VIS | RD |
| AVATAR-004 | research/04 §1.2 | neckPivot/mouthAnchor/faceTiltRad 0.14835 | INS; VIS | RD |
| AVATAR-005 | research/04 §1.1 | `Bn` 4446; eye ids 4636/4708 | STATE; WF | RD, DR-flag DEC-03 |
| AVATAR-006 | research/04 §1.3; 05 §1–2 | fallback `Dn` 7329 | STATIC-ASSET; STATE | RD |
| AVATAR-007 | research/04 §3 | 4740, 1048–1067, 1119, 4767 | STATIC-ASSET; MAT | RD |
| AVATAR-008 | research/04 §4 | `ja` 2240, `qa` 1865–2230, `Za` 2565, 8877 | STATE; VIS | RD, UL-08 |
| AVATAR-009 | research/04 §1; 07 §7 | `Ki()` 7763–7800 | WF; STATE | RD |
| AVATAR-010 | research/04 §1; 05 §4 | `js(n)` 7644–7646 | STATE | RD |
| AVATAR-011 | research/03 §6; 10 §2 | token `Ai` 7787/7820; error 7817 | STATE; WF | RD |
| AVATAR-012 | research/11 §2 | `Ei()` 7893; teardown 8633–8634; 6688 | PERF; INS | RD, DR-flag DEC-09 |
| AVATAR-013 | research/04 §6; 01 §4 | 39/39 set-difference | STATIC-ASSET; VIS | DR (DEC-03 — resolved) |
| AVATAR-014 | DEC-03 (16-owner-approval-record) | — | STATIC-ASSET; I/O | Owner-decision derived (new) |

## REQ-RENDER (03-rendering.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| RENDER-001 | research/04 §1.1/§2; 05 §3.1 | 249–256 | VIS | RD |
| RENDER-002 | research/04 §2; 05 §5 | factors 204/205, 201/205; `Tn` blit | VIS; MAT | RD |
| RENDER-003 | research/04 §2/§6; 05 §1/§3.1 | `""`/`"srgb"` 6325; 7465 | INS; VIS | RD, UL-07 |
| RENDER-004 | research/04 §2; 05 §3.2/§6 | 1008/1006; atlas 372 | INS; VIS | RD |
| RENDER-005 | research/04 §2; 06 §5 | `ji` 213–403; `deform` 400+ | MAT; STATE | RD |
| RENDER-006 | research/04 §2; 05 §3.2 | 372–378 | MAT; VIS | RD |
| RENDER-007 | research/04 §2 | `setMask` 363–368; feed ~4895 | VIS; STATE | RD |
| RENDER-008 | research/05 §4 | `ii` 7361–7381; clamp 8567–8578; 8998–8999 | MAT; STATE | RD |
| RENDER-009 | research/05 §4 | 8533–8545, 8555–8578, ~8510–8513 | STATE; WF | RD, DR-flag DEC-06 |
| RENDER-010 | research/12 #6 | 8496–8498 | STATE | RD, DR-flag DEC-08 |
| RENDER-011 | research/05 §1–2 | `$s` 7660; 8997 | STATE; WF | RD |
| RENDER-012 | research/05 §5; 09 §2 | 9006–9014 | STATE | RD |
| RENDER-013 | research/05 §1 | `Un` 7384+ | VIS | P → in scope (DEC-11) |
| RENDER-014 | DEC-08 (16-owner-approval-record) | — | STATE; WF | Owner-decision derived (new) |

## REQ-ANIM (04-animation-and-deformation.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| ANIM-001 | research/06 §1 | `$e` 3172–3186 (AUD-H2/REG-2) | MAT | RD |
| ANIM-002 | research/06 §1 | count 35; 3189–3223; 3202/3203 | INS; MAT | RD, DR-flag DEC-07 |
| ANIM-003 | research/06 §2 | 3254–3263 (REG-7 verbatim) | MAT; STATE | RD |
| ANIM-004 | research/06 §2 | 3237, 3242, 3244, 3265; 8377 | MAT; STATE | RD |
| ANIM-005 | research/06 §3 | 4802–4830 (AUD-L3 polarity) | MAT; STATE | RD |
| ANIM-006 | research/06 §5 | 5743–5790; 4972–4989 | MAT; VIS | RD |
| ANIM-007 | research/06 §4 | 4840–4870; clamp 4861 | MAT; STATE | RD |
| ANIM-008 | research/04 §3; 06 §6 | 4904–4908; 4867; `qi` 630; `evalCh` 1041 | MAT; STATE | RD |
| ANIM-009 | research/06 §7 | `Va` 1122; 1382–1573; `sn` 3348 | STATE; WF | RD |
| ANIM-010 | research/06 §7 | `en` 3063; ~4339 | VIS | P |
| ANIM-011 | research/06 §9; 03 §3 | `computeIdleFallback` 1313; 8973 | STATE; WF | RD |
| ANIM-012 | research/06 §9; 10 §3.3 | 1356–1362; 8193 (AUD-M3) | MAT; STATE | RD |
| ANIM-013 | research/06 §8; 07 §5 | 7247–7300; 8976–8990 | MAT; I/O | RD |
| ANIM-014 | research/06 §8; 10 §2 | `Yn` 6600; 6750, 6786, 6688, 7792, 7689 | STATE; WF | RD |
| ANIM-015 | research/06 §7 (AUD-L16) | 3800/4109, 4571, 192 | VIS; INS | P, DR-flag DEC-03 |

## REQ-TRACK (05-tracking-and-input.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| TRACK-001 | research/07 opening | `io()` ~8330 | STATE; WF | RD, DR-flag DEC-04 |
| TRACK-002 | research/07 §1; 03 §1; 11 §1 | main.cjs:1540, 644; server 241 | PROTO | DR (DEC-04) |
| TRACK-003 | research/07 §2 | port 21412 | PROTO (fixture-limited) | DR (DEC-04) |
| TRACK-004 | research/07 §3; 12 #13 | :49983; 32 KiB | PROTO | DR (DEC-04) |
| TRACK-005 | research/07 §4 | 6911–6920, 6905–6935, 6949–6990, 7080–7083 | STATE; WF | RD, UL-04 |
| TRACK-006 | research/07 §4 (AUD-H1) | 7062–7078 | MAT (arithmetic); axes blocked UL-05 | EL |
| TRACK-007 | research/07 §4 | 6991–7060 | MAT | RD |
| TRACK-008 | research/07 §5 (AUD-M7, INFO-1) | `Go` 7123–7175; 7233, 7256–7259 | MAT | RD |
| TRACK-009 | research/07 §5 | 7247–7300 | MAT | RD |
| TRACK-010 | research/07 §6; 06 §9 | 5911 | STATE | RD |
| TRACK-011 | research/07 §6 | 5934, 5944 | I/O; STATE | RD |
| TRACK-012 | research/07 §6 | 5958–5965 | MAT | RD |
| TRACK-013 | research/07 §6; 12 #12 | 5975–5982 | MAT | RD |
| TRACK-014 | research/07 §6 (AUD-M4) | 6015–6040 | MAT | RD |
| TRACK-015 | research/07 §6 | 6041–6048, 6060–6105, 6107+ | MAT | RD |
| TRACK-016 | research/07 §6 | 5913–5922 | STATE | RD |
| TRACK-017 | research/07 §6 | 5880–5882 | MAT | RD |
| TRACK-018 | DEC-04 (16-owner-approval-record); contrast research/11 §1 | main.cjs:644 | PROTO/STATE | Owner-decision derived (new) |

## REQ-INPUT (05-tracking-and-input.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| INPUT-001 | research/07 §6; 10 §2 | 8075–8171 | WF; STATE | RD |
| INPUT-002 | research/04 §4 | `Oi` 8110–8136 | MAT; WF | RD |
| INPUT-003 | research/07 §6 | 8067–8073 | STATE | RD |
| INPUT-004 | research/07 §7 (AUD-L7/L10) | 8596–8623; 8583–8592 | STATE; WF | RD |
| INPUT-005 | research/10 §2; 07 §5 | 8211–8212, 8406–8408 | WF | RD |
| INPUT-006 | research/10 §2; 11 §2; 12 #19 | `In.stop()` 7109–7125 | WF | RD |
| INPUT-007 | DEC-11 (16-owner-approval-record) | — | STATE; WF | Owner-decision derived (new) |

## REQ-MODEL (06-model-creation-and-import.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| MODEL-001 | research/04 §5; 08 §2 | main.cjs:1161–1341; 7904–7960 | WF | RD |
| MODEL-002 | research/04 §5; 08 §2 | `Wn` 7360 | I/O | RD |
| MODEL-003 | research/08 §2 (D-5) | depth ≤6 / ≤4 | I/O | RD |
| MODEL-004 | research/08 §2 (AUD-M11) | main.cjs:305, 460, 434, 984–1010 | I/O | RD |
| MODEL-005 | research/03 §1; 11 §1 | staging + renameSync | STATE; WF | RD |
| MODEL-006 | research/03 §1; 08 §2 (D-6) | main.cjs:1081–1110 | I/O | RD |
| MODEL-007 | research/04 §5; 10 §2 | 7654–7666, 7900–7903 | WF | RD |
| MODEL-008 | research/12 #16; 04 §5 | 7948; `Ei()` 7893 | WF | DR (DEC-01) |
| MODEL-009 | research/08 §4; 03 §5; 12 #10 | `loadCustomManifestForQa` 8787 | INS; WF | P, DR-flag DEC-13 |
| MODEL-010 | research/11 §5 | status-text pattern | WF | P |

## REQ-OUTPUT (07-frame-output-and-interoperability.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| OUTPUT-001 | research/05 §5; 09 §2 | 9006–9009 | STATE | RD |
| OUTPUT-002 | research/09 §2/§7 | validation; 8496–8498 | I/O | RD |
| OUTPUT-003 | research/05 §5; 09 §7 (AUD-M5) | 6565; `Tn` | MAT; I/O | RD |
| OUTPUT-004 | research/09 §2 (AUD-M6); 13 #8 | 6578/6581 `invert=!0` | VIS/I-O | EL (DEC-05, UL-02) |
| OUTPUT-005 | research/09 §7 | payload schema | INS | RD |
| OUTPUT-006 | research/09 §5 | 6442, 6558 | PERF | RD, DR-flag DEC-09 |
| OUTPUT-007 | research/09 §5 (AUD-H3); 12 #5 | main.cjs:1453–1512; 6557 | STATE; PERF | RD |
| OUTPUT-008 | research/05 §5; 09 §5 (AUD-L15) | 6567–6583 | STATE | RD |
| OUTPUT-009 | research/09 §6; 11 §1 | restart ≤2/1500 ms; 400 ms | STATE; WF | RD |
| OUTPUT-010 | research/10 §2; 09 §3–4 | 8300–8345; name regex | INS; WF | RD |
| OUTPUT-011 | DEC-05 (16-owner-approval-record); research/09 §4/§7 | — | Platform interop (deferred) | Owner-decision derived (new) |

## REQ-UI (08-interface-and-workflows.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| UI-001 | research/10 §5; 11 §4 | main.cjs:957–962; 7868–7876 | WF | RD |
| UI-002 | research/10 §3.1 | — | WF | RD |
| UI-003 | research/10 §3.2; 04 §5 | — | WF | RD |
| UI-004 | research/10 §2; 03 §4 | 7654–7666 | WF; STATE | RD |
| UI-005 | research/10 §2 | `hi(preset)` | WF; STATE | RD |
| UI-006 | research/10 §2 | 8377, 8126–8131 | WF | RD |
| UI-007 | research/10 §2–3.3 | 8230–8340 | WF | RD |
| UI-008 | research/10 §2; 07 §1–3 | `so()` 8258–8260 | WF | RD, DR-flag DEC-04 |
| UI-009 | research/10 §2; 03 §4; 07 §6 | 8000–8090 | WF; MAT | RD |
| UI-010 | research/10 §2; 05 §5 | 8476–8484 | WF | RD, DR-flag DEC-05 |
| UI-011 | research/10 §1/§4; 03 §3 | 8940–8958, 8921–8944, 9016 | STATE; WF | RD |
| UI-012 | research/03 §4 | localStorage key list | WF | RD, DR-flag DEC-02 |
| UI-013 | research/11 §5; 12 #17 | 9024–9026 | WF | RD + P (startup visibility) |
| UI-014 | research/10 §2 | 7689 | WF | RD |

## REQ-RUNTIME (09-runtime-and-nonfunctional.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| RUNTIME-001 | research/03 §3; 11 §2 | 8966–8971; 8960–8964 | STATE | RD |
| RUNTIME-002 | research/11 §3 | 7787/7820; 6861/6946/7109; 7200/7209/7237 | STATE | RD |
| RUNTIME-003 | research/03 §5; 12 #10 | 8637–8944 | MAT/I-O | RD |
| RUNTIME-004 | research/03 §6; 09 §6; 11 §2 | 8633–8634 | WF | RD |
| RUNTIME-005 | research/11 §2 | — | INS | RD |
| RUNTIME-006 | research/11 §1; 07 §1/§3 | main.cjs:644, 241 | PROTO/STATE | DR (DEC-04) |

## REQ-NFR (09-runtime-and-nonfunctional.md)

| ID | Evidence | Anchor | Verification | Class |
|---|---|---|---|---|
| NFR-001 | research/13 #10 | pacing constants only | PERF | P, DR-flag DEC-09 |
| NFR-002 | research/09 §5 (AUD-L15) | — | PERF | EL, DEC-09 |
| NFR-003 | research/11 §2 | disposal patterns | PERF | P |
| NFR-004 | research/11 §1 | main.cjs:951 | PERF | P, DEC-09 |
| NFR-005 | research/11 §5; 07 §4; 09 §6 | — | STATE/WF | RD |
| NFR-006 | research/07 §1; 06 §1 | ±1000 clamp; 0.033 | MAT | RD |
| NFR-007 | research/11 §3 | 7322, 5944, DANGEROUS_KEYS | I/O | RD |
| NFR-008 | research/03 §1/§5; 11 §1; 12 #10 | 196–210; 8637–8944 | INS; I/O | RD + P, DEC-13 |
| NFR-009 | research/08 §1 | outbound-path enumeration | INS | RD + P |
| NFR-010 | research/03 §5; 10 §4 | 8637–8944 | INS | P |
| NFR-011 | research/02; 12 #3 | license inventory | INS | P |
| NFR-012 | (absence in research/10) | — | Unresolved | P (open) |
| NFR-013 | research/01 §1 | unsigned exe note | — | DR (DEC-01/10) |
| NFR-014 | research/02 | authorship fields | INS | DR (DEC-10 — resolved) |
| NFR-015 | DEC-13 (16-owner-approval-record) | contrast research/12 #10/#17 | INS; WF | Owner-decision derived (new) |

## REQ-COMPAT (10-compatibility.md)

| ID | Dimension | Decision gate | Verification posture | Class |
|---|---|---|---|---|
| COMPAT-001 | Avatar assets | DEC-03 | Static now; visual blocked (UL-07) | DR |
| COMPAT-002 | Manifest/configuration | DEC-03 | Static parse tests | DR |
| COMPAT-003 | Tracking protocols | DEC-04 | Bounds static; interop needs fixtures | DR |
| COMPAT-004 | Animation behavior | DEC-07 | Numerical vs functional equivalence | DR |
| COMPAT-005 | Rendering/visual | DEC-06 | Blocked on baseline (UL-07/UL-08) | DR |
| COMPAT-006 | Frame-output interop | DEC-05 | Alpha contract static; orientation UL-02 | DR |
| COMPAT-007 | User workflows | DEC-11 | WF verification | DR |
| COMPAT-008 | Settings | DEC-02 | Recommended: not required | DR |

**Coverage check**: every requirement ID in docs 02–10 appears exactly once above; every
reference-derived row cites a research corpus document; every new row cites its owner-decision
provenance. Totals and approval-status counts are tabulated in `15-requirements-summary.md`
and `17-requirement-dispositions.md` (132 identifiers after Phase 2B).