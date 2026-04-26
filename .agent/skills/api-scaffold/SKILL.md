---
name: api-scaffold
version: 2026-04-26
triggers: ["new endpoint", "scaffold api", "build route", "add api"]
tools: [bash]
preconditions: []
constraints: []
---

Build APIs that look like well-built ones: typed request bodies, explicit error types,
rate limiting at the middleware layer, validation before any database operation.

Check memory/personal/PREFERENCES.md for project-specific stack and conventions.
Check memory/semantic/DOMAIN_KNOWLEDGE.md for existing patterns in this codebase.

A well-built endpoint:
- validates input at the boundary before touching anything else
- returns typed errors (not raw 500s) with actionable messages
- is covered by at least one integration test
- respects existing auth middleware — it doesn't reimplement it

Run scripts/scaffold.sh <name> <method> <path> to generate the boilerplate.

---
## Self-rewrite hook

After every 5 scaffolds or any failure:
1. Read recent entries in AGENT_LEARNINGS.jsonl tagged "api-scaffold"
2. Check if scaffold.sh output matches current project conventions
3. Update this SKILL.md if conventions have drifted
