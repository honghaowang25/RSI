#!/usr/bin/env python3
"""Report a Git review scope as JSON. Requires Python 3.9+ and Git."""
import argparse
import json
import os
import subprocess
import sys


def git(repo, *args, allow_empty=False):
    """Run a local read-only command and preserve path separators in its output."""
    cmd = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
           "-c", "core.quotePath=false", "-C", repo, *args]
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    proc = subprocess.run(cmd, capture_output=True, env=env, check=False)
    if allow_empty and proc.returncode == 1 and not proc.stderr:
        return ""
    if proc.returncode:
        raise ValueError(proc.stderr.decode("utf-8", "replace").strip()
                         or f"Git failed with status {proc.returncode}")
    return proc.stdout.decode("utf-8", "surrogateescape").rstrip("\n")


def resolve(repo, ref):
    return git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}")


def changes(repo, *revisions):
    """Show both sides of renames as separate paths to avoid collapsing deletions."""
    raw = git(repo, "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
              "--name-status", "-z", *revisions, "--")
    fields = raw.split("\0")[:-1]
    return [{"status": status, "path": path}
            for status, path in zip(fields[::2], fields[1::2])]


def worktree(repo):
    if git(repo, "rev-parse", "--is-inside-work-tree") != "true":
        raise ValueError("Worktree mode needs a non-bare working tree.")
    root = git(repo, "rev-parse", "--show-toplevel")
    head = git(root, "rev-parse", "--verify", "--quiet", "HEAD", allow_empty=True)
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z", "--")
    return {"mode": "worktree", "head": head or None,
            "staged": changes(root, "--cached"), "unstaged": changes(root),
            "untracked": untracked.split("\0")[:-1]}


def single_commit(repo, ref):
    target = resolve(repo, ref)
    header = git(repo, "cat-file", "commit", target).partition("\n\n")[0]
    parents = [line[7:] for line in header.splitlines() if line.startswith("parent ")]
    if len(parents) > 1:
        raise ValueError("Merge commit. Choose the appropriate parent using "
                         "--base PARENT --head REV --direct. Parents: " + ", ".join(parents))
    if parents:
        files = changes(repo, parents[0], target)
    else:
        raw = git(repo, "ls-tree", "-r", "-z", "--name-only", target)
        files = [{"status": "A", "path": name} for name in raw.split("\0")[:-1]]
    return {"mode": "commit", "base": parents[0] if parents else None,
            "head": target, "changes": files}


def compare(repo, base_ref, head_ref, direct):
    base, head = resolve(repo, base_ref), resolve(repo, head_ref)
    start = base
    if not direct:
        bases = git(repo, "merge-base", "--all", base, head, allow_empty=True).splitlines()
        if len(bases) != 1:
            raise ValueError("No unique merge base. Check history depth and the intended "
                             "comparison. Use --direct only for explicit endpoint comparisons.")
        start = bases[0]
    return {"mode": "direct" if direct else "merge-base", "base": base,
            "comparison_start": start, "head": head, "changes": changes(repo, start, head)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".", help="Local repository directory")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--commit", metavar="REV")
    mode.add_argument("--base", metavar="REV")
    mode.add_argument("--worktree", action="store_true")
    parser.add_argument("--head", metavar="REV", help="Target revision, defaults to HEAD")
    parser.add_argument("--direct", action="store_true", help="Compare endpoints directly")
    args = parser.parse_args()
    if (args.direct or args.head is not None) and args.base is None:
        parser.error("--direct and --head require --base")
    try:
        if args.worktree:
            result = worktree(args.repo)
        elif args.commit is not None:
            result = single_commit(args.repo, args.commit)
        else:
            result = compare(args.repo, args.base, args.head or "HEAD", args.direct)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Review inventory failed: {exc}\n")
    json.dump(result, sys.stdout, ensure_ascii=True, indent=2)
    print()


if __name__ == "__main__":
    main()
