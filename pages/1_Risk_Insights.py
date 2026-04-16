import streamlit as st

st.set_page_config(page_title="Risk Insights", page_icon="⚠️", layout="wide")
st.title("⚠️ Risk Insights")

data = st.session_state.get("current_summary")
if not data:
    st.info("Generate a summary on the main page first.")
else:
    if not data["risks"]:
        st.success("No current risk flags for this patient.")
    else:
        for risk in data["risks"]:
            with st.container(border=True):
                c1, c2 = st.columns([3, 1])
                with c1:
                    st.subheader(risk["name"])
                with c2:
                    st.metric("Score", risk["score"])
                st.write(f"**Severity:** {risk['severity'].title()}")
                st.write(risk["rationale"])
                st.markdown("**Evidence**")
                for ev in risk["evidence"]:
                    st.write(f"- {ev['source']}: {ev['excerpt']}")
