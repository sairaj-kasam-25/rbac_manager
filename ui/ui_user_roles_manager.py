import streamlit as st
from utils import load_json, save_json

def ui_user_roles_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput {width: 100% !important;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("6-User Roles Management")
        roles_file = "resources/ui-user-roles.json"
        roles_data = load_json(roles_file, {})
        roles = roles_data.get("user_roles", [])

        # --- Edit/Delete State ---
        if "edit_user_role" not in st.session_state:
            st.session_state["edit_user_role"] = None
        edit_user_role = st.session_state["edit_user_role"]

        # --- Form ---
        with st.form("user_role_form", clear_on_submit=True):
            name = st.text_input("Role Name (ID)", value=edit_user_role[0] if edit_user_role else "")
            displayname = st.text_input("Display Name", value=edit_user_role[1] if edit_user_role else "")
            description = st.text_input("Description", value=edit_user_role[2] if edit_user_role else "")
            save_btn = st.form_submit_button("💾", help="Save User Role")
            cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if save_btn and name and displayname and description:
                # Remove any existing entry with same name
                roles = [r for r in roles if r.get("name") != name]
                roles.append({"name": name, "displayname": displayname, "description": description})
                save_json(roles_file, {"user_roles": roles})
                st.session_state["edit_user_role"] = None
                st.success("User role saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_user_role"] = None
                st.rerun()

        # --- Grid Display ---
        st.subheader("User Roles Grid")
        header = ["Role Name (ID)", "Display Name", "Description", "Edit", "Delete"]
        header_cols = st.columns([2,3,5,1,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, role in enumerate(roles):
            name = role.get("name", "")
            displayname = role.get("displayname", "")
            description = role.get("description", "")
            cols = st.columns([2,3,5,1,1])
            cols[0].markdown(f"<div style='width:100%'>{name}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{displayname}</div>", unsafe_allow_html=True)
            cols[2].markdown(f"<div style='width:100%'>{description}</div>", unsafe_allow_html=True)
            if cols[3].button("✏️", key=f"user_role_edit_{idx}", help="Edit"):
                st.session_state["edit_user_role"] = (name, displayname, description)
                st.rerun()
            if cols[4].button("🗑️", key=f"user_role_delete_{idx}", help="Delete"):
                roles = [r for r in roles if r.get("name") != name]
                save_json(roles_file, {"user_roles": roles})
                st.success("User role deleted.")
                st.rerun()
