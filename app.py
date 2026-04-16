import os
import streamlit as st
from dotenv import load_dotenv
from src.storage import load_patients, get_patient
from src.utils import build_summary_response

load_dotenv()

st.set_page_config(
    page_title="CareAssist AI",
    page_icon="🩺",
    layout="wide",
)

if "audit_log" not in st.session_state:
    st.session_state.audit_log = []

st.title("🩺 CareAssist AI")
st.caption("Explainable healthcare AI showcase using synthetic EHR data")

with st.sidebar:
    st.header("Configuration")
    st.write("This app works without an API key using a local fallback summarizer.")
    provider = "LLM" if os.getenv("OPENAI_API_KEY") else "Local Fallback"
    st.metric("Summary Provider", provider)

patients = load_patients()
patient_options = {f"{p.name} ({p.patient_id})": p.patient_id for p in patients}

selected_label = st.selectbox("Select a patient", list(patient_options.keys()))
selected_patient_id = patient_options[selected_label]
patient = get_patient(selected_patient_id)

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Patient Overview")
    st.write(f"**Name:** {patient.name}")
    st.write(f"**Age:** {patient.age}")
    st.write(f"**Sex:** {patient.sex}")
    st.write(f"**Conditions:** {', '.join(patient.conditions)}")
    st.write(f"**Medications:** {', '.join(patient.medications)}")
    st.write(f"**Missed appointments (6 mo):** {patient.missed_appointments_last_6_months}")
    st.write(f"**Emergency visits (12 mo):** {patient.emergency_visits_last_12_months}")

    st.subheader("Visit Note")
    st.write(f"**Chief complaint:** {patient.visit_note.chief_complaint}")
    st.write(f"**Assessment:** {patient.visit_note.assessment}")
    st.write(f"**Plan:** {patient.visit_note.plan}")

    st.subheader("Lab Results")
    for lab in patient.lab_results:
        st.write(f"- **{lab.name}:** {lab.value} ({lab.interpretation or 'n/a'})")

with col2:
    if st.button("Generate Summary", type="primary"):
        with st.spinner("Generating healthcare AI summary..."):
            response = build_summary_response(patient)
            st.session_state.current_summary = response.model_dump()
            st.session_state.audit_log.append(response.model_dump())

    if "current_summary" in st.session_state:
        data = st.session_state.current_summary

        st.subheader("Visit Summary")
        st.write(data["summary"])

        sub1, sub2 = st.columns(2)
        with sub1:
            st.markdown("### Active Issues")
            for item in data["active_issues"]:
                st.write(f"- {item}")

        with sub2:
            st.markdown("### Follow-up Actions")
            for item in data["follow_up_actions"]:
                st.write(f"- {item}")

        st.markdown("### Documentation Gaps")
        for item in data["documentation_gaps"]:
            st.write(f"- {item}")

        st.info("Use the pages in the left navigation to inspect Risk Insights, Evidence Trace, Audit Log, and Architecture.")
    else:
        st.info("Select a patient and click Generate Summary.")

st.divider()
st.caption("Portfolio demo only. Synthetic data. Not for diagnosis or treatment.")
