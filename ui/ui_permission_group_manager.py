import streamlit as st
from utils import load_json, save_json

def ui_permission_group_manager():
    st.markdown("""
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput, .full-width-section .stSelectbox, .full-width-section .stMultiSelect {width: 100% !important;}
        </style>
    """, unsafe_allow_html=True)
    with st.container():
        st.header("2-UI Permission Group Manager")
        ui_permission_groups_file = "resources/ui-permission-groups.json"
        ui_routes_file = "resources/ui-routes.json"
        ui_permission_groups = load_json(ui_permission_groups_file, {})
        ui_routes = load_json(ui_routes_file, {})
        ui_pages = ui_routes.get("pages", [])

        # --- Edit/Delete State ---
        if "ui_perm_selected_page" not in st.session_state:
            st.session_state["ui_perm_selected_page"] = None
        if "ui_perm_selected_section" not in st.session_state:
            st.session_state["ui_perm_selected_section"] = None
        if "ui_perm_selected_actions" not in st.session_state:
            st.session_state["ui_perm_selected_actions"] = []
        edit_ui_perm = st.session_state.get("edit_ui_perm", None)

        if edit_ui_perm:
            st.session_state["ui_perm_selected_page"] = edit_ui_perm[1]
            st.session_state["ui_perm_selected_section"] = edit_ui_perm[2]
            st.session_state["ui_perm_selected_actions"] = edit_ui_perm[3]

        # --- Dynamic Dropdown Logic (OUTSIDE FORM) ---
        page_names = [p["page_name"] for p in ui_pages]
        selected_page = st.session_state["ui_perm_selected_page"] or (edit_ui_perm[1] if edit_ui_perm else (page_names[0] if page_names else ""))
        page_name = st.selectbox("Page Name", options=page_names, index=page_names.index(selected_page) if selected_page in page_names else 0, key="ui_perm_page_selectbox_out")
        if page_name != st.session_state["ui_perm_selected_page"]:
            st.session_state["ui_perm_selected_page"] = page_name
            # Reset section and actions when page changes
            sections = next((p["sections"] for p in ui_pages if p["page_name"] == page_name), [])
            section_names = [s["section_name"] for s in sections]
            st.session_state["ui_perm_selected_section"] = section_names[0] if section_names else ""
            st.session_state["ui_perm_selected_actions"] = []
            st.rerun()
        sections = next((p["sections"] for p in ui_pages if p["page_name"] == page_name), [])
        section_names = [s["section_name"] for s in sections]
        selected_section = st.session_state["ui_perm_selected_section"] or (edit_ui_perm[2] if edit_ui_perm else (section_names[0] if section_names else ""))
        section_name = st.selectbox("Section Name", options=section_names, index=section_names.index(selected_section) if selected_section in section_names else 0, key="ui_perm_section_selectbox_out")
        if section_name != st.session_state["ui_perm_selected_section"]:
            st.session_state["ui_perm_selected_section"] = section_name
            # Reset actions when section changes
            actions_list = next((s["actions"] for s in sections if s["section_name"] == section_name), [])
            st.session_state["ui_perm_selected_actions"] = []
            st.rerun()
        actions_list = next((s["actions"] for s in sections if s["section_name"] == section_name), [])
        selected_actions = st.session_state["ui_perm_selected_actions"] or (edit_ui_perm[3] if edit_ui_perm else [])
        actions_selected = st.multiselect("Actions", options=actions_list, default=selected_actions, key="ui_perm_actions_multiselect_out")
        st.session_state["ui_perm_selected_actions"] = actions_selected

        # --- Form ---
        page_names = [p["page_name"] for p in ui_pages]
        selected_page = st.session_state["ui_perm_selected_page"] or (edit_ui_perm[1] if edit_ui_perm else (page_names[0] if page_names else ""))
        sections = next((p["sections"] for p in ui_pages if p["page_name"] == selected_page), [])
        section_names = [s["section_name"] for s in sections]
        selected_section = st.session_state["ui_perm_selected_section"] or (edit_ui_perm[2] if edit_ui_perm else (section_names[0] if section_names else ""))
        actions_list = next((s["actions"] for s in sections if s["section_name"] == selected_section), [])
        selected_actions = st.session_state["ui_perm_selected_actions"] or (edit_ui_perm[3] if edit_ui_perm else [])

        with st.form("ui_perm_group_form", clear_on_submit=True):
            perm_group_name = st.text_input("Permission Group Name", value=edit_ui_perm[0] if edit_ui_perm else "")
            save_btn = st.form_submit_button("💾", help="Save UI Permission Group")
            cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if save_btn and perm_group_name and page_name and section_name and actions_selected:
                key = perm_group_name
                if key not in ui_permission_groups:
                    ui_permission_groups[key] = {"pages": []}
                # Remove any existing entry for this group/page/section
                group_pages = ui_permission_groups[key]["pages"]
                group_pages = [pg for pg in group_pages if not (pg["page_name"] == page_name and any(sec["section_name"] == section_name for sec in pg["sections"]))]
                # Add new entry
                group_pages.append({
                    "page_name": page_name,
                    "sections": [{"section_name": section_name, "actions": actions_selected}]
                })
                ui_permission_groups[key]["pages"] = group_pages
                save_json(ui_permission_groups_file, ui_permission_groups)
                st.session_state["edit_ui_perm"] = None
                st.session_state["ui_perm_selected_page"] = None
                st.session_state["ui_perm_selected_section"] = None
                st.session_state["ui_perm_selected_actions"] = []
                st.success("Permission group saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_ui_perm"] = None
                st.session_state["ui_perm_selected_page"] = None
                st.session_state["ui_perm_selected_section"] = None
                st.session_state["ui_perm_selected_actions"] = []
                st.rerun()

        # --- Grid Display ---
        st.subheader("UI Permission Groups Grid")
        grid_rows = []
        for perm_group, data in ui_permission_groups.items():
            for pg in data.get("pages", []):
                for sec in pg.get("sections", []):
                    grid_rows.append({
                        "permission_group": perm_group,
                        "page_name": pg["page_name"],
                        "section_name": sec["section_name"],
                        "actions": ", ".join(sec["actions"])
                    })
        page_size = 6
        total_pages = (len(grid_rows) - 1) // page_size + 1 if grid_rows else 1
        page = st.session_state.get("ui_perm_page", 1)
        if total_pages > 1:
            col_pag1, col_pag2, col_pag3, col_pag4, col_pag5 = st.columns([2,2,2,1,1])
            start_idx = (page - 1) * page_size + 1 if grid_rows else 0
            end_idx = min(page * page_size, len(grid_rows))
            col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(grid_rows)}</span>", unsafe_allow_html=True)
            page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages+1)), index=page-1, label_visibility="collapsed", key="ui_perm_page_select")
            prev_clicked = col_pag3.button("<", key="ui_perm_prev")
            next_clicked = col_pag4.button(">", key="ui_perm_next")
            if prev_clicked and page > 1:
                st.session_state["ui_perm_page"] = page - 1
                st.rerun()
            if next_clicked and page < total_pages:
                st.session_state["ui_perm_page"] = page + 1
                st.rerun()
            if page != page_select:
                st.session_state["ui_perm_page"] = page_select
                st.rerun()
        start = (page - 1) * page_size
        end = start + page_size
        header = ["Permission Group", "Page Name", "Section Name", "Actions", "Edit", "Delete"]
        header_cols = st.columns([2,2,2,3,1,1])
        for i, h in enumerate(header):
            header_cols[i].markdown(f"**{h}**")
        for idx, row in enumerate(grid_rows[start:end]):
            cols = st.columns([2,2,2,3,1,1])
            cols[0].markdown(f"<div style='width:100%'>{row['permission_group']}</div>", unsafe_allow_html=True)
            cols[1].markdown(f"<div style='width:100%'>{row['page_name']}</div>", unsafe_allow_html=True)
            cols[2].markdown(f"<div style='width:100%'>{row['section_name']}</div>", unsafe_allow_html=True)
            cols[3].markdown(f"<div style='width:100%'>{row['actions']}</div>", unsafe_allow_html=True)
            if cols[4].button("✏️", key=f"ui_perm_edit_{start+idx}", help="Edit"):
                st.session_state["edit_ui_perm"] = [row['permission_group'], row['page_name'], row['section_name'], row['actions'].split(", ")]
                st.rerun()
            if cols[5].button("🗑️", key=f"ui_perm_delete_{start+idx}", help="Delete"):
                group = row['permission_group']
                page_name = row['page_name']
                section_name = row['section_name']
                if group in ui_permission_groups:
                    group_pages = ui_permission_groups[group]["pages"]
                    for pg in group_pages:
                        if pg["page_name"] == page_name:
                            pg["sections"] = [s for s in pg["sections"] if s["section_name"] != section_name]
                    ui_permission_groups[group]["pages"] = [pg for pg in group_pages if pg["sections"]]
                    if not ui_permission_groups[group]["pages"]:
                        del ui_permission_groups[group]
                    save_json(ui_permission_groups_file, ui_permission_groups)
                    st.session_state["edit_ui_perm"] = None
                    st.success("Permission group record deleted.")
                    st.rerun()
