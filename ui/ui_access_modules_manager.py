import streamlit as st
from utils import load_json, save_json

def ui_access_modules_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput, .full-width-section .stSelectbox {width: 100% !important;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("5-Access Modules Management")
        modules_file = "resources/ui-access-modules.json"
        modules_data = load_json(modules_file, {})
        modules = modules_data.get("app_access", [])

        # --- Edit/Delete State ---
        if "edit_access_module" not in st.session_state:
            st.session_state["edit_access_module"] = None
        edit_access_module = st.session_state["edit_access_module"]

        # --- Form ---
        with st.form("access_module_form", clear_on_submit=True):
            app_name = st.text_input("App Name", value=edit_access_module[0] if edit_access_module else "")
            app_title = st.text_input("App Title", value=edit_access_module[1] if edit_access_module else "")
            save_btn = st.form_submit_button("💾", help="Save Access Module")
            cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if save_btn and app_name and app_title:
                # Remove any existing entry with same app_name
                modules = [m for m in modules if m.get("app_name") != app_name]
                modules.append({"app_name": app_name, "app_title": app_title})
                save_json(modules_file, {"app_access": modules})
                st.session_state["edit_access_module"] = None
                st.success("Access module saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_access_module"] = None
                st.rerun()

        # --- Grid Display ---
        st.subheader("Access Modules Grid")
        header = ["App Name", "App Title", "Edit", "Delete"]
        header_cols = st.columns([3,5,1,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, module in enumerate(modules):
            app_name = module.get("app_name", "")
            app_title = module.get("app_title", "")
            cols = st.columns([3,5,1,1])
            cols[0].markdown(f"<div style='width:100%'>{app_name}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{app_title}</div>", unsafe_allow_html=True)
            if cols[2].button("✏️", key=f"access_module_edit_{idx}", help="Edit"):
                st.session_state["edit_access_module"] = (app_name, app_title)
                st.rerun()
            if cols[3].button("🗑️", key=f"access_module_delete_{idx}", help="Delete"):
                modules = [m for m in modules if m.get("app_name") != app_name]
                save_json(modules_file, {"app_access": modules})
                st.success("Access module deleted.")
                st.rerun()
