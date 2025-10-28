"""Basic structural validator for ABAC condition objects.

This is a lightweight, client-side validator used by the admin UI to
catch malformed condition JSON before persisting. It does NOT replace
runtime validation in the evaluator but helps admins avoid obvious mistakes.
"""
from typing import Tuple, Any


PRIMITIVE_OPS = {"eq", "ne", "gt", "lt", "ge", "le", "in", "one_of", "contains", "between"}
LOGICAL_OPS = {"and", "or", "not"}


def is_valid_condition(cond: Any) -> Tuple[bool, str]:
    """Return (True, '') if condition looks valid, else (False, message).

    Simple rules:
    - None is valid (interpreted as no condition)
    - Condition must be a dict with an 'op' key or be a logical wrapper.
    - Logical ops 'and'/'or' expect 'args': list of conditions.
    - 'not' expects 'arg'
    - Primitive ops expect 'left' and 'right' (or 'value' for unary) depending on op.
    """
    if cond is None:
        return True, ""
    if not isinstance(cond, dict):
        return False, "Condition must be a JSON object (dict)."
    op = cond.get("op")
    if not op:
        return False, "Condition missing 'op' field."
    if op in LOGICAL_OPS:
        if op in ("and", "or"):
            args = cond.get("args")
            if not isinstance(args, list) or not args:
                return False, f"Logical op '{op}' requires a non-empty 'args' list."
            for a in args:
                ok, msg = is_valid_condition(a)
                if not ok:
                    return False, f"Invalid sub-condition in '{op}': {msg}"
            return True, ""
        if op == "not":
            if "arg" not in cond:
                return False, "Logical op 'not' requires an 'arg' field."
            return is_valid_condition(cond.get("arg"))
    if op in PRIMITIVE_OPS:
        # between expects min/max or left/min/max
        if op == "between":
            if "left" not in cond and "value" not in cond:
                return False, "'between' requires 'left' or 'value' field."
            # min/max optional but at least one should exist
            if "min" not in cond and "max" not in cond:
                return False, "'between' requires 'min' or 'max' to be present."
            return True, ""
        # contains expects left (collection) and right (element)
        if op == "contains":
            if "left" not in cond or "right" not in cond:
                return False, "'contains' requires 'left' and 'right'."
            return True, ""
        # others expect left and right usually
        if "left" not in cond and "value" not in cond:
            return False, f"Operator '{op}' requires 'left' (or 'value')."
        if op in ("in", "one_of"):
            if "right" not in cond:
                return False, f"Operator '{op}' requires 'right' to be a list/collection."
        return True, ""
    return False, f"Unknown operator '{op}'."
