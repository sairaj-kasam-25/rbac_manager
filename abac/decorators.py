"""Flask decorators for ABAC enforcement using structured conditions."""
from functools import wraps
import re
from flask import request, abort, current_app
from abac.condition_evaluator import evaluate as evaluate_condition
import datetime


def _route_matches(req_path, req_method, cfg):
    m = cfg.get("method")
    if m and req_method and m.upper() != req_method.upper():
        return False
    match_type = cfg.get("match", "exact")
    pattern = cfg.get("path", "") or ""
    rp = (req_path or "").rstrip('/') or '/'
    p = ('/' + pattern.lstrip('/')).rstrip('/')
    if match_type == "exact":
        return rp == p
    if match_type == "prefix":
        return rp.startswith(p)
    if match_type == "regex":
        try:
            return bool(re.match(pattern, req_path or ""))
        except re.error:
            return False
    return False


def _build_context():
    user = getattr(request, "user_claims", {}) or {}
    resource = getattr(request, "resource_meta", {}) or {}
    now = datetime.datetime.utcnow()
    return {
        "user": user,
        "resource": resource,
        "time": {"now": now.isoformat(), "hour": now.hour},
        "context": getattr(request, "context_values", {}) or {}
    }


def requires_permission(perm_key):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            api_perms = current_app.config.get("API_PERMISSIONS", {})
            role_perms_cache = current_app.config.get("ROLE_PERMISSIONS_CACHE", {})
            # extract roles from user_claims or header
            roles = []
            uc = getattr(request, "user_claims", None)
            if uc and isinstance(uc, dict):
                r = uc.get("role")
                if r:
                    roles = [x.strip() for x in str(r).split(",") if x.strip()]
            if not roles:
                hdr = request.headers.get("X-Role-Id")
                if hdr:
                    roles = [x.strip() for x in hdr.split(",") if x.strip()]
            if not roles:
                abort(401)
            # quick membership
            allowed_by_role = any(perm_key in role_perms_cache.get(r, set()) for r in roles)
            if not allowed_by_role:
                abort(403)
            allowed_cfgs = api_perms.get(perm_key, [])
            if not allowed_cfgs:
                abort(403)
            ctx = _build_context()
            for cfg in allowed_cfgs:
                if _route_matches(request.path, request.method, cfg):
                    cond = cfg.get("condition")
                    if cond is None or evaluate_condition(cond, ctx):
                        return f(*args, **kwargs)
            abort(403)
        return wrapper
    return decorator
