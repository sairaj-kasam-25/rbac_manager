import streamlit as st
from utils import load_json, save_json

def role_module_access_mappings_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput, .full-width-section .stSelectbox, .full-width-section .stMultiSelect {width: 100% !important;}
        .missing-value {color: red; font-weight: bold;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("7-User Roles UI API Mappings")
        mappings_file = "resources/role-module-access-mappings.json"
        roles_file = "resources/ui-user-roles.json"
        modules_file = "resources/ui-access-modules.json"
        ui_view_perm_groups_file = "resources/ui-views-permission-groups.json"
        api_perm_groups_file = "resources/api-permission-groups.json"

        # Load all data
        roles_data = load_json(roles_file, {})
        modules_data = load_json(modules_file, {})
        ui_view_perm_groups_data = load_json(ui_view_perm_groups_file, {})
        api_perm_groups_data = load_json(api_perm_groups_file, {})
        mappings_data = load_json(mappings_file, {})
        mappings = mappings_data.get("mappings", [])

        # Prepare options
        role_options = [r.get("name", "") for r in roles_data.get("user_roles", [])]
        module_options = [m.get("app_name", "") for m in modules_data.get("app_access", [])]
        # Fix: extract view_name from view_permission_groups list
        ui_view_permission_groups_list = ui_view_perm_groups_data.get("view_permission_groups", [])
        ui_view_perm_group_options = [v.get("view_name", "") for v in ui_view_permission_groups_list if v.get("view_name")]
        api_perm_group_options = list(api_perm_groups_data.keys()) if isinstance(api_perm_groups_data, dict) else []

        # --- Edit/Delete State ---
        if "edit_mapping" not in st.session_state:
            st.session_state["edit_mapping"] = None
        edit_mapping = st.session_state["edit_mapping"]

        # --- Form ---
        def filter_defaults(defaults, options):
            return [v for v in defaults if v in options]
        with st.form("role_module_access_mapping_form", clear_on_submit=True):
            role = st.selectbox("Role", options=role_options, index=role_options.index(edit_mapping[0]) if edit_mapping else 0)
            modules_default = filter_defaults(edit_mapping[1] if edit_mapping else [], module_options)
            ui_view_permission_groups_default = filter_defaults(edit_mapping[2] if edit_mapping else [], ui_view_perm_group_options)
            api_permission_groups_default = filter_defaults(edit_mapping[3] if edit_mapping else [], api_perm_group_options)
            modules = st.multiselect("Modules", options=module_options, default=modules_default)
            ui_view_permission_groups = st.multiselect("UI View Permission Groups", options=ui_view_perm_group_options, default=ui_view_permission_groups_default)
            api_permission_groups = st.multiselect("API Permission Groups", options=api_perm_group_options, default=api_permission_groups_default)
            save_btn = st.form_submit_button("💾", help="Save Mapping")
            cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if save_btn and role:
                # Remove any existing mapping for this role
                mappings = [m for m in mappings if m.get("role") != role]
                mappings.append({
                    "role": role,
                    "modules": modules,
                    "ui_view_permission_groups": ui_view_permission_groups,
                    "api_permission_groups": api_permission_groups
                })
                save_json(mappings_file, {"mappings": mappings})
                st.session_state["edit_mapping"] = None
                st.success("Mapping saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_mapping"] = None
                st.rerun()

        # --- Grid Display ---
        st.subheader("Role-Module-Access Mappings Grid")
        header = ["Role", "Modules", "UI View Permission Groups", "API Permission Groups", "Edit", "Delete"]
        header_cols = st.columns([2,4,3,3,1,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, mapping in enumerate(mappings):
            role = mapping.get("role", "")
            # Helper to format values with missing check
            def format_values(values, valid_options):
                formatted = []
                for v in values:
                    if v in valid_options:
                        formatted.append(v)
                    else:
                        formatted.append(f"<span class='missing-value'>{v} (not exists)</span>")
                return ', '.join(formatted)
            modules_str = format_values(mapping.get("modules", []), module_options)
            ui_view_permission_groups_str = format_values(mapping.get("ui_view_permission_groups", []), ui_view_perm_group_options)
            api_permission_groups_str = format_values(mapping.get("api_permission_groups", []), api_perm_group_options)
            cols = st.columns([2,4,3,3,1,1])
            cols[0].markdown(f"<div style='width:100%'>{role}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{modules_str}</div>", unsafe_allow_html=True)
            cols[2].markdown(f"<div style='width:100%'>{ui_view_permission_groups_str}</div>", unsafe_allow_html=True)
            cols[3].markdown(f"<div style='width:100%'>{api_permission_groups_str}</div>", unsafe_allow_html=True)
            # For edit, only pass values that exist in options
            edit_modules = filter_defaults(mapping.get("modules", []), module_options)
            edit_ui_view_permission_groups = filter_defaults(mapping.get("ui_view_permission_groups", []), ui_view_perm_group_options)
            edit_api_permission_groups = filter_defaults(mapping.get("api_permission_groups", []), api_perm_group_options)
            if cols[4].button("✏️", key=f"mapping_edit_{idx}", help="Edit"):
                st.session_state["edit_mapping"] = [role, edit_modules, edit_ui_view_permission_groups, edit_api_permission_groups]
                st.rerun()
            if cols[5].button("🗑️", key=f"mapping_delete_{idx}", help="Delete"):
                mappings = [m for m in mappings if m.get("role") != role]
                save_json(mappings_file, {"mappings": mappings})
                st.success("Mapping deleted.")
                st.rerun()
