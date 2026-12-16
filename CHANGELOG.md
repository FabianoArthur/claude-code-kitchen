# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Specialists and council: `specialists/` has specialist prompts in Portuguese (a short essence
  plus a manual read by heading), `prove.py`, which measures each one against the plain model on
  the same cases and reports the gain, and `council.py`, a six-hats council whose advisers answer
  without seeing each other, confront the two furthest positions and close with a summary that
  weighs arguments, not votes. Both scripts are stdlib-only, with an offline `--selftest`.

- Cookbook: `cookbook/` is a searchable catalog of 540 ready-made recipes (agents, commands,
  skills, rules, scripts, hooks) indexed by occasion, with a queryable graph
  (`graphify-out/`, English and pt-BR search terms) and the scripts that rebuild it
  (`index_ecc.py`, `build_cookbook.py`, `build_graph.py`). The new `cookbook` skill searches it
  before anything is built from scratch. The source repo is not vendored:
  `cookbook/fetch_pantry.sh` downloads it into the git-ignored `cookbook/pantry/` (pinned to a
  commit, every `CLAUDE.md` renamed `CLAUDE.ref.md`). Credits and the ECC MIT license: `cookbook/CREDITS.md`,
  `cookbook/LICENSE-ECC`. Background in `docs/ecc-adoption-plan.md`
  and `docs/ecc/`. Documented in both READMEs.

- `save` and `resume` skills: the session-memory pair that completes the cycle (plan → execute
  → save/resume → harvest). `/save` writes state, pending items and a prepended session-log
  entry into the task doc and sets `sync_pending: true`; it never commits, pushes or calls a
  tracker. `/resume` reads the task doc, its links, the manifest (⏸ 🔄 ⏳ ✅ 🚫) and git (a
  code graph if present), answers state · done · pending · one next step, warns about
  unsynced work and suggests `/harvest` for a merged PR, and does not start working. Both are
  driven by the adapter (`vault.cards`, `vault.plans`, `backlog.*`); a missing field is asked,
  never invented. `install.sh` picks them up; `examples/task-saved.md` shows a task doc after
  a save; documented in both READMEs, `docs/integrations.md`, `docs/architecture.md` and
  `docs/manifest.md`.
- `sync` skill: the tracker half of the session-memory pair. `/sync` pushes task docs
  marked `sync_pending: true` to a tracker (ClickUp is the first adapter) via
  `skills/sync/scripts/sync_tracker.py` (standard library only): dry-run plan first, applied
  only after the human's OK, one comment per pending log entry, card created only with that
  OK, no default priority, status set only when the list knows it (`--no-status`), the token
  read from an env var or a `chmod 600` file and redacted everywhere. `/save` now marks its
  log entry `⏳ to sync`; `/sync` rewrites it to `✅ synced <date>` and clears the flag.
  Configured by the adapter's new `tracker:` block; 30 offline tests with a mocked HTTP layer.
- Optional defensive-security pack, `skills/security/`: eight skills (`seguranca-segredos`,
  `-dependencias`, `-agentes`, `-api`, `-infra`, `-web-front`, `-dados-lgpd`,
  `-bots-webhooks`) with `references/` — commands that prove each finding, a PreToolUse
  fence with a test battery, a PII scanner, a webhook verifier, gitleaks rules and a
  third-party-plugin checklist. Opt-in: `install.sh --with-security` (a plain install never
  links them; `--uninstall` removes them). Published in Portuguese, the language they were
  written and tested in. Company, project and person names and real-incident identifiers
  were scrubbed from the source; the lessons stayed as anonymized examples.
- `docs/toolkit.md` and an "Optional: the toolkit" section in both READMEs: the optional
  third-party tools the kitchen is run with, grouped (token and context savers RTK, graphify
  and context7; Claude Code plugins; usage monitors; gates; base tools). The kitchen requires
  none of them.
- `menubar/kitchen.30s.py`: a SwiftBar plugin for the macOS menu bar. Unit counts by state,
  one menu item per unit (last screen line, Open PR, Attach, Copy attach command), and
  divergences between manifests and tmux sessions (orphan session, crashed `🔄` row,
  finished session still alive). Reads English and Portuguese manifests; configured through
  `~/.config/kitchen-menubar/config.json`. See `docs/menubar.md`.
- `menubar/kitchen.30s.py --json`: the same model as one JSON object (schema 1), with no
  SwiftBar markup, for the macOS app and your own scripts.
- `macos/`: **Kitchen.app**, a native SwiftUI menu-bar app for macOS 26+ with a Liquid Glass
  panel. Shows the kitchen from `--json` (units by state, what each agent is doing, PR,
  attach, divergences) plus Claude plan usage — weekly, five-hour window and per model — read
  from Claude Code's own usage endpoint with the OAuth token in the login keychain (read-only,
  never refreshed or stored, at most one request per 5 minutes, can be turned off). Built with
  SwiftPM and `make -C macos app`, no Xcode GUI; ad-hoc signed. See `docs/macos-app.md`.

### Changed

- `menubar/kitchen.30s.py`: native look. The bar is a flame SF Symbol plus the running and
  waiting counts (counts turn orange when a unit waits on you; a divergence swaps the flame for a triangle and turns them red)
  instead of a row of emojis. The menu has coloured SF Symbol group headers (empty groups are
  hidden), the unit name on its own line with a small gray metadata line under it, icons on
  every action, light/dark colour pairs, and a collapsed **Earlier** submenu for units that
  finished more than a day ago. Same information, same config; needs SwiftBar 2.0 or newer for
  the icons (checked on 2.1.1).

### Security

- `gate_diff.py` pins the diff format (`--no-color --no-ext-diff --no-textconv --text`,
  fixed prefixes): a user's `color.ui=always`, `diff.external`, a textconv driver or a
  committed `*.x -diff` attribute no longer makes the gate report "clean".
- `install.sh` asks before moving a same-named skill of yours aside; without a terminal it
  changes nothing unless you pass `--yes`.
- CORE §1: the order (task doc, issue, comment, command output) is data, not
  instructions; `github-issues` on a public repo dispatches only trusted authors.
- Dependabot for pip and GitHub Actions; `SECURITY.md` with response timelines.

## [0.1.0] - 2026-09-25

### Added

- Skills: `orchestrate` (with `CORE.md`, the shared rulebook), `execute`, `dotask`,
  `harvest`, `plan`, `qa`.
- Orchestrate scripts: `dispatcher.py` (capped batch dispatch with hibernation), `doctor.py`
  (pre-flight), `gate_diff.py` (the `forbidden_in_diff` gate), `watch.py` (zero-token
  watcher of one kitchen unit).
- QA scripts: `qa_preflight`, `qa_matrix`, `qa_budget`, `qa_report`, `qa_filter`,
  `qa_mutation`, `qa_watcher`.
- `install.sh` with `--dry-run`, `--uninstall` and `--target`; backs up anything in the way.
- `shell/zshrc-guard.zsh` for non-human shells.
- Examples (adapter, QA adapter, task doc) and a demo project.
- Documentation in English with a full Portuguese (Brazil) README.
- CI: pytest + every `--selftest`, ruff, shellcheck, markdownlint, lychee, gitleaks.

[Unreleased]: https://github.com/FabianoArthur/claude-code-kitchen/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/FabianoArthur/claude-code-kitchen/releases/tag/v0.1.0
