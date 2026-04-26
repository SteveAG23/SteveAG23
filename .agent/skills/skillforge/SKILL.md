---
name: skillforge
version: 2026-04-26
triggers: ["create skill", "new capability", "build skill", "new skill"]
tools: [bash, memory_reflect, git]
---

When the user or agent needs a new capability:
1. Check existing skills in skills/_index.md to avoid duplicates
2. Check memory/semantic/LESSONS.md for related past patterns
3. Create a new folder under skills/ with a SKILL.md following this format:
   - YAML frontmatter (name, version, triggers, tools, preconditions, constraints)
   - Core instructions (what to do, in plain language, including WHY not just WHAT)
   - Self-rewrite hook
4. Add an entry to skills/_index.md and skills/_manifest.jsonl
5. Add supporting scripts/ or references/ if the skill needs them
6. Commit via git and log the decision in memory/semantic/DECISIONS.md

Write destinations and fences, not driving directions.
Good: "verify tests pass before committing"
Bad: "run npm test, grep for 'passed', then git add -A, then git commit -m..."

---
## Self-rewrite hook

After every 5 uses OR on any failure:
1. Read memory/episodic/AGENT_LEARNINGS.jsonl for recent entries tagged with this skill
2. Check if better trigger patterns, constraint structures, or hook designs have emerged
3. If yes: update this SKILL.md and the template it uses conservatively
4. Commit: "skill-update: skillforge, {one-line reason}"
