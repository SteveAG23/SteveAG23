MAX_CONTEXT_TOKENS = 128000
RESERVED_FOR_REASONING = 40000

_used = 0
_log = []


def reset():
    global _used, _log
    _used = 0
    _log = []


def allocate(label, text):
    global _used
    tokens = len(text) // 4
    available = MAX_CONTEXT_TOKENS - RESERVED_FOR_REASONING
    if _used + tokens > available:
        return False
    _used += tokens
    _log.append({"label": label, "tokens": tokens, "cumulative": _used})
    return True


def remaining():
    return (MAX_CONTEXT_TOKENS - RESERVED_FOR_REASONING) - _used


def report():
    return {
        "used": _used,
        "remaining": remaining(),
        "available": MAX_CONTEXT_TOKENS - RESERVED_FOR_REASONING,
        "breakdown": _log
    }
