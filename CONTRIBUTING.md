# Contributing to Advocate

Thanks for wanting to make AI-generated code safer. Here's how to help.

## Quick Contributions

**Add a custom review phase** for your framework or language:
- Create a JSON snippet for `custom_phases` in the config
- Include a real example of the bug it catches
- Submit a PR to `examples/custom-phases/`

**Share your learnings**:
- After running Advocate on your codebase, export interesting learnings
- Anonymize any proprietary code references
- Submit to `examples/learnings/` — helps others bootstrap their Advocate

**Improve the hook guard**:
- Add syntax validation for more languages (TypeScript, Rust, Go)
- Add more common mistake patterns
- Keep it fast — hooks run on every file operation

## Bigger Contributions

**Language-specific agents**: Create reviewer variants that understand framework-specific patterns (Django ORM, Next.js SSR, Rust lifetimes).

**GitHub Action**: Wrap the review protocol in a GitHub Action that runs on PRs.

**Metrics dashboard**: Build a simple HTML page that visualizes review history from `memory.json`.

## Rules

1. Keep it framework-agnostic at the core. Framework-specific stuff goes in `examples/`.
2. No external dependencies in the hook guard (it runs on every file operation — speed matters).
3. Agents should be opinionated and specific, not vague and balanced.
4. Test with real code changes, not synthetic examples.

## Structure

```
.claude/
├── agents/           # Subagent definitions
│   ├── advocate-reviewer.md
│   ├── advocate-contrarian.md
│   └── advocate-premortem.md
├── commands/         # Slash commands
│   ├── advocate-review.md
│   ├── advocate-war-room.md
│   ├── advocate-learnings.md
│   └── advocate-stats.md
├── hooks/            # Deterministic guards
│   └── advocate-guard.py
├── advocate/         # Runtime data
│   └── memory.json
└── advocate.json     # Configuration

templates/            # Starter templates
examples/             # Real-world examples and custom phases
docs/                 # Detailed documentation
```

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
