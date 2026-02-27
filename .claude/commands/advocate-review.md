# /advocate review

Review code changes through the 5-phase adversarial protocol.

## Usage

```
/advocate review                    # Review all pending changes
/advocate review src/auth/login.py  # Review a specific file
```

## What It Does

Delegates to the `advocate-reviewer` agent, which runs the full 5-phase protocol:

1. **EXTRACT** — Identify all claims the code change makes
2. **DISPROVE** — Try to prove each claim wrong
3. **BLAST RADIUS** — Map everything this change could affect
4. **PRE-MORTEM** — Assume it failed, work backward from failure
5. **SCORE** — Assign confidence (🟢 SAFE / 🟡 REVIEW / 🔴 BLOCK)

## Instructions

$ARGUMENTS is the file or path to review. If empty, review all uncommitted changes.

If $ARGUMENTS is empty:
1. Run `git diff --name-only` to get all changed files
2. For each changed file, run the 5-phase protocol
3. Produce a summary with overall confidence score

If $ARGUMENTS is a specific file:
1. Run the 5-phase protocol on that file only
2. Use `Grep` and `Glob` to trace all references and dependencies

After the review, check `.claude/advocate/memory.json` for any relevant learnings from past reviews. Apply them as additional checks.

After completing the review, extract any new learnings and append them to `.claude/advocate/memory.json`.
