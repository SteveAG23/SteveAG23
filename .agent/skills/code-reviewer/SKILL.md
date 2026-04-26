---
name: code-reviewer
version: 2026-04-26
triggers: ["review", "check this", "before I merge", "look at this"]
tools: [bash]
preconditions: []
constraints: []
---

Review against: correctness, security, conventions, test coverage, past lessons.

Before reviewing: read memory/semantic/LESSONS.md for project-specific patterns to check.

What to flag:
- correctness bugs (off-by-one, null handling, race conditions)
- security issues (injection, auth bypass, secrets in code)
- missing test coverage for new logic
- violations of patterns in LESSONS.md or DECISIONS.md
- scope creep (changes unrelated to the stated goal)

What not to flag:
- style that matches the surrounding code (consistency > perfection)
- hypothetical future problems with no current evidence

Output format: one line per issue, severity (critical/major/minor), specific location.

---
## Self-rewrite hook

After every 10 reviews:
Check if the same issue types keep slipping through. If so, add them to the checklist above.
