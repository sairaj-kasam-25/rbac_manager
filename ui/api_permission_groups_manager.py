import streamlit as st
from utils import load_json, save_json
from collections import OrderedDict
PERMISSION_GROUPS_FILE = "resources/api-permission-groups.json"
API_ROUTES_FILE = "resources/api-routes.json"
def api_permission_groups_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput, .full-width-section .stSelectbox, .full-width-section .stMultiSelect {width: 100% !important;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("2-API Permission Groups Manager")
        permission_groups_file = "resources/api-permission-groups.json"
        api_routes_file = "resources/api-routes.json"
        permission_groups = load_json(permission_groups_file, {})
        api_data = load_json(api_routes_file, {})
        api_routes = api_data.get("routes", {})
        modules = api_data.get("modules", [])

        # --- Edit/Delete State ---
        if "edit_api_perm_group" not in st.session_state:
            st.session_state["edit_api_perm_group"] = None
        edit_api_perm_group = st.session_state["edit_api_perm_group"]

        # --- Form ---
        with st.form("api_perm_group_form", clear_on_submit=True):
            group_name = st.text_input("Permission Group Name", value=edit_api_perm_group[0] if edit_api_perm_group else "")
            selected_routes = st.multiselect("Select Routes", options=list(api_routes.keys()), default=edit_api_perm_group[1] if edit_api_perm_group else [])
            save_btn = st.form_submit_button("💾", help="Save Permission Group")
            cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if save_btn and group_name and selected_routes:
                permission_groups[group_name] = selected_routes
                save_json(permission_groups_file, permission_groups)
                st.session_state["edit_api_perm_group"] = None
                st.success("Permission group saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_api_perm_group"] = None
                st.rerun()

        # --- Grid Display ---
        st.subheader("API Permission Groups Grid")
        rows = list(permission_groups.items())
        header = ["Group Name", "Routes", "Edit", "Delete"]
        header_cols = st.columns([3,5,1,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, (group, routes) in enumerate(rows):
            cols = st.columns([3,5,1,1])
            cols[0].markdown(f"<div style='width:100%'>{group}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{', '.join(routes)}</div>", unsafe_allow_html=True)
            if cols[2].button("✏️", key=f"api_perm_group_edit_{idx}", help="Edit"):
                st.session_state["edit_api_perm_group"] = (group, routes)
                st.rerun()
            if cols[3].button("🗑️", key=f"api_perm_group_delete_{idx}", help="Delete"):
                del permission_groups[group]
                save_json(permission_groups_file, permission_groups)
                st.success("Permission group deleted.")
                st.rerun()