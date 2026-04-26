---
name: deploy-checklist
version: 2026-04-26
triggers: ["deploy", "ship", "release", "go live"]
tools: [bash]
preconditions: ["all tests passing"]
constraints:
  - no unresolved TODOs in diff
  - requires human approval for production
  - CI must be green
---

Pre-deployment verification checklist. Do not skip steps.

- [ ] All tests passing (unit + integration)
- [ ] No unresolved TODOs or FIXMEs in the diff
- [ ] Environment variables documented for new config
- [ ] Database migrations are backwards-compatible or have a rollback plan
- [ ] Error handling covers the new code paths
- [ ] Staging deployed and smoke-tested
- [ ] Human approval received for production push

Production deployments require explicit human sign-off. Do not proceed without it.

---
## Self-rewrite hook

After any deployment incident:
Add the failure mode to this checklist. Log to AGENT_LEARNINGS.jsonl with pain_score=9.
