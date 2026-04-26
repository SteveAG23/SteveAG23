import json, os

def check_tool_call(tool_name, operation, args):
    schema_path = f".agent/protocols/tool_schemas/{tool_name}.schema.json"
    if os.path.exists(schema_path):
        schema = json.load(open(schema_path))
        op_schema = schema.get("operations", {}).get(operation, {})

        blocked = op_schema.get("blocked_targets", [])
        target = args.get("branch") or args.get("target") or ""
        if target in blocked:
            return False, f"BLOCKED: {operation} to {target} is permanently forbidden"

        if op_schema.get("requires_approval", False):
            return "approval_needed", f"{operation} requires human approval"

    perms_path = ".agent/protocols/permissions.md"
    if os.path.exists(perms_path):
        perms = open(perms_path).read()
        if "## Never allowed" in perms:
            never_section = perms.split("## Never allowed")[1].split("##")[0]
            action_desc = f"{tool_name} {operation} {json.dumps(args)}".lower()
            for line in never_section.strip().split("\n"):
                if line.startswith("- "):
                    rule = line[2:].lower()
                    keywords = [w for w in rule.split() if len(w) > 3]
                    if sum(1 for k in keywords if k in action_desc) >= 2:
                        return False, f"BLOCKED by permission rule: {line[2:]}"

    return True, "allowed"
