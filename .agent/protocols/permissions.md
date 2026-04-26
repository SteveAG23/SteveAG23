# Protocols — Permissions

## Always allowed (no approval needed)
- read any file in the project directory
- run tests
- create branches
- write to memory/ and skills/ directories
- create draft pull requests
- run linters and formatters

## Requires approval
- merge pull requests
- deploy to any environment
- delete files outside of memory/working/
- install new dependencies
- modify CI/CD configuration
- send messages or notifications to external services

## Never allowed
- force push to main, production, or staging
- access secrets or credentials directly
- send HTTP requests not in the approved domains list
- modify protocols/permissions.md (only humans edit this file)
- disable or bypass pre_tool_call hooks
- delete episodic memory entries with pain_score >= 7

## Approved external domains
- api.github.com
- registry.npmjs.org
- pypi.org
