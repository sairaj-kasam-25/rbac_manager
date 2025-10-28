"""Safe evaluator for structured ABAC conditions."""
from typing import Any


def _resolve_path(context: dict, path: Any):
    """Resolve a dotted or list path against the context dict. Return literal values unchanged."""
    if path is None:
        return None
    if isinstance(path, (list, tuple)):
        parts = list(path)
    elif isinstance(path, str):
        # dotted or single key
        parts = path.split(".") if "." in path else [path]
    else:
        # literal
        return path
    cur = context
    for p in parts:
        if isinstance(cur, dict) and p in cur:
            cur = cur[p]
        else:
            return None
    return cur


def evaluate(cond: dict, context: dict) -> bool:
    """Evaluate condition against context. Returns True/False; False on error/unknown.

    cond: structured dict e.g. {"op":"eq","left":["user","id"],"right":["resource","created_by"]}
    """
    if cond is None:
        return True
    if not isinstance(cond, dict):
        return False
    op = cond.get("op")
    try:
        if op == "and":
            return all(evaluate(a, context) for a in cond.get("args", []))
        if op == "or":
            return any(evaluate(a, context) for a in cond.get("args", []))
        if op == "not":
            return not evaluate(cond.get("arg"), context)

        # resolve operands
        left = None
        right = None
        if "left" in cond:
            left = _resolve_path(context, cond["left"])
        if "right" in cond:
            right = _resolve_path(context, cond["right"])
            if right is None:
                right = cond.get("right")
        if "value" in cond and left is None:
            left = _resolve_path(context, cond.get("value"))

        if op == "eq":
            return left == right
        if op == "ne":
            return left != right
        if op in ("gt", "lt", "ge", "le"):
            if left is None or right is None:
                return False
            try:
                if op == "gt":
                    return left > right
                if op == "lt":
                    return left < right
                if op == "ge":
                    return left >= right
                return left <= right
            except Exception:
                return False
        if op in ("in", "one_of"):
            if right is None:
                return False
            return left in right if isinstance(right, (list, tuple, set)) else False
        if op == "contains":
            if left is None:
                return False
            return cond.get("right") in left if isinstance(left, (list, tuple, set)) else False
        if op == "between":
            val = left
            if val is None:
                return False
            minv = cond.get("min")
            maxv = cond.get("max")
            try:
                return (minv is None or val >= minv) and (maxv is None or val <= maxv)
            except Exception:
                return False
    except Exception:
        return False
    return False
