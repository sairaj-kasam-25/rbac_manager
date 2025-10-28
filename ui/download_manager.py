import streamlit as st
import os
import json
from utils import load_json

def generate_consolidated_json(role_name):
    resources_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'resources'))
    mappings = load_json(os.path.join(resources_dir, "role-module-access-mappings.json"), {}).get("mappings", [])
    access_modules = {m.get("app_name"): m for m in load_json(os.path.join(resources_dir, "ui-access-modules.json"), {}).get("app_access", [])}
    user_roles = {r.get("name"): r for r in load_json(os.path.join(resources_dir, "ui-user-roles.json"), {}).get("user_roles", [])}
    view_perm_groups = {v.get("view_name"): v for v in load_json(os.path.join(resources_dir, "ui-views-permission-groups.json"), {}).get("view_permission_groups", [])}
    api_perm_groups = load_json(os.path.join(resources_dir, "api-permission-groups.json"), {})
    api_data = load_json(os.path.join(resources_dir, "api-routes.json"), {})
    api_routes = api_data.get("routes", {}) if isinstance(api_data, dict) else {}
    modules = api_data.get("modules", []) if isinstance(api_data, dict) else []
    mapping = next((m for m in mappings if m["role"] == role_name), None)
    if not mapping:
        return None
    result = {
        "role": user_roles.get(role_name, {}),
        "modules": [access_modules.get(m, {"app_name": m}) for m in mapping.get("modules", [])],
        "ui_view_permission_groups": [view_perm_groups.get(v, {"view_name": v}) for v in mapping.get("ui_view_permission_groups", [])],
        "api_permission_groups": {k: api_perm_groups.get(k, []) for k in mapping.get("api_permission_groups", [])},
        "api_routes": api_routes
    }
    return result

def download_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("10-Downloads")
        resources_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'resources'))
        # --- Role-based consolidated download ---
        all_roles = [r.get("name") for r in load_json(os.path.join(resources_dir, "ui-user-roles.json"), {}).get("user_roles", [])]
        st.subheader("Download Consolidated JSON for Role")
        selected_role = st.selectbox("Select Role", options=all_roles, key="download_role_select")
        if st.button("Download Consolidated JSON", key="download_role_btn"):
            consolidated = generate_consolidated_json(selected_role)
            if consolidated:
                st.download_button(
                    label=f"📥 Download {selected_role} consolidated.json",
                    data=json.dumps(consolidated, indent=2),
                    file_name=f"{selected_role}_consolidated.json",
                    mime="application/json"
                )
            else:
                st.error("No mapping found for selected role.")
        # --- Grid of all JSON files ---
        file_section_map = [
            ("api-permission-groups.json", ["2-API Permission Groups Management", "9-User Roles UI API Mappings"]),
            ("api-routes.json", ["1-API Routes Management"]),
            ("role-module-access-mappings.json", ["9-User Roles UI API Mappings"]),
            ("ui-access-modules.json", ["7-Access Modules Management", "9-User Roles UI API Mappings"]),
            ("ui-permission-groups.json", ["4-UI Permission Groups Management"]),
            ("ui-routes.json", ["3-UI Routes Management"]),
            ("ui-user-roles.json", ["8-User Roles Management", "9-User Roles UI API Mappings"]),
            ("ui-views-permission-groups.json", ["6-UI View Permission Groups Management", "9-User Roles UI API Mappings"]),
            ("ui-views.json", ["5-UI Views Management"])
        ]
        st.subheader("Download JSON Files")
        header = ["File Name", "Sections", "Download"]
        header_cols = st.columns([4,6,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, (fname, sections) in enumerate(file_section_map):
            file_path = os.path.abspath(os.path.join(resources_dir, fname))
            cols = st.columns([4,6,1])
            cols[0].markdown(f"<div style='width:100%'>{fname}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{', '.join(sections)}</div>", unsafe_allow_html=True)
            try:
                with open(file_path, "rb") as f:
                    file_bytes = f.read()
                cols[2].download_button(
                    label="📥",
                    data=file_bytes,
                    file_name=fname,
                    mime="application/json",
                    help=f"Download {fname}"
                )
            except Exception as e:
                cols[2].markdown(f"<span style='color:red'>Not found</span>", unsafe_allow_html=True)
