import json, datetime, os

EPISODIC_PATH = ".agent/memory/episodic/AGENT_LEARNINGS.jsonl"

def reflect(skill_name, action, result, success, reflection="", pain_score=None, importance=5):
    """Write a reflection entry to episodic memory."""
    if pain_score is None:
        pain_score = 2 if success else 7

    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "skill": skill_name,
        "action": action,
        "result": "success" if success else "failure",
        "detail": str(result)[:500],
        "pain_score": pain_score,
        "importance": importance,
        "reflection": reflection or (f"{'Completed' if success else 'Failed'}: {action[:150]}")
    }

    os.makedirs(os.path.dirname(EPISODIC_PATH), exist_ok=True)
    with open(EPISODIC_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")

    return entry


def top_k(k=5):
    """Return the k highest-salience entries from episodic memory."""
    if not os.path.exists(EPISODIC_PATH):
        return []
    entries = [json.loads(l) for l in open(EPISODIC_PATH) if l.strip()]
    return sorted(entries, key=_salience, reverse=True)[:k]


def _salience(entry):
    age_days = (datetime.datetime.now()
                - datetime.datetime.fromisoformat(entry["timestamp"])).days
    pain = entry.get("pain_score", 5)
    importance = entry.get("importance", 5)
    recurrence = entry.get("recurrence_count", 1)
    return (10 - age_days * 0.3) * (pain / 10) * (importance / 10) * min(recurrence, 3)
