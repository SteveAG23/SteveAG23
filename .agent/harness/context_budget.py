MAX_CONTEXT_TOKENS = 128000
RESERVED_FOR_REASONING = 40000

MODULE_BUDGETS = {
    "personal":  4000,
    "workspace": 3000,
    "lessons":   8000,
    "episodic":  4000,
    "skills":    30000,
    "protocols": 2000,
}

def available_budget():
    return MAX_CONTEXT_TOKENS - RESERVED_FOR_REASONING

def tokens_for(text):
    return len(text) // 4

def fits_in_budget(text, used, module):
    limit = MODULE_BUDGETS.get(module, 8000)
    return tokens_for(text) + used < available_budget() and tokens_for(text) <= limit
