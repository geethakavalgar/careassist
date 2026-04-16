from pydantic import BaseModel
from typing import List, Optional, Dict


class LabResult(BaseModel):
    name: str
    value: str
    interpretation: Optional[str] = None


class VisitNote(BaseModel):
    chief_complaint: str
    assessment: str
    plan: str


class PatientRecord(BaseModel):
    patient_id: str
    name: str
    age: int
    sex: str
    conditions: List[str]
    medications: List[str]
    missed_appointments_last_6_months: int
    emergency_visits_last_12_months: int
    lab_results: List[LabResult]
    visit_note: VisitNote


class EvidenceItem(BaseModel):
    source: str
    excerpt: str


class RiskFlag(BaseModel):
    name: str
    severity: str
    score: int
    rationale: str
    evidence: List[EvidenceItem]


class SummaryResponse(BaseModel):
    patient_id: str
    summary: str
    active_issues: List[str]
    follow_up_actions: List[str]
    documentation_gaps: List[str]
    evidence: List[EvidenceItem]
    risks: List[RiskFlag]
    audit: Dict[str, str]
