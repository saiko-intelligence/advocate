# Advocate — Tier 0 Self-Check

Add this block to your project's `CLAUDE.md` to activate Tier 0 protection.

---

## Before Every Code Change

Before writing or editing any file, pause and verify:

- [ ] I have **read the existing file** in full, not assumed its contents
- [ ] My change handles the **error path**, not just the happy path
- [ ] I haven't broken any **imports or circular dependencies**
- [ ] If touching a database model, I've checked the **migration impact**
- [ ] I'm not silently **swallowing exceptions** (bare `except:` or `catch {}`)
- [ ] I've verified the **types match** across function boundaries
- [ ] If modifying an API endpoint, the **response schema** still matches what callers expect
- [ ] I haven't introduced a **security regression** (exposed secrets, removed auth checks, logged PII)
- [ ] If the file has tests, my change **doesn't break them** (or I've updated them)
- [ ] I've considered **concurrent access** — could two users hitting this code simultaneously cause issues?

If any check fails, stop and fix it before proceeding.

## After Every Code Change

After writing or editing any file, verify:

- [ ] The file still **parses correctly** (no syntax errors)
- [ ] All **imports resolve** (no missing modules)
- [ ] The change is **minimal** — I haven't touched lines unrelated to my task
- [ ] I can explain **why every changed line is necessary**

## Critical File Protocol

These files require extra caution. Before editing, state your intention and wait for confirmation:

```
# Add your critical files here
*.env*
**/migrations/**
**/auth/**
docker-compose*.yml
**/models/*.py
```

---

## Customization

Adapt this checklist to your stack:

**For React/Next.js projects**, add:
- [ ] I haven't broken the component tree (parent/child prop contracts)
- [ ] State management changes don't cause unnecessary re-renders
- [ ] Server/client component boundaries are respected

**For Django projects**, add:
- [ ] Model changes include migrations
- [ ] QuerySets are not evaluated in templates (N+1)
- [ ] Permissions are checked on new views

**For Go projects**, add:
- [ ] Error returns are checked, not discarded
- [ ] Goroutines have proper cancellation via context
- [ ] No data races (check with `-race` flag)
