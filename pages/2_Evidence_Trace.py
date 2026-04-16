import streamlit as st
import pandas as pd

st.set_page_config(page_title="Evidence Trace", page_icon="🔎", layout="wide")
st.title("🔎 Evidence Trace")

data = st.session_state.get("current_summary")
if not data:
    st.info("Generate a summary on the main page first.")
else:
    df = pd.DataFrame(data["evidence"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption("These excerpts represent the structured evidence provided to the summarization and risk layers.")
