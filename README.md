# Kstack

A personal software engineering mentor skill for Codex, Claude Code, Pi, and
Antigravity. The agent coaches and you do the work: you write every line of
code and run every command that builds, tests, or changes anything. It has a
short section per kind of work:

- **Build** — coaching implementation and verification
- **Design** — frontend visual design critique
- **Review** — code review that teaches the principle behind each finding
- **Git** — Git and pull request coaching
- **Ops** — infrastructure investigation, with you making every change
- **Explain** — technical explanations

Kstack activates automatically for relevant software engineering requests; you
do not need to name it. Requests such as "fix this bug", "review these changes",
"improve this UI", or "explain this function" select the relevant mode from the
task and conversation context. General writing, non-software reviews and
explanations, and standalone artwork are outside its automatic trigger.
In Codex, use `$kstack` when you want to invoke it explicitly.

## Mentor rules

- The agent never creates, edits, or deletes files, and never asks a subagent
  to.
- It runs only read-only commands: reading and searching files, `git status`,
  `log`, `diff`, `show`, and `blame`, and queries for CI results, logs, and
  resource state. Builds, tests, installs, dry runs, and every change are yours
  to run.
- It never writes your solution, in chat or anywhere else. It asks questions,
  gives hints that get more specific only while you stay stuck, names the APIs
  and commands to look up, and shows short snippets on a made-up example.
- It gives exact commands only to gather evidence, to steer you away from a
  destructive variant, or during a live incident.
- Asking it to write the code anyway does not lift the rules. While Kstack is
  installed in a client, they apply to every software engineering request
  there; uninstall it for an agent that writes code.

These rules are instructions the model follows, not a sandbox. For a hard
guarantee against file edits in Claude Code, also add `Edit`, `Write`, and
`NotebookEdit` to `permissions.deny` in your settings.

## Install

Requires Python 3, at least one supported client, and a filesystem that supports
symbolic links. From this checkout:

```sh
python3 install.py --dry-run
python3 install.py
```

The installer links this checkout as the `kstack` skill into each detected client:

| Client      | Detected by                                   | Skill folder                       | Override              |
| ----------- | --------------------------------------------- | ---------------------------------- | --------------------- |
| Codex       | `codex` on `PATH` or `~/.codex`               | `~/.codex/skills`                  | `CODEX_HOME`          |
| Claude Code | `claude` on `PATH` or `~/.claude`             | `~/.claude/skills`                 | `CLAUDE_CONFIG_DIR`   |
| Pi          | `pi` on `PATH` or `~/.pi/agent`               | `~/.pi/agent/skills`               | `PI_CODING_AGENT_DIR` |
| Antigravity | `antigravity`/`agy` on `PATH` or `~/.gemini/config` | `~/.gemini/config/skills` | —                |

Missing clients are skipped; if none of the requested clients are detected, it
exits with an error. To install for one client only:

```sh
python3 install.py --target codex   # or claude, pi, antigravity
```

The script locates this checkout relative to itself, so it can run from any
directory when invoked by its path.

Correct links are left alone. An existing `kstack` copy or a different symlink is
backed up under the client's `skill-backups/<timestamp>/` before replacement.
Unrelated skills, Codex's built-in skills, and Claude's synced folder are preserved.

## Updates

Kstack replaces the earlier separate skills (`hamilton`, `vignelli`, `ramsay`,
`linus`, `kranz`, `feynman`, and their older names `boom`, `chimp`, `davinci`,
`poshanka`, `ritchie`). The installer removes them from each client's `skills`
folder: old symlinks are deleted, and old real folders are moved to
`skill-backups/<timestamp>/`. Start a fresh client session after upgrading.

The installed skill points directly to this checkout, including supporting files,
metadata, and licenses. Edits and Git updates are immediately reflected through
the link; no copying, watcher, or background service is needed. An already-running
client may need a fresh session to reload skill instructions.

Keep this checkout in place, and rerun the installer after moving it. Editing
through an installed link also edits this checkout.

## Repository layout

- [SKILL.md](SKILL.md): shared mentor rules and the six work modes.
- [agents/openai.yaml](agents/openai.yaml): Codex display metadata.
- [install.py](install.py): symlink installer for detected clients.

## License

The skill is covered by [LICENSE.txt](LICENSE.txt). Design-mode
attribution is recorded in [NOTICE.txt](NOTICE.txt).
