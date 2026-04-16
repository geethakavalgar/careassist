from typing import List
from .models import PatientRecord, RiskFlag, EvidenceItem


def _get_lab(patient: PatientRecord, name: str):
    for lab in patient.lab_results:
        if lab.name.lower() == name.lower():
            return lab
    return None


def compute_risks(patient: PatientRecord) -> List[RiskFlag]:
    risks: List[RiskFlag] = []

    a1c = _get_lab(patient, "A1c")
    bp = _get_lab(patient, "Blood Pressure")
    ldl = _get_lab(patient, "LDL")

    if a1c:
        try:
            a1c_value = float(a1c.value)
            if a1c_value >= 8.0:
                risks.append(
                    RiskFlag(
                        name="Diabetes control concern",
                        severity="high",
                        score=86,
                        rationale="Elevated A1c suggests poor glycemic control and need for follow-up.",
                        evidence=[
                            EvidenceItem(source="lab_results", excerpt=f"A1c = {a1c.value}"),
                            EvidenceItem(source="conditions", excerpt=", ".join(patient.conditions)),
                        ],
                    )
                )
        except ValueError:
            pass

    if patient.missed_appointments_last_6_months >= 2:
        risks.append(
            RiskFlag(
                name="Follow-up adherence risk",
                severity="medium",
                score=72,
                rationale="Multiple missed appointments suggest increased risk of care gaps.",
                evidence=[
                    EvidenceItem(
                        source="scheduling",
                        excerpt=f"Missed appointments in last 6 months: {patient.missed_appointments_last_6_months}"
                    )
                ],
            )
        )

    if patient.emergency_visits_last_12_months >= 2:
        risks.append(
            RiskFlag(
                name="Utilization risk",
                severity="medium",
                score=68,
                rationale="Repeated emergency visits may indicate unstable chronic conditions or insufficient outpatient follow-up.",
                evidence=[
                    EvidenceItem(
                        source="utilization",
                        excerpt=f"Emergency visits in last 12 months: {patient.emergency_visits_last_12_months}"
                    )
                ],
            )
        )

    if bp and "/" in bp.value:
        try:
            systolic = int(bp.value.split("/")[0])
            if systolic >= 140:
                risks.append(
                    RiskFlag(
                        name="Hypertension management concern",
                        severity="medium",
                        score=65,
                        rationale="Elevated systolic blood pressure may require closer monitoring or medication review.",
                        evidence=[
                            EvidenceItem(source="lab_results", excerpt=f"Blood Pressure = {bp.value}")
                        ],
                    )
                )
        except ValueError:
            pass

    if ldl:
        try:
            ldl_value = float(ldl.value)
            if ldl_value >= 130:
                risks.append(
                    RiskFlag(
                        name="Cardiometabolic risk",
                        severity="medium",
                        score=61,
                        rationale="Elevated LDL suggests possible increased cardiovascular risk and need for follow-up.",
                        evidence=[
                            EvidenceItem(source="lab_results", excerpt=f"LDL = {ldl.value}")
                        ],
                    )
                )
        except ValueError:
            pass

    return risks
