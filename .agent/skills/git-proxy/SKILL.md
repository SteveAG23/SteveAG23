---
name: git-proxy
version: 2026-04-26
triggers: ["commit", "push", "branch", "merge", "rebase", "git"]
tools: [bash]
preconditions: ["git repo initialized"]
constraints:
  - never force push to main, production, or staging
  - always run tests before push
  - commit messages must be descriptive
---

All git operations go through this skill to enforce safety constraints.

Before any push: run the test suite. If tests fail, do not push.
Before any merge to main: verify CI passes and at least one review exists.
Force push: blocked to main/production/staging. Allowed only on feature branches with explicit user confirmation.

Good commit message: "fix: prevent race condition in token refresh when concurrent requests arrive"
Bad commit message: "fix bug", "update", "changes"

Check memory/semantic/LESSONS.md for project-specific git conventions before acting.

---
## Self-rewrite hook

After any git operation failure or blocked action:
1. Read recent AGENT_LEARNINGS.jsonl entries tagged "git-proxy"
2. Update KNOWLEDGE.md with new constraint patterns found
3. If a constraint violation happened, escalate to memory/semantic/LESSONS.md
4. Commit: "skill-update: git-proxy, {one-line reason}"
