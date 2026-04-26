---
name: memory-manager
version: 2026-04-26
triggers: ["remember", "reflect", "distill", "what did I learn", "update memory"]
tools: [memory_reflect, bash, git]
preconditions: ["memory/episodic/AGENT_LEARNINGS.jsonl exists"]
constraints:
  - do not delete high-salience entries
  - do not merge personal preferences into semantic lessons
---

After every major task or failure, log what happened to episodic memory.
Before important decisions, read top entries from memory/semantic/LESSONS.md
and memory/semantic/DECISIONS.md.

When context is getting full or on explicit "reflect" trigger:
1. Pull the 5 highest-salience entries from AGENT_LEARNINGS.jsonl
2. Check if any patterns recur. If so, promote to semantic/LESSONS.md
3. Check if any SKILL.md files should be updated based on new patterns
4. Archive resolved working context to episodic/snapshots/
5. Snapshot via git

When memory/semantic/LESSONS.md exceeds 200 lines, trigger auto_dream.py.

Salience formula: (10 - age_days * 0.3) * (pain/10) * (importance/10) * min(recurrence, 3)
High pain + high importance + recency = surfaces first.

---
## Self-rewrite hook

Every 10 reflections or on any repeated mistake:
If the same mistake appears 3+ times in recent memory, this skill's distillation
or salience scoring needs adjustment. Propose edits and log the diff in DECISIONS.md.
