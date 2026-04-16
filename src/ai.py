import os
import json
import httpx
from typing import Dict, Any, List
from .models import PatientRecord, EvidenceItem


def build_prompt(patient: PatientRecord) -> str:
    payload = {
        "patient_id": patient.patient_id,
        "name": patient.name,
        "age": patient.age,
        "sex": patient.sex,
        "conditions": patient.conditions,
        "medications": patient.medications,
        "missed_appointments_last_6_months": patient.missed_appointments_last_6_months,
        "emergency_visits_last_12_months": patient.emergency_visits_last_12_months,
        "lab_results": [lab.model_dump() for lab in patient.lab_results],
        "visit_note": patient.visit_note.model_dump(),
    }

    return f'''
You are generating a clinician-support summary for a synthetic healthcare portfolio demo.
Do not diagnose. Do not recommend treatment. Focus on documentation, follow-up, and care coordination.

Return strict JSON with keys:
summary
active_issues
follow_up_actions
documentation_gaps

Patient data:
{json.dumps(payload, indent=2)}
'''


def local_fallback(patient: PatientRecord) -> Dict[str, Any]:
    issues = list(patient.conditions)
    follow_up = []
    gaps = []

    if patient.missed_appointments_last_6_months > 0:
        follow_up.append("Contact patient to confirm next follow-up appointment and address attendance barriers.")
    if patient.emergency_visits_last_12_months > 0:
        follow_up.append("Review recent emergency utilization and confirm appropriate outpatient follow-up.")
    if not patient.medications:
        gaps.append("Medication list should be reviewed and reconciled.")
    if "diabetes" in [c.lower() for c in patient.conditions]:
        follow_up.append("Confirm diabetes monitoring plan and verify the latest A1c follow-up.")
    if len(patient.visit_note.plan.strip()) < 10:
        gaps.append("Visit plan appears brief and may need more detailed instructions.")

    summary = (
        f"{patient.name} is a {patient.age}-year-old {patient.sex.lower()} with "
        f"{', '.join(patient.conditions)} seen for {patient.visit_note.chief_complaint.lower()}. "
        f"The assessment notes {patient.visit_note.assessment.lower()} "
        f"Key follow-up considerations include chronic disease monitoring, visit adherence, and documentation completeness."
    )

    return {
        "summary": summary,
        "active_issues": issues,
        "follow_up_actions": follow_up or ["Review care plan and confirm follow-up timeline."],
        "documentation_gaps": gaps or ["No major documentation gaps detected by fallback summarizer."],
        "provider": "local-fallback"
    }


def llm_summarize(patient: PatientRecord) -> Dict[str, Any]:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    if not api_key:
        return local_fallback(patient)

    prompt = build_prompt(patient)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You return strict JSON only."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
    }

    with httpx.Client(timeout=30.0) as client:
        response = client.post(f"{base_url}/chat/completions", headers=headers, json=body)
        response.raise_for_status()
        data = response.json()

    content = data["choices"][0]["message"]["content"]
    parsed = json.loads(content)
    parsed["provider"] = model
    return parsed


def collect_evidence(patient: PatientRecord) -> List[EvidenceItem]:
    evidence = [
        EvidenceItem(source="chief_complaint", excerpt=patient.visit_note.chief_complaint),
        EvidenceItem(source="assessment", excerpt=patient.visit_note.assessment),
        EvidenceItem(source="plan", excerpt=patient.visit_note.plan),
        EvidenceItem(source="conditions", excerpt=", ".join(patient.conditions)),
        EvidenceItem(source="medications", excerpt=", ".join(patient.medications)),
    ]
    for lab in patient.lab_results:
        evidence.append(EvidenceItem(source="lab_results", excerpt=f"{lab.name}: {lab.value}"))
    return evidence
