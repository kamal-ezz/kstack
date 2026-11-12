# Kstack

A personal software engineering skill for Codex and Claude Code, with a short
section per kind of work:

- **Build** — implementation and functional verification
- **Design** — frontend visual design
- **Review** — code review
- **Git** — Git and pull request operations
- **Ops** — infrastructure investigation and operations
- **Explain** — technical explanations

Kstack activates automatically for relevant software engineering requests; you
do not need to name it. Requests such as "fix this bug", "review these changes",
"improve this UI", or "explain this function" select the relevant mode from the
task and conversation context. General writing, non-software reviews and
explanations, and standalone artwork are outside its automatic trigger.
In Codex, use `$kstack` when you want to invoke it explicitly.

## Install

Requires Python 3, at least one of `codex` or `claude` on `PATH`, and a
filesystem that supports symbolic links. From this checkout:

```sh
python3 install.py --dry-run
python3 install.py
```

The installer detects `codex` and `claude` on `PATH` and links the skill folder
into `~/.codex/skills` and `~/.claude/skills`, respectively. It respects
`CODEX_HOME` and `CLAUDE_CONFIG_DIR` when set. Missing clients are skipped; if
none of the requested clients are detected, it exits with an error.

To install for one client only:

```sh
python3 install.py --target codex
# Or: python3 install.py --target claude
```

The script locates this collection relative to itself, so it can run from any
directory when invoked by its path.

Correct links are left alone. Existing same-name copies or different symlinks
are backed up under the client's `skill-backups/<timestamp>/` before replacement.
Unrelated skills, Codex's built-in skills, and Claude's synced folder are preserved.

## Updates

When upgrading from the six separate skills, rerun `python3 install.py` to
install `kstack`, then delete any old `hamilton`, `vignelli`, `ramsay`, `linus`,
`kranz`, and `feynman` entries from each client's `skills` folder; the installer
leaves them alone. Start a fresh client session after upgrading.

Installed skills point directly to this checkout, including supporting files,
metadata, and licenses. Edits and Git updates are immediately reflected through
the links; no copying, watcher, or background service is needed. An already-running
client may need a fresh session to reload skill instructions.

Keep this checkout in place. Rerun the installer after moving it or adding a new
skill. If you delete a source skill, remove its installed links as well. Editing
through an installed link also edits this checkout.

## Repository checks

Run the installer and evaluation-harness unit tests from the repository root:

```sh
python3 -B -m unittest discover -s tests -v
```

The evaluation harness requires Python 3.11+. Docker integration tests are opt-in;
see the evaluation guide for setup and commands.

## Test skill behavior

See [evals/README.md](evals/README.md) for the Codex-only Docker test environment:
realistic scenarios, frozen skill inputs, no-skill baselines, transcripts, isolated
behavioral checks, frontend screenshots, and evidence-based review rubrics.

## Repository layout

- [kstack/SKILL.md](kstack/SKILL.md): shared rules and the six work modes.
- [kstack/agents/openai.yaml](kstack/agents/openai.yaml): Codex display metadata.
- [install.py](install.py): symlink installer for detected clients.
- [tests/](tests/): installer and evaluation-harness tests.
- [evals/](evals/): scenarios, fixtures, independent checks, and the Docker runner.

## License

The skill is covered by [kstack/LICENSE.txt](kstack/LICENSE.txt). Design-mode
attribution is recorded in [kstack/NOTICE.txt](kstack/NOTICE.txt).
