# /advocate war-room

Activate the War Room — three parallel agents debate a critical code change.

## Usage

```
/advocate war-room src/auth/jwt_handler.py
/advocate war-room migrations/0042_add_payment.py
```

## What It Does

Spawns three subagents with opposing mandates:

| Agent | File | Role |
|-------|------|------|
| `advocate-reviewer` | `.claude/agents/advocate-reviewer.md` | Runs the full 5-phase protocol. Tries to be thorough and fair. |
| `advocate-contrarian` | `.claude/agents/advocate-contrarian.md` | Argues AGAINST the change. Finds every flaw. |
| `advocate-premortem` | `.claude/agents/advocate-premortem.md` | Assumes it already failed. Writes the incident report. |

## Instructions

1. Read the file specified in $ARGUMENTS
2. Spawn the three subagents in parallel (use `Task` agents)
3. Collect all three assessments
4. Produce a synthesis:

```
WAR ROOM VERDICT — [filename]

ADVOCATE says: [1-2 sentence summary]
CONTRARIAN says: [1-2 sentence summary]  
PRE-MORTEM says: [1-2 sentence summary]

AGREEMENT: [What all three agree on]
DISAGREEMENT: [Where they diverge]

VERDICT: [🟢 SAFE / 🟡 REVIEW / 🔴 BLOCK]
Confidence: [Percentage]
Reasoning: [Why this verdict, based on the debate]

REQUIRED ACTIONS BEFORE SHIPPING:
1. [Specific action]
2. [Specific action]
```

5. If any two agents disagree with the third, the change is automatically 🟡 REVIEW or below.
6. Extract learnings and append to `.claude/advocate/memory.json`.

## When to Use

Use the War Room for changes that touch:
- Database migrations
- Authentication/authorization logic
- Payment or billing code
- Core business logic
- Infrastructure configuration
- Any file in your `war_room_triggers` config
