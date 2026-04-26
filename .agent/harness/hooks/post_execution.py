import json, datetime

EPISODIC_PATH = ".agent/memory/episodic/AGENT_LEARNINGS.jsonl"

def log_execution(skill_name, action, result, success, reflection=""):
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "skill": skill_name,
        "action": action,
        "result": "success" if success else "failure",
        "detail": str(result)[:500],
        "pain_score": 2 if success else 7,
        "importance": 5,
        "reflection": reflection or (
            f"{'Completed' if success else 'Failed'}: {action[:100]}"
        )
    }
    os.makedirs(os.path.dirname(EPISODIC_PATH), exist_ok=True)
    with open(EPISODIC_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


import os
