import json
import argparse
from pathlib import Path
from datetime import datetime
from collections import defaultdict

def load_json(p: Path):
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))

def normalize_route(item):
    # Accept string, dict, or list; return dict with path/method/match/condition
    if isinstance(item, str):
        return {"path": item, "method": None, "match": "prefix"}
    if isinstance(item, dict):
        return {
            "path": item.get("path") or item.get("route"),
            "method": item.get("method"),
            "match": item.get("match", "exact"),
            "condition": item.get("condition")
        }
    return None

def build_canonical(api_routes_data, ui_views_perm_groups, ui_views_data, api_perm_groups):
    permissions = {}
    modules_list = api_routes_data.get("modules") or []
    routes = api_routes_data.get("routes", {})

    # invert ui_views_perm_groups: view_group -> pages (from ui_views_data)
    view_group_map = {}
    for vg, items in (ui_views_data or {}).items():
        view_group_map[vg] = items

    # For each permission key found in routes or api_perm_groups, build entry
    keys = set(routes.keys())
    for grp, keys_in_grp in (api_perm_groups or {}).items():
        for k in keys_in_grp:
            keys.add(k)

    for key in sorted(keys):
        entry = {"description": "", "api_routes": [], "modules": [], "ui": []}
        raw = routes.get(key)
        if raw is not None:
            items = raw if isinstance(raw, list) else [raw]
            for it in items:
                nr = normalize_route(it)
                if nr and nr.get("path"):
                    entry["api_routes"].append(nr)
        # default modules: copy top-level modules (fine-grained modules can be added later)
        entry["modules"] = list(modules_list)
        # attach UI mappings if mapping file declares view groups for this permission key
        vg_list = ui_views_perm_groups.get(key, []) if ui_views_perm_groups else []
        for vg in vg_list:
            pg = view_group_map.get(vg)
            if not pg:
                continue
            # ui_views entries can be page lists or section lists; adapt conservatively
            for p in pg:
                # expected p: {page_name, display_name, route_name, sections: [...]}
                entry["ui"].append(p)
        permissions[key] = entry
    return {
        "metadata": {
            "version": "1.0",
            "generated_by": "generate_canonical.py",
            "generated_at": datetime.utcnow().isoformat() + "Z"
        },
        "permissions": permissions
    }

def build_per_role_outputs(canonical, role_map, api_perm_groups, ui_perm_groups, ui_views_data, out_dir: Path, roles):
    out_dir.mkdir(parents=True, exist_ok=True)
    # role_map expected shape: {"roles": { role_name: {...}}}
    roles_def = role_map.get("roles", {})
    for role in roles:
        rdef = roles_def.get(role, {})
        # collect api permission groups for role
        api_groups = rdef.get("api_permission_groups", [])
        ui_groups = rdef.get("ui_permission_groups", [])
        modules = rdef.get("modules", [])
        consolidated_api_routes = []
        seen = set()
        for ag in api_groups:
            for perm_key in api_perm_groups.get(ag, []):
                perm = canonical["permissions"].get(perm_key)
                if not perm:
                    continue
                for route in perm.get("api_routes", []):
                    sig = json.dumps({"path": route.get("path"), "method": route.get("method"), "match": route.get("match"), "condition": route.get("condition")}, sort_keys=True)
                    if sig not in seen:
                        seen.add(sig)
                        consolidated_api_routes.append(route)
        # build ui_pages by expanding ui_groups using ui_views_data or ui_perm_groups if present
        ui_pages = []
        added_ui = set()
        for ug in ui_groups:
            for item in (ui_perm_groups.get(ug, []) or []):
                # item expected to be {page, section, action} or similar
                key = json.dumps(item, sort_keys=True)
                if key in added_ui:
                    continue
                added_ui.add(key)
                ui_pages.append(item)
        out = {
            "role": role,
            "modules": modules,
            "api_routes": consolidated_api_routes,
            "ui_pages": ui_pages
        }
        (out_dir / f"role_{role}.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    # combined for union of roles
    combined = {"roles": roles, "modules": [], "api_routes": [], "ui_pages": []}
    seen = set()
    for role in roles:
        p = load_json(out_dir / f"role_{role}.json")
        combined["modules"].extend([m for m in p.get("modules", []) if m not in combined["modules"]])
        for route in p.get("api_routes", []):
            sig = json.dumps({"path": route.get("path"), "method": route.get("method"), "match": route.get("match"), "condition": route.get("condition")}, sort_keys=True)
            if sig not in seen:
                seen.add(sig)
                combined["api_routes"].append(route)
        for ui in p.get("ui_pages", []):
            ks = json.dumps(ui, sort_keys=True)
            if ks not in seen:
                combined["ui_pages"].append(ui)
                seen.add(ks)
    (out_dir / f"roles_{'_'.join(roles)}.json").write_text(json.dumps(combined, indent=2), encoding="utf-8")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", default="resources", help="resources dir")
    p.add_argument("--roles", nargs="+", default=[], help="roles to generate per-role outputs for")
    p.add_argument("--out", default="resources", help="output dir for canonical + role files")
    args = p.parse_args()

    base = Path(args.base)
    out = Path(args.out)
    # expected resource files (tolerant if missing)
    api_routes_file = base / "api-routes.json"
    api_perm_groups_file = base / "api-permission-groups.json"
    ui_views_perm_groups_file = base / "ui-views-permission-groups.json"
    ui_views_file = base / "ui-views.json"
    role_map_file = base / "role-mapping.json"
    ui_perm_groups_file = base / "ui-permission-groups.json"

    api_routes_data = load_json(api_routes_file)
    api_perm_groups = load_json(api_perm_groups_file)
    ui_views_perm_groups = load_json(ui_views_perm_groups_file)
    ui_views_data = load_json(ui_views_file)
    role_map = load_json(role_map_file)
    ui_perm_groups = load_json(ui_perm_groups_file)

    canonical = build_canonical(api_routes_data, ui_views_perm_groups, ui_views_data, api_perm_groups)
    # write canonical
    out_canonical = Path(out) / "canonical-permissions.json"
    out_canonical.write_text(json.dumps(canonical, indent=2), encoding="utf-8")
    print("Wrote", out_canonical)

    # write per-role consolidated JSONs
    out_dir = Path(out) / "generated_roles"
    build_per_role_outputs(canonical, role_map, api_perm_groups, ui_perm_groups, ui_views_data, out_dir, args.roles)
    print("Wrote per-role files to", out_dir)

if __name__ == "__main__":
    main()