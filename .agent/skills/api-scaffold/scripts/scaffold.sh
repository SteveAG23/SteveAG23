#!/usr/bin/env bash
# Usage: ./scaffold.sh <endpoint_name> <method> <path>
# Example: ./scaffold.sh create_user POST /users

NAME=${1:?endpoint name required}
METHOD=${2:-GET}
ROUTE=${3:-/}

echo "Scaffolding endpoint: $METHOD $ROUTE ($NAME)"
echo "Remember: validate input first, explicit error types, test coverage required."
