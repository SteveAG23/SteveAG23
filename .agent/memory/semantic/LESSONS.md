# Agent Lessons (auto-distilled)

## General
- check memory before making decisions you have been corrected on before
- update WORKSPACE.md continuously during a task, not just at the end
- log failures immediately with context, not just the error type

## Git workflow
- never force push to main or protected branches under any circumstances
- commit messages should be specific and reference the task
- always run tests before committing

## API design
- validate request bodies before any database operation
- prefer explicit error types over generic 500 responses
- rate limiting should be middleware, not per-route logic

## Testing
- write the failing test before writing the fix
- integration tests that depend on external services need mock fallbacks
- if a test is flaky three times, delete it and rewrite from scratch
