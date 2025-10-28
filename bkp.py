import json
from data_layer import DataLayer

# Minimal helpers copied so the backups are self-contained
def _load_api_routes_file(api_routes_file):
    data = json.load(open(api_routes_file))
    if isinstance(data, dict) and 'api-routes' in data:
        combined = {}
        for proj in data.get('api-routes', []):
            r = proj.get('routes', {}) or {}
            for k, v in r.items():
                combined[k] = v
        return combined
    if isinstance(data, dict) and 'routes' in data:
        return data.get('routes', {})
    return data


def _normalize_route_item(item):
    if item is None:
        return None
    if isinstance(item, str):
        return {"path": item, "method": None, "match": "exact", "condition": None}
    if isinstance(item, dict):
        return {
            "path": item.get("path") or item.get("route"),
            "method": item.get("method"),
            "match": item.get("match", "exact"),
            "condition": item.get("condition") if "condition" in item else None
        }
    if isinstance(item, list):
        return _normalize_route_item(item[0]) if item else None
    return None


data_layer = DataLayer()


def get_ui_pages_for_role_bkp(role_name, source="json", role_mapping_file=None, ui_permission_groups_file=None, ui_views_permission_groups_file=None, ui_views_file=None, ui_routes_file=None):
    """Backup: original implementation of get_ui_pages_for_role."""
    role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
    ui_permission_groups = data_layer.get_ui_permission_groups(source, ui_permission_groups_file)
    ui_views_permission_groups = data_layer.load_json(ui_views_permission_groups_file) if source == "json" else {}
    ui_views = data_layer.load_json(ui_views_file) if source == "json" else {}
    ui_routes = data_layer.get_ui_routes(source, ui_routes_file)

    ui_pages_for_role = []
    for ui_group in role_mapping.get("ui_view_permission_groups", []):
        for view_permission in ui_views_permission_groups.get("view_permission_groups", []):
            permission_groups = view_permission.get("permission_group", [])
            if isinstance(permission_groups, str):
                permission_groups = permission_groups.split(",")
            if ui_group in permission_groups:
                view_name = view_permission.get("view_name")
                for view in ui_views.get("views", []):
                    if view.get("view_name") == view_name:
                        detailed_permission_groups = []
                        for group in permission_groups:
                            if group in ui_permission_groups:
                                pages = []
                                for page in ui_permission_groups[group].get("pages", []):
                                    page_name = page.get("page_name")
                                    route_def = next((r for r in ui_routes.get("pages", []) if r.get("page_name") == page_name), None)
                                    sections_out = []
                                    for sec in page.get("sections", []):
                                        sec_name = sec.get("section_name")
                                        actions_out = []
                                        route_sec = None
                                        if route_def:
                                            route_sec = next((s for s in route_def.get("sections", []) if s.get("section_name") == sec_name), None)
                                        for act in sec.get("actions", []):
                                            if isinstance(act, dict):
                                                actions_out.append(act)
                                            else:
                                                found_obj = None
                                                if route_sec:
                                                    for aobj in route_sec.get("actions", []):
                                                        if isinstance(aobj, dict) and aobj.get("name") == act:
                                                            found_obj = aobj
                                                            break
                                                if found_obj:
                                                    actions_out.append(found_obj)
                                                else:
                                                    actions_out.append({"name": act, "condition": None})
                                        sections_out.append({"section_name": sec_name, "actions": actions_out})
                                    pages.append({
                                        "page_name": page_name,
                                        "route_name": route_def.get("route_name") if route_def else None,
                                        "display_name": route_def.get("display_name") if route_def else None,
                                        "sections": sections_out
                                    })
                                detailed_permission_groups.append({"permission_group_name": group, "pages": pages})
                        ui_pages_for_role.append({"view_name": view_name, "display_name": view.get("displayname"), "permission_groups": detailed_permission_groups})

    return ui_pages_for_role


def get_api_routes_for_roles_bkp(roles, source="json", role_mapping_file=None, api_permission_groups_file=None, api_routes_file=None):
    """Backup: original implementation of get_api_routes_for_roles."""
    consolidated_map = {}

    for role_name in roles:
        role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
        api_permission_groups = data_layer.get_api_permission_groups(source, api_permission_groups_file)
        api_routes = _load_api_routes_file(api_routes_file)

        for api_group in role_mapping.get("api_permission_groups", []):
            for route_key in api_permission_groups.get(api_group, []):
                if route_key in api_routes:
                    raw = api_routes[route_key]
                    items = raw if isinstance(raw, list) else [raw]
                    for it in items:
                        norm = _normalize_route_item(it)
                        if norm:
                            sig = (norm['path'], norm.get('method'), norm.get('match'))
                            rec = consolidated_map.setdefault(sig, {"conds": [], "permission_keys": set(), "roles": set()})
                            rec["conds"].append(norm.get('condition'))
                            rec["permission_keys"].add(route_key)
                            rec["roles"].add(role_name)

    result = []
    for sig in sorted(consolidated_map):
        path, method, match = sig
        rec = consolidated_map[sig]
        conds = [c for c in rec["conds"] if c is not None]
        if not conds:
            merged_cond = None
        elif len(conds) == 1:
            merged_cond = conds[0]
        else:
            merged_cond = {"or": conds}
        result.append({
            "path": path,
            "method": method,
            "match": match,
            "condition": merged_cond,
            "permission_keys": sorted(list(rec["permission_keys"])),
            "roles": sorted(list(rec["roles"]))
        })
    return result


def get_ui_pages_for_roles_bkp(roles, source="json", role_mapping_file=None, ui_permission_groups_file=None, ui_views_permission_groups_file=None, ui_views_file=None, ui_routes_file=None):
    """Backup: original implementation of get_ui_pages_for_roles (kept for reference)."""
    consolidated_ui_pages = {}

    for role_name in roles:
        role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
        ui_permission_groups = data_layer.get_ui_permission_groups(source, ui_permission_groups_file)
        ui_views_permission_groups = data_layer.load_json(ui_views_permission_groups_file) if source == "json" else {}
        ui_views = data_layer.load_json(ui_views_file) if source == "json" else {}
        ui_routes = data_layer.get_ui_routes(source, ui_routes_file)

        for ui_group in role_mapping.get("ui_view_permission_groups", []):
            for view_permission in ui_views_permission_groups.get("view_permission_groups", []):
                permission_groups = view_permission.get("permission_group", [])
                if isinstance(permission_groups, str):
                    permission_groups = permission_groups.split(",")
                if ui_group in permission_groups:
                    view_name = view_permission.get("view_name")
                    if view_name not in consolidated_ui_pages:
                        consolidated_ui_pages[view_name] = {"view_name": view_name, "display_name": None, "permission_groups": {}}
                    for view in ui_views.get("views", []):
                        if view.get("view_name") == view_name:
                            consolidated_ui_pages[view_name]["display_name"] = view.get("displayname")
                    for group in permission_groups:
                        if group not in consolidated_ui_pages[view_name]["permission_groups"]:
                            consolidated_ui_pages[view_name]["permission_groups"][group] = []
                        if group in ui_permission_groups:
                            for page in ui_permission_groups[group].get("pages", []):
                                page_name = page.get("page_name")
                                route_def = next((r for r in ui_routes.get("pages", []) if r.get("page_name") == page_name), None)
                                for sec in page.get("sections", []):
                                    sec_name = sec.get("section_name")
                                    actions_out = []
                                    route_sec = None
                                    if route_def:
                                        route_sec = next((s for s in route_def.get("sections", []) if s.get("section_name") == sec_name), None)
                                    for act in sec.get("actions", []):
                                        if isinstance(act, dict):
                                            ao = dict(act)
                                            ao["permission_group"] = group
                                            ao.setdefault("condition", None)
                                            actions_out.append(ao)
                                        else:
                                            found_obj = None
                                            if route_sec:
                                                for aobj in route_sec.get("actions", []):
                                                    if isinstance(aobj, dict) and aobj.get("name") == act:
                                                        found_obj = dict(aobj)
                                                        break
                                            if found_obj:
                                                found_obj["permission_group"] = group
                                                found_obj.setdefault("condition", None)
                                                actions_out.append(found_obj)
                                            else:
                                                actions_out.append({"name": act, "condition": None, "permission_group": group})
                                page_entry = {"page_name": page_name, "route_name": route_def.get("route_name") if route_def else None, "display_name": route_def.get("display_name") if route_def else None, "sections": [{"section_name": sec_name, "actions": actions_out}], "permission_group": group, "granted_by_roles": [role_name]}
                                existing = next((p for p in consolidated_ui_pages[view_name]["permission_groups"][group] if p.get("page_name") == page_name), None)
                                if not existing:
                                    consolidated_ui_pages[view_name]["permission_groups"][group].append(page_entry)
                                else:
                                    for new_sec in page_entry["sections"]:
                                        exist_sec = next((s for s in existing["sections"] if s.get("section_name") == new_sec.get("section_name")), None)
                                        if not exist_sec:
                                            existing["sections"].append(new_sec)
                                        else:
                                            for a in new_sec.get("actions", []):
                                                if not any(a.get("name") == ea.get("name") for ea in exist_sec.get("actions", [])):
                                                    exist_sec["actions"].append(a)
                                    if role_name not in existing.get("granted_by_roles", []):
                                        existing["granted_by_roles"].append(role_name)

    return list(consolidated_ui_pages.values())
