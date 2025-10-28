import streamlit as st
from utils import load_json, save_json

def ui_views_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput, .full-width-section .stSelectbox, .full-width-section .stMultiSelect {width: 100% !important;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("3-UI Views Manager")
        views_file = "resources/ui-views.json"
        views = load_json(views_file, {})

        # --- Edit/Delete State ---
        if "edit_ui_view" not in st.session_state:
            st.session_state["edit_ui_view"] = None
        edit_ui_view = st.session_state["edit_ui_view"]

        # --- Form ---
        with st.form("ui_view_form", clear_on_submit=True):
            view_id = st.text_input("View ID", value=edit_ui_view[0] if edit_ui_view else "")
            display_name = st.text_input("Display Name", value=edit_ui_view[1] if edit_ui_view else "")
            save_btn = st.form_submit_button("💾", help="Save UI View")
            cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if save_btn and view_id and display_name:
                # Save as list of dicts for compatibility
                if "views" in views and isinstance(views["views"], list):
                    # Remove any existing entry with same view_id
                    views["views"] = [v for v in views["views"] if v.get("view_name") != view_id]
                    views["views"].append({"view_name": view_id, "displayname": display_name})
                else:
                    views["views"] = [{"view_name": view_id, "displayname": display_name}]
                save_json(views_file, views)
                st.session_state["edit_ui_view"] = None
                st.success("UI View saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_ui_view"] = None
                st.rerun()

        # --- Grid Display ---
        st.subheader("UI Views Grid")
        rows = views.get("views", [])
        header = ["View ID", "Display Name", "Edit", "Delete"]
        header_cols = st.columns([3,5,1,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, data in enumerate(rows):
            view_name = data.get("view_name", "") if isinstance(data, dict) else str(data)
            displayname = data.get("displayname", "") if isinstance(data, dict) else ""
            cols = st.columns([3,5,1,1])
            cols[0].markdown(f"<div style='width:100%'>{view_name}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{displayname}</div>", unsafe_allow_html=True)
            if cols[2].button("✏️", key=f"ui_view_edit_{idx}", help="Edit"):
                st.session_state["edit_ui_view"] = (view_name, displayname)
                st.rerun()
            if cols[3].button("🗑️", key=f"ui_view_delete_{idx}", help="Delete"):
                # Remove from list
                views["views"] = [v for v in views["views"] if v.get("view_name") != view_name]
                save_json(views_file, views)
                st.success("UI View deleted.")
                st.rerun()
