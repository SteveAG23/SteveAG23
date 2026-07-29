# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A self-contained "agentic stack" prototype: a Python harness that wraps the Anthropic API with externalized memory, progressively-loaded skills, and permission protocols. Everything lives under `.agent/`; the repo root holds only `setup.sh` and `requirements.txt`. The only dependency is `anthropic`.

`.agent/AGENTS.md` is the operating manual the agent itself is given — read it alongside this file.

## Commands

```bash
./setup.sh                                        # install deps, chmod scaffold script
export ANTHROPIC_API_KEY=...                      # required by the harness
python .agent/harness/conductor.py "your task"    # run the agent (see path caveat below)
cd .agent && python memory/auto_dream.py          # run the nightly memory consolidation manually
```

There is no test suite, linter, or CI configured in this repository.

### Working-directory caveat

Path conventions are inconsistent and will bite you:
- `conductor.py` imports `tools.skill_loader` and `harness.hooks.*` (needs `.agent/` on `sys.path`), but opens files via `.agent/...` paths (needs CWD at repo root). Running it as `python .agent/harness/conductor.py` from the root, as `setup.sh` suggests, only works if `PYTHONPATH` includes `.agent`.
- `auto_dream.py` uses `memory/...` relative paths — it must be run from inside `.agent/` (the cron line in `setup.sh` does `cd .agent` first).
- Everything else (`tools/`, `harness/hooks/`) assumes CWD is the repo root.

Preserve whichever convention a file already uses when editing it, or fix them all together deliberately.

## Architecture

Flow of a single run (`conductor.py`): build context under a token budget → call the API once → log the result to episodic memory.

**Context assembly** (`build_context`) concatenates, in order: personal preferences, current workspace, semantic lessons (truncated to 8k chars), the top-5 episodic entries by salience, trigger-matched skills that fit the budget, and `protocols/permissions.md`. Budget constants live in both `harness/context_budget.py` and `tools/budget_tracker.py` (128k max, 40k reserved for reasoning); tokens are estimated as `len(text) // 4`.

**Memory** (`.agent/memory/`) has four tiers:
- `working/WORKSPACE.md` — current task state; archived by the dream cycle if stale ≥ 2 days
- `episodic/AGENT_LEARNINGS.jsonl` — append-only experience log; entries carry `pain_score`, `importance`, `recurrence_count`
- `semantic/LESSONS.md`, `DECISIONS.md`, `DOMAIN_KNOWLEDGE.md` — distilled knowledge
- `personal/PREFERENCES.md` — style conventions

`memory/auto_dream.py` (the "dream cycle", intended for a 3 AM cron) promotes recurring high-salience episodic entries into `LESSONS.md`, archives low-salience entries older than 90 days to `episodic/snapshots/`, and commits the result.

The **salience formula** — `(10 - age_days*0.3) * (pain/10) * (importance/10) * min(recurrence, 3)` — is duplicated in three places: `harness/conductor.py`, `memory/auto_dream.py`, and `tools/memory_reflect.py`. Change all three together.

**Skills** (`.agent/skills/`) use three-stage progressive loading (`tools/skill_loader.py`): `_manifest.jsonl` is always read → skills whose `triggers` substring-match the user input are selected → their full `SKILL.md` (plus optional `KNOWLEDGE.md`) is loaded if preconditions pass and budget allows. A skill is a directory containing a `SKILL.md` with YAML frontmatter (`name`, `version`, `triggers`, `tools`, `preconditions`, `constraints`), core instructions, and a "Self-rewrite hook" section. **Adding or changing a skill requires updating both `_index.md` (human-readable registry) and `_manifest.jsonl` (machine-read; this is what the loader actually matches against) — they must stay in sync.** The `skillforge/SKILL.md` skill documents the canonical creation process; its guiding style rule is "write destinations and fences, not driving directions."

**Protocols** (`.agent/protocols/`) are the enforcement layer. `harness/hooks/pre_tool_call.py` checks each tool call against `tool_schemas/<tool>.schema.json` (`blocked_targets`, `requires_approval`) and keyword-matches against the "Never allowed" section of `permissions.md`. Hooks in `harness/hooks/` also cover `post_execution.py` (logs every run to episodic memory) and `on_failure.py` (logs failures with high pain score; ≥ 3 failures of one skill in 14 days flags it for rewrite).

## Hard rules from the repo's own protocols

- `protocols/permissions.md` is human-edit-only — do not modify it as an agent change.
- Never force push to `main`, `production`, or `staging`.
- Do not delete episodic memory entries with `pain_score >= 7`.
- Merging PRs, deploying, installing new dependencies, and modifying CI config require human approval.
