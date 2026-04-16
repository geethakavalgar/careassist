from .models import SummaryResponse
from .risk import compute_risks
from .ai import llm_summarize, collect_evidence


def build_summary_response(patient):
    summary_data = llm_summarize(patient)
    risks = compute_risks(patient)
    evidence = collect_evidence(patient)

    audit = {
        "patient_id": patient.patient_id,
        "model_provider": summary_data.get("provider", "unknown"),
        "explanation_mode": "evidence-backed",
        "review_required": "true",
        "intended_use": "decision-support only",
    }

    return SummaryResponse(
        patient_id=patient.patient_id,
        summary=summary_data["summary"],
        active_issues=summary_data["active_issues"],
        follow_up_actions=summary_data["follow_up_actions"],
        documentation_gaps=summary_data["documentation_gaps"],
        evidence=evidence,
        risks=risks,
        audit=audit,
    )
