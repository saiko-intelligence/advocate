# Advocate — Launch Posts

Use these when you push the repo live. Timing matters:
- Post Monday morning UK time (catches US Sunday night browsing)
- Post to all platforms within a 2-hour window
- Engage with every comment in the first 24 hours

---

## Reddit — r/ClaudeAI

**Title:** I built a self-improving adversarial review system for Claude Code — it's caught 47 bugs in our production platform before they shipped

**Body:**

We're a 2-person startup running a 20,000+ line FastAPI platform with live paying clients. Claude Code builds most of our features. It's incredibly powerful — and it's also confidently wrong sometimes.

After a bad edit took down our auth system at 2 AM, we built an adversarial review system that catches mistakes before they ship. The twist: it learns from every review and gets smarter over time.

**How it works (4 tiers):**

- **Tier 0**: A self-check injected into CLAUDE.md. Claude pauses and verifies before every code change. Free, catches ~30% of issues.
- **Tier 1**: Hook guards (PreToolUse/PostToolUse) that run on every file operation. Deterministic — Claude can't skip them. Catches syntax errors, .env edits, oversized diffs.
- **Tier 2**: An adversarial reviewer subagent that runs a 5-phase protocol: extract claims, try to disprove them, map the blast radius, assume it already failed (pre-mortem), then score confidence.
- **Tier 3**: A "War Room" for critical changes — three subagents (advocate, contrarian, pre-mortem) debate the change in parallel. If any two disagree, it's flagged.

The key differentiator is **persistent memory**. After each review, the system extracts patterns about YOUR codebase and stores them. Over time, your reviewer doesn't just apply generic best practices — it knows the specific mistakes you tend to make.

After 3 months, our false positive rate dropped from ~22% to ~5% entirely from the learning system.

No extra API keys needed (Claude only). No external dependencies. Works as a plugin or manual install.

GitHub: [link]

Happy to answer questions about how we use it in production.

---

## Reddit — r/programming

**Title:** Self-improving adversarial code review system for AI coding agents — 4-tier protection with persistent memory

**Body:**

AI coding agents (Claude Code, Codex, etc.) are getting better at writing code, but they still confidently break things. We needed a systematic way to catch AI-generated bugs before they ship.

We built an adversarial review system with 4 escalating tiers:

1. Self-check prompts (free, catches ~30%)
2. Deterministic hook guards on file operations
3. A reviewer that runs a 5-phase protocol: extract claims → disprove → blast radius → pre-mortem → score
4. A "War Room" where 3 agents debate critical changes

The interesting part is persistent memory — the reviewer extracts patterns from each review and stores them. It doesn't apply generic best practices; it learns the specific failure patterns of your codebase.

Open source, MIT licensed: [link]

Looking for contributions on language-specific phases (currently Python-focused) and a GitHub Action integration.

---

## Hacker News

**Title:** Show HN: Advocate – Self-improving adversarial review for AI-generated code

**Body:**

After a 2 AM production outage caused by an AI code edit, we built an adversarial review system that catches mistakes before they ship.

4 tiers of protection:

- Self-check prompts in the AI's system prompt
- Deterministic file operation hooks (PreToolUse/PostToolUse)
- A 5-phase adversarial protocol (extract claims, disprove, blast radius, pre-mortem, score)
- A "War Room" where 3 agents debate critical changes

The key innovation is persistent memory — the reviewer extracts patterns about your specific codebase and gets smarter over time. Our false positive rate went from 22% to 5% in 3 months.

Works with Claude Code. No external API keys needed.

https://github.com/saiko-intelligence/advocate

---

## X / Twitter — Thread

**Tweet 1:**
We couldn't afford for AI to break production.

So we built a self-improving adversarial review system for Claude Code.

After 200+ reviews, it's caught 47 bugs before they shipped — including 12 that would have caused downtime.

It's open source now. Here's how it works 🧵

**Tweet 2:**
Tier 0: A self-check injected into CLAUDE.md.

Before every code change, Claude pauses and runs a checklist:
✅ Read the existing file
✅ Handle the error path
✅ Check import dependencies
✅ Verify migration impact

Simple. Catches ~30% of issues. Costs nothing.

**Tweet 3:**
Tier 1: Hook guards.

PreToolUse and PostToolUse hooks that fire on every file operation.

These are DETERMINISTIC — Claude can't skip them.

• Block .env edits
• Auto-lint after every write
• Flag large diffs
• Catch circular imports

**Tweet 4:**
Tier 2: The 5-phase adversarial protocol.

A subagent reviews every significant change:

1. EXTRACT — What claims does this code make?
2. DISPROVE — Try to prove each claim wrong
3. BLAST RADIUS — What else could break?
4. PRE-MORTEM — Assume it failed. What happened?
5. SCORE — 🟢 Ship / 🟡 Review / 🔴 Block

**Tweet 5:**
Tier 3: The War Room.

For critical changes (auth, migrations, payments):

3 agents debate in parallel:
🛡️ Advocate — argues it's correct
⚔️ Contrarian — argues it will fail
💀 Pre-Mortem — assumes it already failed

If any two disagree → flagged for human review.

**Tweet 6:**
The secret sauce: persistent memory.

After every review, the system extracts learnings about YOUR codebase.

Not generic best practices — the specific mistakes YOU make.

After 3 months, our false positive rate dropped from 22% → 5%.

Your Advocate gets smarter every time it runs.

**Tweet 7:**
Open source. MIT licensed. No extra API keys.

Works as a Claude Code plugin or manual install.

We're a 2-person startup running 20,000+ lines with live clients. This is the system that keeps us safe.

GitHub: [link]

⭐ if you're tired of AI breaking production.
