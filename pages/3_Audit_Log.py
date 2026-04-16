import streamlit as st
import pandas as pd

st.set_page_config(page_title="Audit Log", page_icon="🧾", layout="wide")
st.title("🧾 Audit Log")

audit_log = st.session_state.get("audit_log", [])

if not audit_log:
    st.info("No audit entries yet. Generate one or more summaries on the main page first.")
else:
    rows = []
    for item in audit_log:
        rows.append({
            "patient_id": item["patient_id"],
            "model_provider": item["audit"]["model_provider"],
            "explanation_mode": item["audit"]["explanation_mode"],
            "review_required": item["audit"]["review_required"],
            "intended_use": item["audit"]["intended_use"],
        })
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption("This page demonstrates simple governance metadata and traceability.")
