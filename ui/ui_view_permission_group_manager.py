import streamlit as st
from utils import load_json, save_json

def normalize_view_permission_groups(view_perm_groups):
    """Normalize legacy format of view permission groups."""
    norm = {}
    if isinstance(view_perm_groups, dict) and "view_permission_groups" in view_perm_groups:
        legacy = view_perm_groups["view_permission_groups"]
        for entry in legacy:
            group = entry.get("permission_group", "")
            view = entry.get("view_name", "")
            if isinstance(group, list):
                group = tuple(group)  # Convert the list to a tuple
            if group and view:
                if group not in norm:
                    norm[group] = []
                norm[group].append(view)
    return norm

def handle_form_submission(view_perm_groups, view_perm_groups_file, ui_views):
    """Handle form submission for adding or editing view permission groups."""
    with st.form("view_perm_group_form", clear_on_submit=True):
        group_name = st.text_input("Permission Group Name", value=st.session_state.get("edit_view_perm_group", ("", []))[0])
        selected_views = st.multiselect("Select Views", options=list(ui_views.keys()), default=st.session_state.get("edit_view_perm_group", ("", []))[1])
        save_btn = st.form_submit_button("💾", help="Save View Permission Group")
        cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
        if save_btn and group_name and selected_views:
            view_perm_groups[group_name] = selected_views
            save_json(view_perm_groups_file, view_perm_groups)
            st.session_state["edit_view_perm_group"] = None
            st.success("View permission group saved.")
            st.rerun()
        if cancel_btn:
            st.session_state["edit_view_perm_group"] = None
            st.rerun()

def display_view_permission_groups(view_perm_groups, view_perm_groups_file):
    """Display the grid of view permission groups with edit and delete options."""
    st.subheader("UI View Permission Groups Grid")
    rows = list(view_perm_groups.items())
    header = ["Group Name", "Views", "Edit", "Delete"]
    header_cols = st.columns([3, 5, 1, 1])
    for i, h in enumerate(header):
        header_cols[i].markdown(f"**{h}**")
    for idx, (group, views) in enumerate(rows):
        views_str = ', '.join(str(v) for v in views) if isinstance(views, (list, tuple)) else str(views)
        cols = st.columns([3, 5, 1, 1])
        cols[0].markdown(f"<div style='width:100%'>{group}</div>", unsafe_allow_html=True)
        cols[1].markdown(f"<div style='width:100%'>{views_str}</div>", unsafe_allow_html=True)
        if cols[2].button("✏️", key=f"view_perm_group_edit_{idx}", help="Edit"):
            st.session_state["edit_view_perm_group"] = (group, views if isinstance(views, list) else [views])
            st.rerun()
        if cols[3].button("🗑️", key=f"view_perm_group_delete_{idx}", help="Delete"):
            del view_perm_groups[group]
            save_json(view_perm_groups_file, view_perm_groups)
            st.success("View permission group deleted.")
            st.rerun()

def ui_view_permission_group_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .stTextInput > div > input, .stSelectbox > div > div, .stMultiSelect > div > div {
            width: 150px !important;  /* Adjusted width for all controls */
            display: inline-block;  /* Ensure controls appear in a single row */
        }
        .stButton > button {
            width: 50px !important;  /* Adjusted width for buttons */
            display: inline-block;  /* Align buttons in the same row */
        }
        </style>
    """, unsafe_allow_html=True)

    with st.container():
        st.header("4-UI View Permission Group Manager")
        view_perm_groups_file = "resources/ui-views-permission-groups.json"
        ui_views_file = "resources/ui-views.json"
        view_perm_groups = load_json(view_perm_groups_file, {})
        ui_views = load_json(ui_views_file, {})

        # Normalize Data
        view_perm_groups = normalize_view_permission_groups(view_perm_groups)

        # Handle Form Submission
        handle_form_submission(view_perm_groups, view_perm_groups_file, ui_views)

        # Display View Permission Groups
        display_view_permission_groups(view_perm_groups, view_perm_groups_file)
