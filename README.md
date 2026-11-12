# Personal skills

One skill, **kstack**, with a short section per kind of work:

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

Requires Python 3 and a filesystem that supports symbolic links:

```sh
python3 install.py --dry-run
python3 install.py
```

The installer detects `codex` and `claude` on `PATH` and links the skill folder
into `~/.codex/skills` and `~/.claude/skills`, respectively. It respects
`CODEX_HOME` and `CLAUDE_CONFIG_DIR` when set. Missing clients are skipped; if
none of the requested clients are detected, it exits with an error.

Use `--target codex` or `--target claude` to select one client. The script locates
this collection relative to itself, so it can run from any directory.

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

## Test skill behavior

See [evals/README.md](evals/README.md) for the Codex-only Docker test environment:
realistic scenarios, frozen skill inputs, no-skill baselines, transcripts, isolated
behavioral checks, frontend screenshots, and evidence-based review rubrics.
