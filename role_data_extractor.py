import json
import os
from data_layer import DataLayer

# Define constants for file names
ROLE_MAPPING_FILE = "role-module-access-mappings.json"

data_layer = DataLayer()

def _load_api_routes_file(api_routes_file):
    """Load api-routes.json and return a combined routes dict.
    Supports two shapes:
      - {"api-routes": [ {"api-projectid":..., "routes": {...}}, ... ]}
      - {"routes": {...}, "modules": [...]} (legacy)
    """
    data = json.load(open(api_routes_file))
    # shape 1: top-level 'api-routes' list
    if isinstance(data, dict) and 'api-routes' in data:
        combined = {}
        for proj in data.get('api-routes', []):
            r = proj.get('routes', {}) or {}
            for k, v in r.items():
                combined[k] = v
        return combined
    # legacy shape
    if isinstance(data, dict) and 'routes' in data:
        return data.get('routes', {})
    # fallback: assume entire file is routes mapping
    return data

def _normalize_route_item(item):
    """Normalize an api route entry to dict form: {'path','method','match','condition'} or return None."""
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
        # list of items -> normalize first element (caller should handle lists)
        return _normalize_route_item(item[0]) if item else None
    return None

def load_json(file_path):
    """Load JSON data from a file."""
    with open(file_path, 'r') as file:
        return json.load(file)

def get_role_mappings(role_name, role_mapping_file):
    """Retrieve role mappings for a given role name."""
    role_mappings = load_json(role_mapping_file)
    for mapping in role_mappings.get("mappings", []):
        if mapping.get("role") == role_name:
            return mapping
    return {}

def get_api_routes_for_role(role_name, source="json", role_mapping_file=None, api_permission_groups_file=None, api_routes_file=None):
    """Retrieve API routes for a given role."""
    role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
    api_permission_groups = data_layer.get_api_permission_groups(source, api_permission_groups_file)
    api_routes = _load_api_routes_file(api_routes_file)

    api_routes_for_role = []
    for api_group in role_mapping.get("api_permission_groups", []):
        for route_key in api_permission_groups.get(api_group, []):
                if route_key in api_routes:
                    raw = api_routes[route_key]
                    items = raw if isinstance(raw, list) else [raw]
                    for it in items:
                        norm = _normalize_route_item(it)
                        if norm:
                            # include the originating permission key so callers can identify which permission granted this route
                            norm_with_meta = dict(norm)
                            norm_with_meta["permission_key"] = route_key
                            norm_with_meta["granted_by_role"] = role_name
                            api_routes_for_role.append(norm_with_meta)

    return api_routes_for_role

def get_modules_for_role(role_name, source="json", role_mapping_file=None, modules_file=None):
    """Retrieve modules for a given role."""
    role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
    print(f"Debug: Role Mapping for {role_name}: {role_mapping}")  # Debugging statement

    if not role_mapping:
        print(f"Warning: No role mapping found for role {role_name}")  # Warning for missing role mapping
        return []  # Return an empty list to avoid processing further

    modules = data_layer.get_modules(source, modules_file)
    print(f"Debug: Modules Loaded: {modules}")  # Debugging statement

    modules_for_role = []
    for module in role_mapping.get("modules", []):
        for app in modules.get("app_access", []):
            if app.get("app_name") == module:
                modules_for_role.append(app)

    print(f"Debug: Modules for Role {role_name}: {modules_for_role}")  # Debugging statement
    return modules_for_role

# backup functions moved to bkp.py


def _find_view_display(ui_views, view_name):
    """Return displayname for a view_name or None."""
    for view in ui_views.get("views", []):
        if view.get("view_name") == view_name:
            return view.get("displayname")
    return None


def _resolve_action(act, route_sec):
    """Return an action object for an action entry (dict or name)."""
    if isinstance(act, dict):
        return act
    # try to find a matching object in route_sec
    if route_sec:
        for aobj in route_sec.get("actions", []):
            if isinstance(aobj, dict) and aobj.get("name") == act:
                return aobj
    return {"name": act, "condition": None}


def _build_sections_for_page(page, ui_routes):
    """Build sections list for a page, resolving actions with ui_routes when available."""
    page_name = page.get("page_name")
    route_def = next((r for r in ui_routes.get("pages", []) if r.get("page_name") == page_name), None)
    sections = []
    for sec in page.get("sections", []):
        sec_name = sec.get("section_name")
        route_sec = None
        if route_def:
            route_sec = next((s for s in route_def.get("sections", []) if s.get("section_name") == sec_name), None)
        actions_out = [ _resolve_action(a, route_sec) for a in sec.get("actions", []) ]
        sections.append({"section_name": sec_name, "actions": actions_out})
    return sections


def _build_pages_for_group(group, ui_permission_groups, ui_routes):
    """Return list of page dicts for a permission-group."""
    pages = []
    for page in ui_permission_groups.get(group, {}).get("pages", []):
        page_name = page.get("page_name")
        sections = _build_sections_for_page(page, ui_routes)
        route_def = next((r for r in ui_routes.get("pages", []) if r.get("page_name") == page_name), None)
        pages.append({
            "page_name": page_name,
            "route_name": route_def.get("route_name") if route_def else None,
            "display_name": route_def.get("display_name") if route_def else None,
            "sections": sections
        })
    return pages


def get_ui_pages_for_role(role_name, source="json", role_mapping_file=None, ui_permission_groups_file=None, ui_views_permission_groups_file=None, ui_views_file=None, ui_routes_file=None):
    """Refactored: Retrieve UI pages for a single role."""
    role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
    ui_permission_groups, ui_views_permission_groups, ui_views, ui_routes = _prepare_ui_sources(source, ui_permission_groups_file, ui_views_permission_groups_file, ui_views_file, ui_routes_file)

    ui_pages_for_role = []
    for ui_group in role_mapping.get("ui_view_permission_groups", []):
        for view_permission in ui_views_permission_groups.get("view_permission_groups", []):
            permission_groups = view_permission.get("permission_group", [])
            if isinstance(permission_groups, str):
                permission_groups = permission_groups.split(",")
            if ui_group not in permission_groups:
                continue
            view_name = view_permission.get("view_name")
            display_name = _find_view_display(ui_views, view_name)
            detailed_permission_groups = []
            for group in permission_groups:
                if group in ui_permission_groups:
                    pages = _build_pages_for_group(group, ui_permission_groups, ui_routes)
                    detailed_permission_groups.append({"permission_group_name": group, "pages": pages})
            ui_pages_for_role.append({"view_name": view_name, "display_name": display_name, "permission_groups": detailed_permission_groups})

    return ui_pages_for_role

# backup functions moved to bkp.py


def _prepare_api_sources(source, api_permission_groups_file, api_routes_file):
    """Load api permission groups and routes and return them."""
    api_permission_groups = data_layer.get_api_permission_groups(source, api_permission_groups_file)
    api_routes = _load_api_routes_file(api_routes_file)
    return api_permission_groups, api_routes


def _process_role_api(role_name, role_mapping, api_permission_groups, api_routes, consolidated_map):
    """Process one role and update consolidated_map with normalized routes."""
    for api_group in role_mapping.get("api_permission_groups", []):
        for route_key in api_permission_groups.get(api_group, []):
            if route_key not in api_routes:
                continue
            raw = api_routes[route_key]
            items = raw if isinstance(raw, list) else [raw]
            for it in items:
                norm = _normalize_route_item(it)
                if not norm:
                    continue
                sig = (norm['path'], norm.get('method'), norm.get('match'))
                rec = consolidated_map.setdefault(sig, {"conds": [], "permission_keys": set(), "roles": set()})
                rec["conds"].append(norm.get('condition'))
                rec["permission_keys"].add(route_key)
                rec["roles"].add(role_name)


def _merge_conditions(conds):
    """Merge a list of condition values into a single condition object or None."""
    conds = [c for c in conds if c is not None]
    if not conds:
        return None
    if len(conds) == 1:
        return conds[0]
    return {"or": conds}


def get_api_routes_for_roles(roles, source="json", role_mapping_file=None, api_permission_groups_file=None, api_routes_file=None):
    """Refactored: Retrieve consolidated API routes for multiple roles without duplicates."""
    consolidated_map = {}
    api_permission_groups, api_routes = _prepare_api_sources(source, api_permission_groups_file, api_routes_file)

    for role_name in roles:
        role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
        _process_role_api(role_name, role_mapping, api_permission_groups, api_routes, consolidated_map)

    result = []
    for sig in sorted(consolidated_map):
        path, method, match = sig
        rec = consolidated_map[sig]
        merged_cond = _merge_conditions(rec["conds"])
        result.append({
            "path": path,
            "method": method,
            "match": match,
            "condition": merged_cond,
            "permission_keys": sorted(list(rec["permission_keys"])),
            "roles": sorted(list(rec["roles"]))
        })
    return result

# backup functions moved to bkp.py


def _prepare_ui_sources(source, ui_permission_groups_file, ui_views_permission_groups_file, ui_views_file, ui_routes_file):
    """Load UI-related source files and return four structures."""
    ui_permission_groups = data_layer.get_ui_permission_groups(source, ui_permission_groups_file)
    ui_views_permission_groups = data_layer.load_json(ui_views_permission_groups_file) if source == "json" else {}
    ui_views = data_layer.load_json(ui_views_file) if source == "json" else {}
    ui_routes = data_layer.get_ui_routes(source, ui_routes_file)
    return ui_permission_groups, ui_views_permission_groups, ui_views, ui_routes


def _ensure_view_entry(consolidated_ui_pages, view_name, ui_views):
    """Ensure consolidated entry exists for view_name and set display name if found."""
    if view_name not in consolidated_ui_pages:
        consolidated_ui_pages[view_name] = {"view_name": view_name, "display_name": None, "permission_groups": {}}
    # set display name from ui_views if available
    for view in ui_views.get("views", []):
        if view.get("view_name") == view_name:
            consolidated_ui_pages[view_name]["display_name"] = view.get("displayname")
            break


def _build_page_entries(page, group, role_name, ui_routes):
    """Build one or more page_entry dicts for a permission-group page (one per section)."""
    page_name = page.get("page_name")
    route_def = next((r for r in ui_routes.get("pages", []) if r.get("page_name") == page_name), None)
    entries = []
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
        entries.append({
            "page_name": page_name,
            "route_name": route_def.get("route_name") if route_def else None,
            "display_name": route_def.get("display_name") if route_def else None,
            "sections": [{"section_name": sec_name, "actions": actions_out}],
            "permission_group": group,
            "granted_by_roles": [role_name]
        })
    return entries


def _merge_page_entry(group_list, page_entry, role_name):
    """Merge a page_entry into the group's list, combining sections/actions and roles."""
    page_name = page_entry.get("page_name")
    existing = next((p for p in group_list if p.get("page_name") == page_name), None)
    if not existing:
        group_list.append(page_entry)
        return
    # merge sections
    for new_sec in page_entry["sections"]:
        exist_sec = next((s for s in existing["sections"] if s.get("section_name") == new_sec.get("section_name")), None)
        if not exist_sec:
            existing["sections"].append(new_sec)
        else:
            for a in new_sec.get("actions", []):
                if not any(a.get("name") == ea.get("name") for ea in exist_sec.get("actions", [])):
                    exist_sec["actions"].append(a)
    # merge roles
    if role_name not in existing.get("granted_by_roles", []):
        existing["granted_by_roles"].append(role_name)


def _process_role_ui(role_name, role_mapping, ui_permission_groups, ui_views_permission_groups, ui_views, ui_routes, consolidated_ui_pages):
    """Process a single role and update consolidated_ui_pages."""
    for ui_group in role_mapping.get("ui_view_permission_groups", []):
        for view_permission in ui_views_permission_groups.get("view_permission_groups", []):
            permission_groups = view_permission.get("permission_group", [])
            if isinstance(permission_groups, str):
                permission_groups = permission_groups.split(",")
            if ui_group not in permission_groups:
                continue
            view_name = view_permission.get("view_name")
            _ensure_view_entry(consolidated_ui_pages, view_name, ui_views)
            for group in permission_groups:
                if group not in consolidated_ui_pages[view_name]["permission_groups"]:
                    consolidated_ui_pages[view_name]["permission_groups"][group] = []
                if group in ui_permission_groups:
                    for page in ui_permission_groups[group].get("pages", []):
                        entries = _build_page_entries(page, group, role_name, ui_routes)
                        for entry in entries:
                            _merge_page_entry(consolidated_ui_pages[view_name]["permission_groups"][group], entry, role_name)


def get_ui_pages_for_roles(roles, source="json", role_mapping_file=None, ui_permission_groups_file=None, ui_views_permission_groups_file=None, ui_views_file=None, ui_routes_file=None):
    """Refactored: Retrieve consolidated UI pages for multiple roles without duplicates."""
    consolidated_ui_pages = {}
    ui_permission_groups, ui_views_permission_groups, ui_views, ui_routes = _prepare_ui_sources(source, ui_permission_groups_file, ui_views_permission_groups_file, ui_views_file, ui_routes_file)

    for role_name in roles:
        role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
        _process_role_ui(role_name, role_mapping, ui_permission_groups, ui_views_permission_groups, ui_views, ui_routes, consolidated_ui_pages)

    return list(consolidated_ui_pages.values())

def get_modules_for_roles(roles, source="json", role_mapping_file=None, modules_file=None):
    """Retrieve modules for multiple roles, ensuring aggregation even if some roles have no matching records."""
    aggregated_modules = []
    modules = data_layer.get_modules(source, modules_file)
    print(f"Debug: Modules Loaded: {modules}")  # Debugging statement

    for role_name in roles:
        role_mapping = data_layer.get_role_mappings(role_name, source, role_mapping_file)
        print(f"Debug: Role Mapping for {role_name}: {role_mapping}")  # Debugging statement

        if not role_mapping:
            print(f"Warning: No role mapping found for role {role_name}")  # Warning for missing role mapping
            continue  # Skip to the next role

        for module in role_mapping.get("modules", []):
            for app in modules.get("app_access", []):
                if app.get("app_name") == module and app not in aggregated_modules:
                    aggregated_modules.append(app)

    print(f"Debug: Aggregated Modules for Roles {roles}: {aggregated_modules}")  # Debugging statement
    return aggregated_modules

# Example usage: generate one JSON file per role and save into resources/roles
if __name__ == "__main__":
    # base_path should point to the resources folder; default to the repo-local resources dir
    base_path = os.path.join(os.path.dirname(__file__), "resources")

    # attempt to load roles from resources/ui-user-roles.json; fall back to a small default list
    roles = []
    roles_file = os.path.join(base_path, "ui-user-roles.json")
    try:
        with open(roles_file, "r", encoding="utf-8") as rf:
            roles_data = json.load(rf)
            for r in roles_data.get("user_roles", []):
                name = r.get("name")
                if name:
                    roles.append(name)
    except FileNotFoundError:
        print(f"Warning: roles file not found at {roles_file}; using default roles")
    except Exception as e:
        print(f"Warning: error reading roles file {roles_file}: {e}; using default roles")

    if not roles:
        # fallback default
        roles = ["org_admin", "admin"]

    roles_dir = os.path.join(base_path, "roles")
    # ensure the roles directory exists
    try:
        os.makedirs(roles_dir, exist_ok=True)
    except Exception as e:
        print(f"Warning: could not create roles directory {roles_dir}: {e}")

    created_files = []
    for role in roles:
        api_routes = get_api_routes_for_role(
            role,
            "json",
            os.path.join(base_path, ROLE_MAPPING_FILE),
            os.path.join(base_path, "api-permission-groups.json"),
            os.path.join(base_path, "api-routes.json")
        )

        modules = get_modules_for_role(
            role,
            "json",
            os.path.join(base_path, ROLE_MAPPING_FILE),
            os.path.join(base_path, "ui-access-modules.json")
        )

        ui_pages = get_ui_pages_for_role(
            role,
            "json",
            os.path.join(base_path, ROLE_MAPPING_FILE),
            os.path.join(base_path, "ui-permission-groups.json"),
            os.path.join(base_path, "ui-views-permission-groups.json"),
            os.path.join(base_path, "ui-views.json"),
            os.path.join(base_path, "ui-routes.json")
        )

        role_obj = {
            "role": role,
            "api_routes": api_routes,
            "modules": modules,
            "ui_pages": ui_pages
        }

        out_path = os.path.join(roles_dir, f"role_{role}.json")
        try:
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(role_obj, f, indent=4)
            created_files.append(out_path)
            print(f"Wrote role file: {out_path}")
        except Exception as e:
            print(f"Error writing role file {out_path}: {e}")

    # write an index file listing the generated role files
    index_path = os.path.join(roles_dir, "roles_index.json")
    try:
        with open(index_path, "w", encoding="utf-8") as f:
            json.dump({"generated_files": created_files}, f, indent=4)
        print(f"Wrote index file: {index_path}")
    except Exception as e:
        print(f"Error writing index file {index_path}: {e}")