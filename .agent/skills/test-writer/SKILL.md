---
name: test-writer
version: 2026-04-26
triggers: ["write tests", "add coverage", "test this", "add tests"]
tools: [bash]
preconditions: []
constraints:
  - write the failing test before writing the fix
  - integration tests that depend on external services need mock fallbacks
  - flaky tests (3+ failures) must be deleted and rewritten from scratch
---

Write tests that prove behavior, not tests that describe implementation.

Good test: "returns 401 when token is expired"
Bad test: "calls validateToken method"

For each test: arrange → act → assert. One assertion per test where possible.
Mock external services at the boundary, not deep in the call stack.

If writing a fix: write the failing test first, confirm it fails, then fix, then confirm green.

---
## Self-rewrite hook

After every 10 test-writing sessions or any test suite regression:
Read recent AGENT_LEARNINGS.jsonl entries. Update this skill if test patterns
that keep failing suggest a flaw in the testing approach.
