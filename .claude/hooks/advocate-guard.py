#!/usr/bin/env python3
"""
Advocate — Tier 1 Hook Guards

PreToolUse and PostToolUse hooks for Claude Code that provide
deterministic protection against common mistakes.

Installation:
    Copy this file to your project and reference it in .claude/settings.json:

    {
      "hooks": {
        "PreToolUse": [{
          "matcher": "Write|Edit|MultiEdit",
          "hooks": [{
            "type": "command",
            "command": "python3 .claude/hooks/advocate-guard.py pre $FILE_PATH"
          }]
        }],
        "PostToolUse": [{
          "matcher": "Write|Edit|MultiEdit",
          "hooks": [{
            "type": "command",
            "command": "python3 .claude/hooks/advocate-guard.py post $FILE_PATH"
          }]
        }]
      }
    }
"""

import sys
import os
import json
import subprocess
from pathlib import Path


def load_config():
    """Load advocate configuration."""
    config_path = Path(".claude/advocate.json")
    defaults = {
        "critical_files": [
            "*.env*",
            "**/migrations/**",
            "**/auth/**",
        ],
        "war_room_triggers": [
            "**/migrations/**",
        ],
        "review_threshold_lines": 50,
        "blocked_patterns": [
            "server_default",  # Warn if missing on new columns
        ],
    }

    if config_path.exists():
        with open(config_path) as f:
            user_config = json.load(f)
            defaults.update(user_config)

    return defaults


def matches_pattern(filepath, patterns):
    """Check if a filepath matches any of the given glob patterns."""
    from fnmatch import fnmatch
    return any(fnmatch(filepath, p) for p in patterns)


def pre_hook(filepath):
    """Run before a file write/edit."""
    config = load_config()

    # Check 1: Critical file warning
    if matches_pattern(filepath, config["critical_files"]):
        print(f"⚠️  ADVOCATE: Editing critical file: {filepath}")
        print(f"   This file is in your critical_files list.")
        print(f"   Proceed with extra caution.")
        # We don't block — just warn. Hooks should inform, not obstruct.

    # Check 2: .env file protection
    if ".env" in filepath and not filepath.endswith(".example"):
        print(f"🔴 ADVOCATE: Attempting to edit .env file: {filepath}")
        print(f"   .env files should not be edited by AI agents.")
        print(f"   If this is intentional, add '.env*' to skip_patterns.")
        sys.exit(1)  # Block the edit

    return 0


def post_hook(filepath):
    """Run after a file write/edit."""
    config = load_config()

    if not os.path.exists(filepath):
        return 0

    # Check 1: Syntax validation (Python)
    if filepath.endswith(".py"):
        result = subprocess.run(
            ["python3", "-c", f"import ast; ast.parse(open('{filepath}').read())"],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print(f"🔴 ADVOCATE: Syntax error in {filepath}")
            print(f"   {result.stderr.strip()}")
            sys.exit(1)

    # Check 2: Syntax validation (JSON)
    if filepath.endswith(".json"):
        try:
            with open(filepath) as f:
                json.load(f)
        except json.JSONDecodeError as e:
            print(f"🔴 ADVOCATE: Invalid JSON in {filepath}")
            print(f"   {e}")
            sys.exit(1)

    # Check 3: Diff size warning
    result = subprocess.run(
        ["git", "diff", "--stat", filepath],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        # Parse lines changed from git diff --stat
        output = result.stdout.strip()
        if output:
            try:
                # Format: "file | N +++---"
                parts = output.split("|")
                if len(parts) >= 2:
                    changes = parts[-1].strip().split()[0]
                    if changes.isdigit() and int(changes) > config["review_threshold_lines"]:
                        print(f"⚠️  ADVOCATE: Large change ({changes} lines) in {filepath}")
                        print(f"   Consider running /advocate review {filepath}")
            except (IndexError, ValueError):
                pass

    # Check 4: Common mistakes (Python)
    if filepath.endswith(".py"):
        with open(filepath) as f:
            content = f.read()

        warnings = []

        # Bare except
        if "except:" in content and "except:  # noqa" not in content:
            warnings.append("Bare 'except:' clause found — catches SystemExit and KeyboardInterrupt")

        # Hardcoded secrets patterns
        secret_patterns = ["password=", "api_key=", "secret=", "token="]
        for pattern in secret_patterns:
            if pattern in content.lower() and "os.environ" not in content and "getenv" not in content:
                line_nums = [
                    i + 1 for i, line in enumerate(content.split("\n"))
                    if pattern in line.lower()
                    and not line.strip().startswith("#")
                    and not line.strip().startswith("//")
                    and "environ" not in line
                    and "getenv" not in line
                ]
                if line_nums:
                    warnings.append(
                        f"Possible hardcoded secret ({pattern}) on line(s): {line_nums}"
                    )

        # Missing async
        if "async def " in content and "await " not in content:
            warnings.append("Async function(s) found but no 'await' statements — possible sync/async mismatch")

        for w in warnings:
            print(f"⚠️  ADVOCATE: {w}")

    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: advocate-guard.py <pre|post> <filepath>")
        sys.exit(1)

    mode = sys.argv[1]
    filepath = sys.argv[2]

    if mode == "pre":
        sys.exit(pre_hook(filepath))
    elif mode == "post":
        sys.exit(post_hook(filepath))
    else:
        print(f"Unknown mode: {mode}")
        sys.exit(1)
