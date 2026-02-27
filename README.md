# 🛡️ Advocate

**A self-improving adversarial review system for Claude Code.**

We're a 2-person startup running a 20,000+ line platform with live paying clients. We couldn't afford for AI to break production. So we built an adversarial review system that catches mistakes before they ship — and gets smarter every time it runs.

After 50+ reviews, it started recognizing our specific failure patterns. After 100+, it began catching bugs we didn't even know to look for.

**This is that system, generalized for any codebase.**

---

## The Problem

Claude Code is incredibly powerful. It's also confidently wrong sometimes. A single bad edit to a critical file can take down your production app, corrupt your database, or silently break business logic that you won't notice for weeks.

Existing solutions either:
- Require multiple AI providers (OpenAI + Gemini + Claude) and their API keys
- Are bash scripts that run _after_ the damage is done
- Focus on specs/PRDs, not live code changes
- Don't learn or improve over time

Advocate is different. It's **Claude reviewing Claude** — in real-time, before changes land, using persistent memory that compounds with every review.

---

## How It Works

Advocate operates at **4 tiers of escalating protection**, each catching what the previous tier missed:

### Tier 0 — Self-Check (Zero Cost)

Injected directly into your `CLAUDE.md`. Before every code change, Claude pauses and runs through a checklist:

```
Before writing code, verify:
- [ ] I've read the existing file, not just assumed its contents
- [ ] My change handles the error path, not just the happy path
- [ ] I haven't broken any imports or circular dependencies
- [ ] If I'm touching a database model, I've checked the migration impact
- [ ] I'm not silently swallowing exceptions
```

Sounds simple. Catches ~30% of issues. Costs nothing.

### Tier 1 — Hook Guards (Deterministic)

`PreToolUse` and `PostToolUse` hooks that fire on every file operation. These are **deterministic** — Claude can't skip them, even under context pressure:

- **Pre-write validation**: Block edits to critical files (`.env`, migrations, auth) without explicit confirmation
- **Post-write syntax check**: Automatic lint/typecheck after every edit
- **Diff size guard**: Flag changes over N lines for review
- **Import validator**: Catch circular dependencies before they propagate

### Tier 2 — Adversarial Reviewer (The Core)

A dedicated subagent that reviews every significant change through a **5-phase adversarial protocol**:

```
Phase 1: EXTRACT — What claims does this code change make?
         "This refactor doesn't change behavior"
         "This new endpoint handles all auth cases"
         "This migration is backward-compatible"

Phase 2: DISPROVE — Try to prove each claim wrong
         Actively search for counterexamples, edge cases,
         race conditions, missing error handling

Phase 3: BLAST RADIUS — What else could this break?
         Trace every import, every caller, every downstream
         dependency. Map the full impact zone.

Phase 4: PRE-MORTEM — Assume this ships and fails.
         What's the most likely failure mode?
         What's the worst-case failure mode?
         How would you detect the failure?

Phase 5: SCORE — Confidence assessment
         🟢 SAFE (>90% confidence) — Ship it
         🟡 REVIEW (70-90%) — Human should verify
         🔴 BLOCK (<70%) — Do not ship without changes
```

### Tier 3 — War Room (Critical Changes Only)

For high-risk changes (database migrations, auth logic, payment flows), three parallel subagents debate the change:

| Agent | Role | Goal |
|-------|------|------|
| **Advocate** | Argues the change is correct | Find supporting evidence |
| **Contrarian** | Argues the change will fail | Find every possible flaw |
| **Pre-Mortem** | Assumes it already failed | Work backward from failure |

They produce independent assessments. If any two disagree, the change is flagged for human review.

---

## Quick Start

### 1. Install the Plugin

```bash
# From the Claude Code plugin marketplace
claude plugin marketplace add saiko-intelligence/advocate
claude plugin install advocate

# Or clone manually
git clone https://github.com/saiko-intelligence/advocate.git
cp -r advocate/.claude/* your-project/.claude/
```

### 2. Add Tier 0 to Your CLAUDE.md

Copy the self-check block from [`templates/tier-0-self-check.md`](templates/tier-0-self-check.md) into your project's `CLAUDE.md`.

### 3. Configure Critical Files

Edit `.claude/settings.json` to define which files trigger escalated review:

```json
{
  "advocate": {
    "critical_files": [
      "*.env*",
      "**/migrations/**",
      "**/auth/**",
      "**/models/**"
    ],
    "war_room_triggers": [
      "**/migrations/**",
      "**/auth/**",
      "**/payment*/**"
    ],
    "review_threshold_lines": 50,
    "auto_block_on_red": true
  }
}
```

### 4. Run Your First Review

```bash
# Trigger a manual review of pending changes
/advocate review

# Review a specific file
/advocate review src/auth/login.py

# Run a War Room on a migration
/advocate war-room migrations/0042_add_payment_table.py

# Check what the Advocate has learned
/advocate learnings

# See review history and stats
/advocate stats
```

---

## Persistent Memory — The Compounding Advantage

This is what makes Advocate fundamentally different from other review tools.

After every review, the Advocate extracts and stores **learnings** — patterns it discovered about your specific codebase:

```
LEARNING #47 (confidence: 0.92)
Pattern: When editing routers/*.py, the async session dependency
is often missing from new endpoints. 3 of last 5 router edits
had this issue.
Action: Always verify AsyncSession dependency injection on new endpoints.

LEARNING #63 (confidence: 0.87)
Pattern: Frontend components that reference API endpoints often
hardcode localhost:8001 instead of using the config BASE_URL.
Action: Flag any hardcoded localhost references in frontend files.

LEARNING #81 (confidence: 0.95)
Pattern: Database model changes that add non-nullable columns without
defaults break existing rows. This has happened twice in migrations.
Action: BLOCK any non-nullable column addition without a default value.
```

These learnings persist between sessions in `.claude/advocate/memory.json`. Over time, the Advocate builds a **threat model specific to your codebase** — not generic best practices, but the actual mistakes _you_ make.

---

## Configuration

### Full Settings Reference

```json
{
  "advocate": {
    "critical_files": ["*.env*", "**/migrations/**"],
    "war_room_triggers": ["**/migrations/**", "**/auth/**"],
    "review_threshold_lines": 50,
    "auto_block_on_red": true,
    "learning_enabled": true,
    "learning_confidence_threshold": 0.7,
    "max_learnings": 200,
    "review_model": "sonnet",
    "war_room_model": "opus",
    "quiet_mode": false,
    "skip_patterns": ["*.test.*", "*.spec.*", "docs/**"],
    "custom_phases": []
  }
}
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ADVOCATE_ENABLED` | `true` | Kill switch for all Advocate features |
| `ADVOCATE_TIER` | `2` | Maximum tier to activate (0-3) |
| `ADVOCATE_VERBOSE` | `false` | Show full reasoning in reviews |
| `ADVOCATE_AUTO_FIX` | `false` | Let Advocate suggest fixes, not just flag issues |

---

## Writing Custom Review Phases

The 5-phase protocol is extensible. Add domain-specific phases in your config:

```json
{
  "advocate": {
    "custom_phases": [
      {
        "name": "HIPAA_CHECK",
        "prompt": "Does this change expose, log, or transmit any protected health information (PHI)? Check every variable name, log statement, and API response.",
        "trigger": "src/medical/**",
        "severity": "block"
      },
      {
        "name": "PERF_REGRESSION",
        "prompt": "Could this change cause a performance regression? Check for N+1 queries, missing indexes, unbounded loops, and large payload serialization.",
        "trigger": "src/api/**",
        "severity": "review"
      }
    ]
  }
}
```

---

## Real-World Examples

### Example 1: Catching a Silent Data Corruption

```
📋 ADVOCATE REVIEW — src/models/campaign.py

Phase 1 (EXTRACT):
  Claim: "Adding status field with default 'active'"

Phase 2 (DISPROVE):
  ⚠️ ISSUE: Default is set at Python level (server_default missing).
  Existing rows in PostgreSQL will have NULL, not 'active'.
  Any query filtering WHERE status = 'active' will miss all
  existing campaigns.

Phase 3 (BLAST RADIUS):
  - campaign_router.py L45: list_campaigns() filters by status
  - briefing_agent.py L112: morning briefing queries active campaigns
  - dashboard.py L67: campaign count widget

Phase 4 (PRE-MORTEM):
  Most likely failure: Client logs in, sees 0 active campaigns.
  Worst case: Automated outreach stops for all existing campaigns.
  Detection: Would require client complaint. No monitoring on this.

Phase 5 (SCORE): 🔴 BLOCK (confidence: 0.15)
  MUST add server_default='active' and a data migration for
  existing rows.
```

### Example 2: War Room Catching an Auth Bypass

```
🏛️ WAR ROOM — src/auth/jwt_handler.py

ADVOCATE: The change correctly adds refresh token rotation.
  New tokens invalidate old ones. Looks solid.

CONTRARIAN: What about concurrent requests? If a user has two
  tabs open and both try to refresh simultaneously, the second
  request will use an already-invalidated token. This creates
  a race condition that logs out active users.

PRE-MORTEM: Assuming this shipped and failed — users report
  "random logouts" that are impossible to reproduce because
  they only happen when multiple tabs refresh within the same
  millisecond window. Support tickets increase 3x. Root cause
  takes weeks to identify because it's timing-dependent.

VERDICT: 🟡 REVIEW — Add a grace period (e.g., 30 seconds)
  where the old refresh token remains valid after rotation.
```

---

## Comparison

| Feature | Advocate | adversarial-review | adversarial-spec | claude-octopus |
|---------|----------|--------------------|------------------|----------------|
| Claude-only (no extra API keys) | ✅ | ❌ | ❌ | ❌ |
| Real-time (pre-commit) | ✅ | ❌ (post-hoc) | ❌ (specs only) | ❌ (post-hoc) |
| Persistent memory | ✅ | ❌ | ❌ | ❌ |
| Self-improving | ✅ | ❌ | ❌ | ❌ |
| Hook-based guards | ✅ | ❌ | ❌ | ❌ |
| War Room (multi-agent) | ✅ | ✅ | ✅ | ✅ |
| Plugin install | ✅ | ❌ (bash script) | ✅ | ✅ |
| Works without configuration | ✅ | ❌ | ❌ | ❌ |

---

## Stats From Our Production Usage

We've been running Advocate on a 20,000+ line FastAPI + PostgreSQL platform for 3 months:

| Metric | Value |
|--------|-------|
| Total reviews | 200+ |
| Issues caught before shipping | 47 |
| Critical issues (would have caused downtime) | 12 |
| False positive rate | ~8% |
| Persistent learnings accumulated | 81 |
| Average review time | 12 seconds |
| War Room activations | 23 |

The false positive rate dropped from ~22% in month 1 to ~5% in month 3, entirely from the persistent learning system.

---

## Roadmap

- [ ] **GitHub Action**: Run Advocate on PRs automatically
- [ ] **Team learnings**: Share Advocate memory across team repos
- [ ] **Custom scoring weights**: Adjust phase importance per project
- [ ] **Metrics dashboard**: Track safety score trends over time
- [ ] **VS Code extension**: See Advocate ratings inline
- [ ] **Learning export/import**: Share learnings between similar projects

---

## Philosophy

**We believe AI-generated code needs AI-generated review.** Not as a replacement for human code review, but as a first line of defense that catches the obvious stuff so humans can focus on architecture, design, and business logic.

The adversarial approach — actively trying to break the code, not just verify it — is key. A reviewer that only looks for what's right will miss what's wrong. A reviewer that assumes the code will fail and works backward from failure catches things optimistic review never would.

And the persistent memory means every review makes the next one better. Your Advocate doesn't just review your code — it learns your codebase.

---

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Key areas where we need help:
- **Language-specific phases**: Custom review logic for Python, TypeScript, Rust, Go
- **Framework integrations**: Django, Next.js, Rails-specific patterns
- **Learning algorithms**: Better confidence scoring and pattern extraction
- **Documentation**: More real-world examples and case studies

---

## License

MIT — Use it, modify it, ship it. If it saves your production, consider starring the repo.

---

<p align="center">
  Built with 🛡️ by <a href="https://github.com/saiko-intelligence">Saiko Intelligence</a>
  <br>
  <sub>Born from necessity. A 2-person team protecting a 20,000-line platform with live clients.</sub>
</p>
