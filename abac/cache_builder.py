"""Pure-Python helpers to build ABAC caches from resource files.

This module purposefully does NOT import Streamlit or other UI code so it
can be used from a Flask context or CLI without pulling UI dependencies.
"""
from typing import Any, Dict, List, Tuple
import os
from utils import load_json


def normalize_api_routes(api_routes_data: dict) -> dict:
    """Return a mapping of permission_key -> list of route objects.

    Accepts both legacy shape (permission_key -> path string) and
    new shape where permission_key -> [ {path, method, match, condition}, ... ]
    and also the project-list shape {"api-routes": [{"project":..., "routes": {...}}]}
    """
    if not api_routes_data:
        return {}
    # project-list shape
    if isinstance(api_routes_data, dict) and "api-routes" in api_routes_data:
        out: Dict[str, List[dict]] = {}
        for proj in api_routes_data.get("api-routes", []):
            routes = proj.get("routes", {})
            for k, v in routes.items():
                if isinstance(v, list):
                    out.setdefault(k, []).extend(v)
                elif isinstance(v, dict):
                    out.setdefault(k, []).append(v)
                else:
                    out.setdefault(k, []).append({"path": str(v), "method": None, "match": "exact", "condition": None})
        return out
    # flat map shape
    out: Dict[str, List[dict]] = {}
    for k, v in api_routes_data.items():
        if isinstance(v, list):
            out.setdefault(k, []).extend(v)
        elif isinstance(v, dict):
            out.setdefault(k, []).append(v)
        else:
            out.setdefault(k, []).append({"path": str(v), "method": None, "match": "exact", "condition": None})
    return out


def build_abac_caches(api_routes_file: str, role_mapping_file: str, api_permission_groups_file: str) -> Tuple[Dict[str, List[dict]], Dict[str, set]]:
    """Build API_PERMISSIONS and ROLE_PERMISSIONS_CACHE from resource files.

    Returns two dicts: (api_permissions_map, role_permissions_map)
    - api_permissions_map: perm_key -> [route_obj,...]
    - role_permissions_map: role_name -> set(permission_keys)
    """
    # load api routes (keep project-list shape support)
    raw = load_json(api_routes_file, {}) if api_routes_file else {}
    api_routes = normalize_api_routes(raw)

    # api_permissions_map is simply api_routes normalized
    api_permissions_map: Dict[str, List[dict]] = {}
    for k, v in api_routes.items():
        items = v if isinstance(v, list) else [v]
        api_permissions_map[k] = []
        for it in items:
            # ensure route object shape
            if isinstance(it, dict):
                api_permissions_map[k].append({
                    "path": it.get("path"),
                    "method": it.get("method"),
                    "match": it.get("match", "exact"),
                    "condition": it.get("condition") if "condition" in it else None
                })
            else:
                api_permissions_map[k].append({"path": str(it), "method": None, "match": "exact", "condition": None})

    # build roles mapping
    role_mappings = load_json(role_mapping_file, {}) if role_mapping_file else {}
    role_permissions_map: Dict[str, set] = {}
    for mapping in role_mappings.get("mappings", []):
        role = mapping.get("role")
        perms = set()
        for api_group in mapping.get("api_permission_groups", []):
            groups = load_json(api_permission_groups_file, {}) if api_permission_groups_file else {}
            for pkey in groups.get(api_group, []) if isinstance(groups, dict) else []:
                perms.add(pkey)
        role_permissions_map[role] = perms

    return api_permissions_map, role_permissions_map
