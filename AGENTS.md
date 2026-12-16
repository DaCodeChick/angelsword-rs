# AGENTS.md — Operating Rules for All Agents

Repository-level rules for every agent and role (research, audit, reconciliation, or any
future development work) operating in this repository. Active task assignments further
narrow scope; they never relax the rules below.

## Repository layout

- `research/` — descriptive research corpus on the reference distribution (docs 00–14).
- `audit/` — independent audit of the research corpus. `audit/artifacts/` and `audit/tools/`
  are evidence/tooling support (artifacts are git-ignored; see `.gitignore`).
- `reconciliation/` — disposition of audit findings against primary evidence, plus
  corrections applied to `research/`.
- `work/` — ephemeral analysis artifacts (beautified copies, inventories). `work/beautified/`
  is git-ignored; `.orig.*` files are verbatim copies of reference sources and must stay
  byte-identical.
- The external reference distribution lives outside this repository (see any doc's path
  convention below) and is **immutable**.

## Privacy and sanitization (blocking)

- Never expose the repository owner's real name, local account name, home-directory name,
  email address, or other private identifying information in any repository artifact —
  including documentation, source, comments, scripts, configuration, logs, reports,
  generated artifacts, test fixtures, examples, and this file.
- Never write absolute paths containing personal account identifiers.
- Path conventions:
  - Home-relative paths: `~/...`
  - Files inside this repository: repository-relative (e.g., `research/09-frame-output-and-spout.md`).
  - External reference material: reference-root-relative (define the reference root once per
    document with a `~/`-relative prefix).
- Executable tooling that requires absolute paths must resolve home-relative paths at runtime using the language's appropriate path-expansion mechanism (e.g., `pathlib.Path.expanduser()` or `os.path.expanduser()` in Python — a leading `~` in a literal is **not** expanded by standard file operations). Never hardcode personal absolute paths; prefer repository-relative paths or a configurable reference-root argument.
- Sanitize captured command output, stack traces, environment dumps, and tool output before
  persisting them to any artifact.
- When reporting a privacy violation, describe its location and category without reproducing
  the matched private identifier.
- Any newly introduced private information is a completion-blocking defect: fix it before
  declaring the task done, and run a privacy scan over all created/modified artifacts first.

## Reference integrity

- Treat the external reference distribution and original reference artifacts as immutable:
  no modify, rename, reformat, delete, or overwrite.
- Never execute untrusted reference binaries or scripts (including frozen/exe artifacts and
  their bundled interpreters) without explicit authorization. Static inspection only.
- Preserve evidence provenance: original evidence stays distinguishable from derived analysis.
  Beautified/decompiled/extracted material is derived and must be kept separate from verbatim
  copies.
- Do not silently alter historical research, audit, or reconciliation records. Correct prior
  claims in place with visible traceability (correction note, and strike-through where the
  document's convention calls for it).
- Modify existing deliverables only when the active assignment authorizes it.

## Research integrity

- Primary evidence outranks prior conclusions — including conclusions from earlier research,
  audit, and reconciliation passes. Every finding is an independently verifiable claim;
  re-verify before accepting.
- Classify findings explicitly: Verified / Source-derived / Inferred / Proposed / Unresolved.
  Never present inference or proposal as established fact.
- Preserve mathematical and binary precision: exact integer widths, signedness, masks/shifts,
  endianness, layout, operation ordering, rounding, units, and data representations. Do not
  substitute cleaner semantics for legacy behavior without flagging the divergence.
- Validate every citation against its actual source location before writing it; re-anchor
  citations after any re-beautification or reformat.
- Never equate static analysis with observed runtime behavior. If nothing was executed, all
  dynamic claims are source-derived or inferred and must say so.
- Never claim exhaustive coverage without demonstrating it (counts derived from the artifact,
  set-differences, complete listings).
- Document limitations, unresolved questions, and blockers explicitly rather than manufacturing
  certainty.

## Scope discipline

- Respect the active role and task boundaries:
  - **Research** assignments stay descriptive — no implementation planning, technology
    selection, replacement architecture, portability strategy, or fixes/improvements.
  - **Audit** assignments stay independently evaluative — auditor findings are claims to be
    checked, not authority.
  - **Reconciliation** assignments must independently verify each proposed correction against
    primary evidence before accepting it, and record a disposition for every finding.
- Current research-phase restrictions apply to research-phase assignments only; do not impose
  them permanently on future development assignments unless a future assignment repeats them.

## Repository hygiene

- At the start of a substantial task, record the starting commit and working-tree state
  (`git rev-parse HEAD`, `git status`).
- Preserve unrelated user changes: never revert, overwrite, or discard modifications you did
  not make.
- Never run indiscriminate recursive text substitutions across binary files, beautified
  copies treated as evidence, or Git internals.
- Do not commit or push unless explicitly authorized.
- Keep generated/temporary analysis artifacts in `work/` (or another ignored location),
  separated from permanent deliverables (`research/`, `audit/`, `reconciliation/`).
- Do not introduce dependencies or tooling without need; prefer what the environment already
  provides.

## Completion checklist (before declaring any task complete)

1. Verify compliance with the active assignment's scope and deliverables.
2. Verify reference integrity (reference root and prior records unmodified unless authorized).
3. Verify evidence and citation accuracy where applicable.
4. Verify cross-document consistency where applicable.
5. Privacy-scan all newly created and modified artifacts; report results without reproducing
   sensitive matches.
6. Review `git status` and relevant diffs; confirm nothing unintended changed.
7. Report remaining uncertainties, blockers, and limitations accurately.