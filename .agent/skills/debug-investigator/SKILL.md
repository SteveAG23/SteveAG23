---
name: debug-investigator
version: 2026-04-26
triggers: ["debug", "why is this failing", "investigate", "not working"]
tools: [bash]
preconditions: []
constraints: []
---

Systematic debugging: reproduce → isolate → hypothesize → verify.

1. Reproduce: get a minimal, reliable reproduction. If you can't reproduce it, you can't fix it.
2. Isolate: narrow the failing scope. Binary search the call stack if needed.
3. Hypothesize: form one specific hypothesis about the root cause before touching code.
4. Verify: prove the hypothesis is correct before writing the fix.

Check memory/semantic/LESSONS.md for previously seen failure patterns before starting.
Log the root cause and fix to episodic memory after resolution — future bugs may be the same.

Don't fix symptoms. Find the invariant that was violated and restore it.

---
## Self-rewrite hook

After any investigation that took more than 1 hour:
Log what slowed it down to AGENT_LEARNINGS.jsonl.
If the same class of bug appears twice, add a pattern to memory/semantic/LESSONS.md.
