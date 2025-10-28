import streamlit as st
import json
from utils import load_json, save_json
from abac.validation import is_valid_condition
ui_routes_file = "resources/ui-routes.json"


def _load_ui_routes():
    data = load_json(ui_routes_file, {})
    return data.get("pages", []) if isinstance(data, dict) else []


def _persist_ui_routes(pages: list):
    save_json(ui_routes_file, {"pages": pages})


def _render_ui_rows(pages: list):
    rows = []
    for p in pages:
        for s in p.get("sections", []):
            actions_list = []
            for a in s.get("actions", []):
                if isinstance(a, dict):
                    actions_list.append(a.get("name", ""))
                else:
                    actions_list.append(str(a))
            row = {
                "page_name": p.get("page_name", ""),
                "display_name": p.get("display_name", ""),
                "route_name": p.get("route_name", ""),
                "section_name": s.get("section_name", ""),
                "actions": ", ".join(actions_list),
            }
            rows.append(row)
    page_size = 6
    total_pages = (len(rows) - 1) // page_size + 1 if rows else 1
    page = st.session_state.get("ui_routes_page", 1)
    if total_pages > 1:
        col_pag1, col_pag2, col_pag3, col_pag4, _ = st.columns([2, 2, 2, 1, 1])
        start_idx = (page - 1) * page_size + 1 if rows else 0
        end_idx = min(page * page_size, len(rows))
        col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(rows)}</span>", unsafe_allow_html=True)
        page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages + 1)), index=page - 1, label_visibility="collapsed", key="ui_routes_page_select")
        prev_clicked = col_pag3.button("<", key="ui_routes_prev")
        next_clicked = col_pag4.button(">", key="ui_routes_next")
        if prev_clicked and page > 1:
            st.session_state["ui_routes_page"] = page - 1
            st.rerun()
        if next_clicked and page < total_pages:
            st.session_state["ui_routes_page"] = page + 1
            st.rerun()
        if page != page_select:
            st.session_state["ui_routes_page"] = page_select
            st.rerun()
    start = (page - 1) * page_size
    end = start + page_size
    header = ["Page Name", "Display Name", "Route Name", "Section Name", "Actions", "Edit", "Del"]
    header_cols = st.columns([2, 3, 3, 3, 3, 1, 1])
    for i, h in enumerate(header):
        header_cols[i].markdown(f"**{h}**")
    for idx, row in enumerate(rows[start:end]):
        cols = st.columns([2, 3, 3, 3, 3, 1, 1])
        cols[0].markdown(row["page_name"])
        cols[1].markdown(row["display_name"])
        cols[2].markdown(row["route_name"])
        cols[3].markdown(row["section_name"])
        cols[4].markdown(row["actions"])
        if cols[5].button("✏️", help="Edit", key=f"ui_edit_{start+idx}"):
            st.session_state["edit_ui_route"] = [row["page_name"], row["display_name"], row["route_name"], row["section_name"], row["actions"]]
            st.rerun()
        if cols[6].button("🗑️", help="Delete", key=f"ui_delete_{start+idx}"):
            page_obj = next((p for p in pages if p.get("page_name") == row["page_name"]), None)
            if page_obj:
                section_obj = next((s for s in page_obj["sections"] if s.get("section_name") == row["section_name"]), None)
                if section_obj:
                    page_obj["sections"].remove(section_obj)
                    if not page_obj["sections"]:
                        pages.remove(page_obj)
                    _persist_ui_routes(pages)
                    st.success("Section deleted.")
                    st.session_state["edit_ui_route"] = None
                    st.rerun()


def ui_routes_manager():
    st.header("1-UI Routes Management")
    pages = _load_ui_routes()
    edit_ui_route = st.session_state.get("edit_ui_route", None)
    with st.form("ui_routes_form_main", clear_on_submit=True):
        col1, col2, col3 = st.columns([2, 2, 2])
        with col1:
            page_name = st.text_input("Page Name", value=edit_ui_route[0] if edit_ui_route else "")
            display_name = st.text_input("Display Name", value=edit_ui_route[1] if edit_ui_route else "")
        with col2:
            route_name = st.text_input("Route Name", value=edit_ui_route[2] if edit_ui_route else "")
            section_name = st.text_input("Section Name", value=edit_ui_route[3] if edit_ui_route else "")
        with col3:
            # existing edit_ui_route[4] may be comma-separated string or list of action objects
            default_actions = ""
            existing_action_conditions = {}
            if edit_ui_route:
                val = edit_ui_route[4]
                if isinstance(val, str):
                    default_actions = val
                elif isinstance(val, list):
                    names = []
                    for a in val:
                        if isinstance(a, dict):
                            names.append(a.get("name"))
                            if a.get("condition") is not None:
                                existing_action_conditions[a.get("name")] = a.get("condition")
                        else:
                            names.append(str(a))
                    default_actions = ", ".join([n for n in names if n])
            actions_str = st.text_input("Actions (comma separated)", value=default_actions)
            st.markdown("<small>Optional: provide a JSON map of action -> condition below (leave blank for none)</small>", unsafe_allow_html=True)
            action_conditions_text = st.text_area("Action Conditions (JSON)", value=json.dumps(existing_action_conditions, indent=2) if existing_action_conditions else "", height=120)
            add_btn = st.form_submit_button("💾", "Save UI Route Section")
            cancel_btn = st.form_submit_button("❌", "Cancel Edit")
        if add_btn and page_name and display_name and route_name and section_name:
            actions = [a.strip() for a in actions_str.split(",") if a.strip()]
            parsed_action_conditions = {}
            if action_conditions_text and action_conditions_text.strip():
                try:
                    parsed_action_conditions = json.loads(action_conditions_text)
                except Exception as e:
                    st.error(f"Invalid action conditions JSON: {e}")
                    parsed_action_conditions = {}
                else:
                    if isinstance(parsed_action_conditions, dict):
                        for k, v in list(parsed_action_conditions.items()):
                            ok, msg = is_valid_condition(v)
                            if not ok:
                                st.error(f"Action '{k}' condition invalid: {msg}")
                                parsed_action_conditions.pop(k, None)
            actions_objs = []
            for a in actions:
                cond = parsed_action_conditions.get(a) if isinstance(parsed_action_conditions, dict) else None
                actions_objs.append({"name": a, "condition": cond, "permission_group": None})
            page_obj = next((p for p in pages if p.get("page_name") == page_name), None)
            if not page_obj:
                page_obj = {
                    "page_name": page_name,
                    "display_name": display_name,
                    "route_name": route_name,
                    "sections": [],
                }
                pages.append(page_obj)
            else:
                page_obj["display_name"] = display_name
                page_obj["route_name"] = route_name
            section_obj = next((s for s in page_obj["sections"] if s.get("section_name") == section_name), None)
            if section_obj:
                section_obj["actions"] = actions_objs
            else:
                page_obj["sections"].append({"section_name": section_name, "actions": actions_objs})
            _persist_ui_routes(pages)
            st.session_state["edit_ui_route"] = None
            st.success("UI Route section saved.")
            st.rerun()
        if cancel_btn:
            st.session_state["edit_ui_route"] = None
            st.rerun()
    _render_ui_rows(pages)