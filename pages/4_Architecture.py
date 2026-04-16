import streamlit as st

st.set_page_config(page_title="Architecture", page_icon="🏗️", layout="wide")
st.title("🏗️ Architecture")

st.markdown("""
## System Design

**Frontend / UI**
- Streamlit multipage app
- Patient summary view
- Risk insights view
- Evidence trace view
- Audit log view

**Domain Layer**
- Synthetic FHIR-like patient records
- Transparent healthcare risk rules
- Evidence collection logic

**AI Layer**
- Local deterministic fallback summarizer
- Optional OpenAI-compatible LLM integration
- Strict JSON output contract

**Governance Layer**
- Evidence-backed outputs
- Intended-use labeling
- Review-required flag
- In-session audit trail

## Why this is strong for healthcare portfolios

This demo shows:
- healthcare workflow awareness
- explainable AI
- safe handling of synthetic data
- governance-conscious design
- deployable product thinking
""")
