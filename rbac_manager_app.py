import streamlit as st
import json
from collections import OrderedDict
API_ROUTES_FILE = "resources/api-routes.json"
PERMISSION_GROUPS_FILE = "resources/api-permission-groups.json"
CONSOLIDATED_FILE = "consolidated.json"
from utils import load_json, save_json
from abac.cache_builder import build_abac_caches, normalize_api_routes

from ui.api_routes_manager import api_routes_manager
from ui.api_permission_groups_manager import api_permission_groups_manager
from ui.ui_routes_manager import ui_routes_manager
from ui.ui_permission_group_manager import ui_permission_group_manager
from ui.ui_views_manager import ui_views_manager
from ui.ui_view_permission_group_manager import ui_view_permission_group_manager
from ui.ui_access_modules_manager import ui_access_modules_manager
from ui.ui_user_roles_manager import ui_user_roles_manager
from ui.role_module_access_mappings_manager import role_module_access_mappings_manager
from ui.download_manager import download_manager


"""normalize_api_routes and build_abac_caches are implemented in abac.cache_builder
to keep the pure-Python cache-building logic separate from this Streamlit UI module.
They are imported above for admin use when needed.
"""


def build_abac_caches(api_routes_file: str, role_mapping_file: str, api_permission_groups_file: str):
    """Build API_PERMISSIONS and ROLE_PERMISSIONS_CACHE from resource files.

    Returns two dicts: (api_permissions_map, role_permissions_map)
    - api_permissions_map: perm_key -> [route_obj,...]
    - role_permissions_map: role_name -> set(permission_keys)
    """
    # Delegate to the cache builder (keeps UI and server concerns separated).
    return build_abac_caches(api_routes_file, role_mapping_file, api_permission_groups_file)

# --- Section names and functions ---
section_map = OrderedDict([
    ("1-API Routes Management", api_routes_manager),
    ("2-API Permission Groups Management", api_permission_groups_manager),
    ("3-UI Routes Management", ui_routes_manager),
    ("4-UI Permission Groups Management", ui_permission_group_manager),
    ("5-UI Views Management", ui_views_manager),
    ("6-UI View Permission Groups Management", ui_view_permission_group_manager),
    ("7-Access Modules Management", ui_access_modules_manager),
    ("8-User Roles Management", ui_user_roles_manager),
    ("9-User Roles UI API Mappings", role_module_access_mappings_manager),
    ("10-Downloads", download_manager)
])

st.set_page_config(page_title="RBAC Manager", layout="wide")

with st.sidebar:
    st.title("RBAC Sections")
    selected_section = st.radio("Go to section:", list(section_map.keys()), key="rbac_section_radio")

# --- Render only the selected section ---
section_map[selected_section]()

api_data = load_json(API_ROUTES_FILE, OrderedDict())
api_routes = api_data.get("routes", {})
modules = api_data.get("modules", [])

# actions_list = next((s["actions"] for s in sections if s["section_name"] == section_name), [])
# selected_actions = st.session_state["ui_perm_selected_actions"] or (edit_ui_perm[3] if edit_ui_perm else [])
# actions_selected = st.multiselect("Actions", options=actions_list, default=selected_actions, key="ui_perm_actions_multiselect_out")
# st.session_state["ui_perm_selected_actions"] = actions_selected
# actions_list = next((s["actions"] for s in sections if s["section_name"] == selected_section), [])
# selected_actions = st.session_state["ui_perm_selected_actions"] or (edit_ui_perm[3] if edit_ui_perm else [])
# grid_rows = []
# for perm_group, data in ui_permission_groups.items():
#     for pg in data.get("pages", []):
#         for sec in pg.get("sections", []):
#             grid_rows.append({
#                 "permission_group": perm_group,
#                 "page_name": pg["page_name"],
#                 "section_name": sec["section_name"],
#                 "actions": ", ".join(sec["actions"])
#             })
# page_size = 6
# total_pages = (len(grid_rows) - 1) // page_size + 1 if grid_rows else 1
# page = st.session_state.get("ui_perm_page", 1)
# if total_pages > 1:
#     col_pag1, col_pag2, col_pag3, col_pag4, col_pag5 = st.columns([2,2,2,1,1])
#     start_idx = (page - 1) * page_size + 1 if grid_rows else 0
#     end_idx = min(page * page_size, len(grid_rows))
#     col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(grid_rows)}</span>", unsafe_allow_html=True)
#     page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages+1)), index=page-1, label_visibility="collapsed", key="ui_perm_page_select")
#     prev_clicked = col_pag3.button("<", key="ui_perm_prev")
#     next_clicked = col_pag4.button(">", key="ui_perm_next")
#     if prev_clicked and page > 1:
#         st.session_state["ui_perm_page"] = page - 1
#         st.rerun()
#     if next_clicked and page < total_pages:
#         st.session_state["ui_perm_page"] = page + 1
#         st.rerun()
#     if page != page_select:
#         st.session_state["ui_perm_page"] = page_select
#         st.rerun()
# if st.session_state.get("ui_perm_filter_last", None) != "":
#     st.session_state["ui_perm_page"] = 1
#     st.session_state["ui_perm_filter_last"] = ""
#     st.rerun()
# start = (page - 1) * page_size
# end = start + page_size
# ui_permission_group_manager()
# ##st.set_page_config(page_title="RBAC Manager", layout="wide")



# st.set_page_config(page_title="RBAC Manager", layout="wide")





# st.title("RBAC Manager")

# # --- Collapsible Panels ---
# def collapsible_panel(label, key, expanded=True):
#     if key not in st.session_state:
#         st.session_state[key] = expanded
#     btn_label = "▼ " + label if st.session_state[key] else "► " + label
#     if st.button(btn_label, key=key+"_btn"):
#         st.session_state[key] = not st.session_state[key]
#     return st.session_state[key]

# # --- API Routes Management ---
# if collapsible_panel("API Routes Management", "api_routes_panel", True):
#     api_routes = load_json(API_ROUTES_FILE, OrderedDict())
#     edit_route = st.session_state.get("edit_route", None)
#     with st.form("api_routes_form", clear_on_submit=True):
#         col1, col2, col3 = st.columns([3, 5, 2])
#         with col1:
#             route_name = st.text_input("Route Name", value=edit_route[0] if edit_route else "")
#         with col2:
#             endpoint = st.text_input("Endpoint", value=edit_route[1] if edit_route else "")
#         with col3:
#             st.write("")
#             add_route = st.form_submit_button("Save Route")
#         if add_route and route_name and endpoint:
#             api_routes[route_name] = endpoint
#             save_json(API_ROUTES_FILE, api_routes)
#             st.session_state["edit_route"] = None
#             st.success(f"Route '{route_name}' saved.")
#             st.rerun()
#     def set_edit_route(route_name, endpoint):
#         st.session_state["edit_route"] = (route_name, endpoint)
#         st.rerun()
#     def delete_route(route_name):
#         api_routes.pop(route_name)
#         save_json(API_ROUTES_FILE, api_routes)
#         st.session_state["edit_route"] = None
#         st.rerun()
#     if api_routes:
#         st.subheader("Current API Routes")
#         api_routes_filter = st.text_input("Filter routes", value=st.session_state.get("api_routes_filter", ""), key="api_routes_filter_box")
#         st.session_state["api_routes_filter"] = api_routes_filter
#         table_data = [(k, v) for k, v in api_routes.items() if api_routes_filter.lower() in k.lower() or api_routes_filter.lower() in v.lower()]
#         page_size = 6
#         total_pages = (len(table_data) - 1) // page_size + 1 if table_data else 1
#         page = st.session_state.get("api_routes_page", 1)
#         if total_pages > 1:
#             col_pag1, col_pag2, col_pag3, col_pag4, col_pag5 = st.columns([2,2,2,1,1])
#             start_idx = (page - 1) * page_size + 1 if table_data else 0
#             end_idx = min(page * page_size, len(table_data))
#             col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(table_data)}</span>", unsafe_allow_html=True)
#             page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages+1)), index=page-1, label_visibility="collapsed", key="api_routes_page_select")
#             prev_clicked = col_pag3.button("<", key="api_routes_prev")
#             next_clicked = col_pag4.button(">", key="api_routes_next")
#             if prev_clicked and page > 1:
#                 st.session_state["api_routes_page"] = page - 1
#                 st.rerun()
#             if next_clicked and page < total_pages:
#                 st.session_state["api_routes_page"] = page + 1
#                 st.rerun()
#             if page != page_select:
#                 st.session_state["api_routes_page"] = page_select
#                 st.rerun()
#         if st.session_state.get("api_routes_filter_last", None) != api_routes_filter:
#             st.session_state["api_routes_page"] = 1
#             st.session_state["api_routes_filter_last"] = api_routes_filter
#             st.rerun()
#         start = (page - 1) * page_size
#         end = start + page_size
#         for k, v in table_data[start:end]:
#             cols = st.columns([3, 5, 1, 1])
#             cols[0].write(k)
#             cols[1].write(v)
#             cols[2].button("Edit", key=f"edit_route_{k}", on_click=set_edit_route, args=(k, v))
#             cols[3].button("Delete", key=f"delete_route_{k}", on_click=delete_route, args=(k,))
#     else:
#         st.info("No API routes defined yet.")

# # --- Permission Groups Section ---
# if collapsible_panel("Permission Groups Management", "perm_groups_panel", True):
#     permission_groups = load_json(PERMISSION_GROUPS_FILE, OrderedDict())
#     edit_group = st.session_state.get("edit_group", None)
#     with st.form("perm_group_form", clear_on_submit=True):
#         col1, col2, col3 = st.columns([3, 5, 2])
#         with col1:
#             group_name = st.text_input("Permission Category Name", value=edit_group[0] if edit_group else "")
#         with col2:
#             all_routes = list(api_routes.keys())
#             if edit_group:
#                 for r in edit_group[1]:
#                     if r not in all_routes:
#                         all_routes.append(r)
#             selected_routes = st.multiselect("Select Routes", all_routes, default=edit_group[1] if edit_group else [])
#             missing_routes = [r for r in selected_routes if r not in api_routes]
#             if missing_routes:
#                 st.markdown(f"<span style='color:red'>Not exists: {', '.join(missing_routes)}</span>", unsafe_allow_html=True)
#         with col3:
#             st.write("")
#             add_group = st.form_submit_button("Save Group")
#         if add_group and group_name and selected_routes:
#             permission_groups[group_name] = selected_routes
#             save_json(PERMISSION_GROUPS_FILE, permission_groups)
#             st.session_state["edit_group"] = None
#             st.success(f"Permission group '{group_name}' saved.")
#             st.rerun()
#     def set_edit_group(group_name, routes):
#         st.session_state["edit_group"] = (group_name, routes)
#         st.rerun()
#     def delete_group(group_name):
#         permission_groups.pop(group_name)
#         save_json(PERMISSION_GROUPS_FILE, permission_groups)
#         st.session_state["edit_group"] = None
#         st.rerun()
#     if permission_groups:
#         st.subheader("Current Permission Groups")
#         perm_groups_filter = st.text_input("Filter permission groups", value=st.session_state.get("perm_groups_filter", ""), key="perm_groups_filter_box")
#         st.session_state["perm_groups_filter"] = perm_groups_filter
#         table_data = [(k, v) for k, v in permission_groups.items() if perm_groups_filter.lower() in k.lower() or any(perm_groups_filter.lower() in route.lower() for route in v)]
#         page_size = 6
#         total_pages = (len(table_data) - 1) // page_size + 1 if table_data else 1
#         page = st.session_state.get("perm_groups_page", 1)
#         if total_pages > 1:
#             col_pag1, col_pag2, col_pag3, col_pag4, col_pag5 = st.columns([2,2,2,1,1])
#             start_idx = (page - 1) * page_size + 1 if table_data else 0
#             end_idx = min(page * page_size, len(table_data))
#             col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(table_data)}</span>", unsafe_allow_html=True)
#             page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages+1)), index=page-1, label_visibility="collapsed", key="perm_groups_page_select")
#             prev_clicked = col_pag3.button("<", key="perm_groups_prev")
#             next_clicked = col_pag4.button(">", key="perm_groups_next")
#             if prev_clicked and page > 1:
#                 st.session_state["perm_groups_page"] = page - 1
#                 st.rerun()
#             if next_clicked and page < total_pages:
#                 st.session_state["perm_groups_page"] = page + 1
#                 st.rerun()
#             if page != page_select:
#                 st.session_state["perm_groups_page"] = page_select
#                 st.rerun()
#         if st.session_state.get("perm_groups_filter_last", None) != perm_groups_filter:
#             st.session_state["perm_groups_page"] = 1
#             st.session_state["perm_groups_filter_last"] = perm_groups_filter
#             st.rerun()
#         start = (page - 1) * page_size
#         end = start + page_size
#         for k, v in table_data[start:end]:
#             cols = st.columns([3, 5, 1, 1])
#             cols[0].write(k)
#             route_strs = []
#             for route in v:
#                 if route not in api_routes:
#                     route_strs.append(f"<span style='color:red'>{route}</span>")
#                 else:
#                     route_strs.append(route)
#             cols[1].markdown(", ".join(route_strs), unsafe_allow_html=True)
#             cols[2].button("Edit", key=f"edit_group_{k}", on_click=set_edit_group, args=(k, v))
#             cols[3].button("Delete", key=f"delete_group_{k}", on_click=delete_group, args=(k,))
#     else:
#         st.info("No permission groups defined yet.")
# # --- UI Routes Management Section ---
# st.header("UI Routes Management")
# ui_routes = load_json(ui_routes_file, {})
# pages = ui_routes.get("pages", [])

# # --- Add/Edit UI Route Page ---
# st.subheader("Add UI Route Page & Section")

# # --- UI Route Edit/Delete State ---
# edit_ui_route = st.session_state.get("edit_ui_route", None)

# with st.form("ui_routes_form", clear_on_submit=True):
#     col1, col2, col3 = st.columns([2,2,2])
#     with col1:
#         page_name = st.text_input("Page Name", value=edit_ui_route[0] if edit_ui_route else "")
#         display_name = st.text_input("Display Name", value=edit_ui_route[1] if edit_ui_route else "")
#     with col2:
#         route_name = st.text_input("Route Name", value=edit_ui_route[2] if edit_ui_route else "")
#         section_name = st.text_input("Section Name", value=edit_ui_route[3] if edit_ui_route else "")
#     with col3:
#         actions_str = st.text_input("Actions (comma separated)", value=edit_ui_route[4] if edit_ui_route else "")
#         add_btn = st.form_submit_button("Save UI Route Section")
#         cancel_btn = st.form_submit_button("Cancel Edit")
#     if add_btn and page_name and display_name and route_name and section_name:
#         actions = [a.strip() for a in actions_str.split(",") if a.strip()]
#         # Find page or create new
#         page_obj = next((p for p in pages if p.get("page_name") == page_name), None)
#         if not page_obj:
#             page_obj = {
#                 "page_name": page_name,
#                 "display_name": display_name,
#                 "route_name": route_name,
#                 "sections": []
#             }
#             pages.append(page_obj)
#         # If page exists, update display_name/route_name if changed
#         else:
#             page_obj["display_name"] = display_name
#             page_obj["route_name"] = route_name
#         # Add or update section
#         section_obj = next((s for s in page_obj["sections"] if s.get("section_name") == section_name), None)
#         if section_obj:
#             section_obj["actions"] = actions
#         else:
#             page_obj["sections"].append({"section_name": section_name, "actions": actions})
#         save_json(ui_routes_file, {"pages": pages})
#         st.session_state["edit_ui_route"] = None
#         st.success("UI Route section saved.")
#         st.rerun()
#     if cancel_btn:
#         st.session_state["edit_ui_route"] = None
#         st.rerun()

# # --- Grid Display ---

# import pandas as pd
# st.subheader("UI Routes Grid")
# ui_routes_filter = st.text_input("Filter UI routes", value=st.session_state.get("ui_routes_filter", ""), key="ui_routes_filter_box")
# st.session_state["ui_routes_filter"] = ui_routes_filter
# rows = []

# # --- UI Routes Grid (single instance) ---
# for p in pages:
#     for s in p.get("sections", []):
#         row = {
#             "page_name": p.get("page_name", ""),
#             "display_name": p.get("display_name", ""),
#             "route_name": p.get("route_name", ""),
#             "section_name": s.get("section_name", ""),
#             "actions": ", ".join(s.get("actions", []))
#         }
#         if ui_routes_filter.lower() in json.dumps(row).lower():
#             rows.append(row)
# page_size = 6
# total_pages = (len(rows) - 1) // page_size + 1 if rows else 1
# page = st.session_state.get("ui_routes_page", 1)
# if total_pages > 1:
#     col_pag1, col_pag2, col_pag3, col_pag4, col_pag5 = st.columns([2,2,2,1,1])
#     start_idx = (page - 1) * page_size + 1 if rows else 0
#     end_idx = min(page * page_size, len(rows))
#     col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(rows)}</span>", unsafe_allow_html=True)
#     page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages+1)), index=page-1, label_visibility="collapsed", key="ui_routes_page_select")
#     prev_clicked = col_pag3.button("<", key="ui_routes_prev")
#     next_clicked = col_pag4.button(">", key="ui_routes_next")
#     if prev_clicked and page > 1:
#         st.session_state["ui_routes_page"] = page - 1
#         st.rerun()
#     if next_clicked and page < total_pages:
#         st.session_state["ui_routes_page"] = page + 1
#         st.rerun()
#     if page != page_select:
#         st.session_state["ui_routes_page"] = page_select
#         st.rerun()
# if st.session_state.get("ui_routes_filter_last", None) != ui_routes_filter:
#     st.session_state["ui_routes_page"] = 1
#     st.session_state["ui_routes_filter_last"] = ui_routes_filter
#     st.rerun()
# start = (page - 1) * page_size
# end = start + page_size

# # --- Custom Grid with Edit/Delete Buttons ---
# st.markdown("<style>div[data-testid='stHorizontalBlock']{overflow-x:auto;}</style>", unsafe_allow_html=True)
# header = ["Page Name", "Display Name", "Route Name", "Section Name", "Actions", "Edit", "Delete"]
# header_cols = st.columns([2,3,3,3,3,1,1])
# for i, h in enumerate(header):
#     header_cols[i].markdown(f"**{h}**")
# for idx, row in enumerate(rows[start:end]):
#     cols = st.columns([2,3,3,3,3,1,1])
#     cols[0].markdown(row['page_name'])
#     cols[1].markdown(row['display_name'])
#     cols[2].markdown(row['route_name'])
#     cols[3].markdown(row['section_name'])
#     cols[4].markdown(row['actions'])
#     if cols[5].button("Edit", key=f"ui_edit_{start+idx}"):
#         st.session_state["edit_ui_route"] = [row['page_name'], row['display_name'], row['route_name'], row['section_name'], row['actions']]
#         st.rerun()
#     if cols[6].button("Delete", key=f"ui_delete_{start+idx}"):
#         page_obj = next((p for p in pages if p.get("page_name") == row['page_name']), None)
#         if page_obj:
#             section_obj = next((s for s in page_obj["sections"] if s.get("section_name") == row['section_name']), None)
#             if section_obj:
#                 page_obj["sections"].remove(section_obj)
#                 if not page_obj["sections"]:
#                     pages.remove(page_obj)
#                 save_json(ui_routes_file, {"pages": pages})
#                 st.success("Section deleted.")
#                 st.session_state["edit_ui_route"] = None
#                 st.rerun()
#         cols[1].markdown(row['display_name'])
#         cols[2].markdown(row['route_name'])
#         cols[3].markdown(row['section_name'])
#         cols[4].markdown(row['actions'])
#         edit_clicked = cols[5].button("Edit", key=f"ui_edit_{start+idx}")
#         delete_clicked = cols[5].button("Delete", key=f"ui_delete_{start+idx}")
#         if edit_clicked:
#             st.session_state["edit_ui_route"] = [row['page_name'], row['display_name'], row['route_name'], row['section_name'], row['actions']]
#             st.rerun()
#         if delete_clicked:
#             page_obj = next((p for p in pages if p.get("page_name") == row['page_name']), None)
#             if page_obj:
#                 section_obj = next((s for s in page_obj["sections"] if s.get("section_name") == row['section_name']), None)
#                 if section_obj:
#                     page_obj["sections"].remove(section_obj)
#                     if not page_obj["sections"]:
#                         pages.remove(page_obj)
#                     save_json(ui_routes_file, {"pages": pages})
#                     st.success("Section deleted.")
#                     st.session_state["edit_ui_route"] = None
#                     st.rerun()
