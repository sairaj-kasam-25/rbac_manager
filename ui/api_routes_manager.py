import streamlit as st
import json
from utils import load_json, save_json
from abac.validation import is_valid_condition
from collections import OrderedDict
API_ROUTES_FILE = "resources/api-routes.json"


def _load_api_file() -> dict:
    raw = load_json(API_ROUTES_FILE, OrderedDict())
    if isinstance(raw, dict) and "api-routes" in raw:
        api_routes = {}
        for proj in raw.get("api-routes", []):
            for k, v in (proj.get("routes") or {}).items():
                api_routes[k] = v
        return api_routes
    return raw.get("routes", {}) if isinstance(raw, dict) else {}


def _persist_api_routes(api_routes: dict):
    raw = load_json(API_ROUTES_FILE, OrderedDict())
    if isinstance(raw, dict) and "api-routes" in raw:
        if raw.get("api-routes"):
            raw["api-routes"][0]["routes"] = api_routes
            save_json(API_ROUTES_FILE, raw)
            return
        save_json(API_ROUTES_FILE, {"api-routes": [{"api-projectid": "paas-be", "routes": api_routes}]})
        return
    save_json(API_ROUTES_FILE, {"routes": api_routes, "modules": []})


def _route_to_str(v):
    if isinstance(v, list):
        return ", ".join([(it.get("path") if isinstance(it, dict) else str(it)) for it in v])
    if isinstance(v, dict):
        return v.get("path", "")
    return str(v)


def _render_routes_table(api_routes: dict):
    if not api_routes:
        st.info("No API routes defined yet.")
        return
    st.subheader("Current API Routes")
    api_routes_filter = st.text_input("Filter routes", value=st.session_state.get("api_routes_filter", ""), key="api_routes_filter_box")
    st.session_state["api_routes_filter"] = api_routes_filter
    table_data = [(k, v) for k, v in api_routes.items() if api_routes_filter.lower() in k.lower() or api_routes_filter.lower() in _route_to_str(v).lower()]
    page_size = 6
    total_pages = (len(table_data) - 1) // page_size + 1 if table_data else 1
    page = st.session_state.get("api_routes_page", 1)
    if total_pages > 1:
        col_pag1, col_pag2, _, _, _ = st.columns([2, 2, 2, 1, 1])
        start_idx = (page - 1) * page_size + 1 if table_data else 0
        end_idx = min(page * page_size, len(table_data))
        col_pag1.markdown(f"<span style='color:gray;font-size:14px;'>{start_idx}-{end_idx} of {len(table_data)}</span>", unsafe_allow_html=True)
        page_select = col_pag2.selectbox("Page", options=list(range(1, total_pages + 1)), index=page - 1, label_visibility="collapsed", key="api_routes_page_select")
        if page != page_select:
            st.session_state["api_routes_page"] = page_select
            st.rerun()
    if st.session_state.get("api_routes_filter_last", None) != api_routes_filter:
        st.session_state["api_routes_page"] = 1
        st.session_state["api_routes_filter_last"] = api_routes_filter
        st.rerun()
    start = (page - 1) * page_size
    end = start + page_size
    for k, v in table_data[start:end]:
        cols = st.columns([3, 5, 1, 1])
        cols[0].markdown(f"<div style='width:100%'>{k}</div>", unsafe_allow_html=True)
        cols[1].markdown(f"<div style='width:100%'>{_route_to_str(v)}</div>", unsafe_allow_html=True)
        if cols[2].button("✏️", key=f"edit_route_{k}", help="Edit"):
            st.session_state["edit_route"] = (k, v)
            st.rerun()
        if cols[3].button("🗑️", key=f"delete_route_{k}", help="Delete"):
            api_routes.pop(k, None)
            _persist_api_routes(api_routes)
            st.session_state["edit_route"] = None
            st.success("API Route deleted.")
            st.rerun()


def api_routes_manager():
    st.markdown(
        """
        <style>
        .full-width-section > div[data-testid='stHorizontalBlock'] {width: 100% !important;}
        .full-width-section .stColumn {flex: 1 1 0 !important; min-width: 0 !important;}
        .full-width-section .stTextInput, .full-width-section .stSelectbox, .full-width-section .stMultiSelect {width: 100% !important;}
        </style>
    """,
        unsafe_allow_html=True,
    )
    with st.container():
        st.header("1-API Routes Management")
        api_routes = _load_api_file()
        edit_route = st.session_state.get("edit_route", None)
        with st.form("api_routes_form_main", clear_on_submit=True):
            col1, col2, col3 = st.columns([3, 5, 2])
            with col1:
                route_name = st.text_input("Route Name", value=edit_route[0] if edit_route else "")
            with col2:
                # show first normalized path if existing value is list/dict
                existing_endpoint = ""
                existing_method = ""
                existing_match = "exact"
                existing_condition = None
                if edit_route:
                    v = edit_route[1]
                    if isinstance(v, list):
                        first = v[0] if v else None
                        if isinstance(first, dict):
                            existing_endpoint = first.get("path") or ""
                            existing_method = first.get("method") or ""
                            existing_match = first.get("match", "exact")
                            existing_condition = first.get("condition")
                        else:
                            existing_endpoint = first or ""
                    elif isinstance(v, dict):
                        existing_endpoint = v.get("path", "")
                        existing_method = v.get("method") or ""
                        existing_match = v.get("match", "exact")
                        existing_condition = v.get("condition")
                    else:
                        existing_endpoint = v
                endpoint = st.text_input("Endpoint", value=existing_endpoint)
                method = st.text_input("HTTP Method (optional)", value=existing_method)
                match = st.selectbox(
                    "Match Type",
                    options=["exact", "prefix", "regex"],
                    index=["exact", "prefix", "regex"].index(existing_match if existing_match in ("exact", "prefix", "regex") else "exact"),
                )
                # condition editor (JSON). Users can leave empty for no condition.
                cond_default = json.dumps(existing_condition, indent=2) if existing_condition else ""
                condition_text = st.text_area("Condition (JSON, optional)", value=cond_default, height=120)
            with col3:
                st.write("")
                add_route = st.form_submit_button("💾", help="Save API Route")
                cancel_btn = st.form_submit_button("❌", help="Cancel Edit")
            if add_route and route_name and endpoint:
                parsed_cond = None
                if condition_text and condition_text.strip():
                    try:
                        parsed_cond = json.loads(condition_text)
                    except Exception as e:
                        st.error(f"Invalid condition JSON: {e}")
                        parsed_cond = None
                    else:
                        ok, msg = is_valid_condition(parsed_cond)
                        if not ok:
                            st.error(f"Condition validation failed: {msg}")
                            parsed_cond = None
                api_routes[route_name] = [{"path": endpoint, "method": method or None, "match": match or "exact", "condition": parsed_cond}]
                _persist_api_routes(api_routes)
                st.session_state["edit_route"] = None
                st.success(f"Route '{route_name}' saved.")
                st.rerun()
            if cancel_btn:
                st.session_state["edit_route"] = None
                st.rerun()
        _render_routes_table(api_routes)