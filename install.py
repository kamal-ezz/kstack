#!/usr/bin/env python3
"""Link the kstack skill into Codex, Claude Code, Pi, and Antigravity."""

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import shutil
import sys
import tempfile


SKILL_NAME = "kstack"

# Skills that kstack replaced, including names they had earlier in this
# repository's history. Installed copies of these are removed.
LEGACY_SKILLS = (
    "boom", "chimp", "davinci", "feynman", "hamilton", "kranz",
    "linus", "poshanka", "ramsay", "ritchie", "vignelli",
)

# client: (executables, root override variable, default root under $HOME)
CLIENTS = {
    "codex": (("codex",), "CODEX_HOME", ".codex"),
    "claude": (("claude",), "CLAUDE_CONFIG_DIR", ".claude"),
    "pi": (("pi",), "PI_CODING_AGENT_DIR", ".pi/agent"),
    "antigravity": (("antigravity", "agy"), None, ".gemini/config"),
}


def backup_path(root, name):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    backup = root / "skill-backups" / stamp / name
    backup.parent.mkdir(parents=True, exist_ok=True)
    return backup


def install_skill(source, root, dry_run=False):
    skills = root / "skills"
    destination = skills / SKILL_NAME
    if destination.is_symlink() and destination.resolve() == source:
        print(f"  Already linked: {destination}")
        return
    if not destination.is_symlink() and destination.exists() and destination.resolve() == source:
        print(f"  Already installed: {destination}")
        return
    if skills.exists() and source.is_relative_to(skills.resolve()):
        raise OSError(f"Refusing to install from inside {skills}: {source}")
    exists = destination.exists() or destination.is_symlink()
    if dry_run:
        action = "Replace (with backup)" if exists else "Link"
        print(f"  {action}: {destination} -> {source}")
        return

    skills.mkdir(parents=True, exist_ok=True)
    backup = None
    # Verify link creation works before moving an existing installation.
    with tempfile.TemporaryDirectory(prefix=".skill-install-", dir=root) as staging:
        staged = Path(staging) / SKILL_NAME
        staged.symlink_to(source, target_is_directory=True)
        if exists:
            backup = backup_path(root, SKILL_NAME)
            destination.rename(backup)
        try:
            staged.rename(destination)
        except OSError:
            if backup is not None:
                backup.rename(destination)
            raise
    print(f"  Linked: {destination} -> {source}")
    if backup is not None:
        print(f"    Previous installation: {backup}")


def remove_legacy_skills(source, root, dry_run=False):
    """Unlink old skill symlinks; move old skill directories to a backup."""
    for name in LEGACY_SKILLS:
        path = root / "skills" / name
        if path.is_symlink():
            if dry_run:
                print(f"  Remove old link: {path}")
            else:
                path.unlink()
                print(f"  Removed old link: {path}")
        elif path.exists():
            if source.is_relative_to(path.resolve()):
                raise OSError(f"Refusing to move the source directory: {path}")
            if dry_run:
                print(f"  Remove old skill (with backup): {path}")
            else:
                backup = backup_path(root, name)
                path.rename(backup)
                print(f"  Removed old skill: {path}")
                print(f"    Backup: {backup}")


def client_root(variable, default):
    configured = os.environ.get(variable) if variable else None
    return Path(configured).expanduser().absolute() if configured else Path.home() / default


def detect(executables, root):
    """Return how a client was found, or None when it is not installed."""
    for name in executables:
        found = shutil.which(name)
        if found:
            return found
    # Desktop apps may not put a launcher on PATH; their config folder counts.
    if root.is_dir():
        return str(root)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target", choices=["all", *CLIENTS], default="all",
        help="Client to install into (default: all detected clients)",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Show planned changes without writing files",
    )
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    if not (source / "SKILL.md").is_file():
        parser.error(f"No SKILL.md found in {source}")

    detected = 0
    for client, (executables, variable, default) in CLIENTS.items():
        if args.target not in ("all", client):
            continue
        root = client_root(variable, default)
        found = detect(executables, root)
        if found is None:
            print(f"Skipping {client}: not found on PATH or at {root}.")
            continue
        detected += 1
        print(f"{client}: {found}")
        install_skill(source, root, args.dry_run)
        remove_legacy_skills(source, root, args.dry_run)

    if not detected:
        print("No requested clients detected. Install them or add their executables to PATH.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, shutil.Error) as error:
        print(f"Installation failed: {error}", file=sys.stderr)
        sys.exit(1)
