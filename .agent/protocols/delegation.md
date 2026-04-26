# Protocols — Delegation

Rules for handing off to sub-agents or spawning parallel work.

## When to delegate
- Tasks that can be fully parallelized with no shared mutable state
- Long-running research that doesn't need the main context window
- Isolated code generation in a separate module

## When NOT to delegate
- Tasks that require reading from or writing to memory/ (keep in main agent)
- Tasks that require a sequence of decisions (context would be lost)
- Anything that touches protocols/ or permissions (always main agent)

## Handoff format
When delegating, pass:
1. The specific goal (not the full conversation)
2. Relevant memory extracts (not the raw files)
3. Applicable constraints from permissions.md
4. Where to write results back

## Sub-agent constraints
Sub-agents inherit all constraints from permissions.md.
Sub-agents may not modify memory/ directly — they return results to the main agent,
which decides what to persist.
