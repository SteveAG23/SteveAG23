#!/usr/bin/env bash
set -e

echo "=== Agentic Stack Setup ==="

# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Make scaffold script executable
chmod +x .agent/skills/api-scaffold/scripts/scaffold.sh

# 3. Set up cron for the nightly dream cycle (optional)
echo ""
echo "To enable the nightly dream cycle, add this line to your crontab (crontab -e):"
echo "  0 3 * * * cd $(pwd)/.agent && python memory/auto_dream.py >> memory/dream.log 2>&1"
echo ""

# 4. Verify structure
echo "=== Structure check ==="
find .agent -name "*.md" -o -name "*.py" -o -name "*.json" -o -name "*.jsonl" | sort

echo ""
echo "Done. Set ANTHROPIC_API_KEY and run: python .agent/harness/conductor.py 'your task here'"
