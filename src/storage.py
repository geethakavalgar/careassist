import json
from pathlib import Path
from typing import List, Optional
from .models import PatientRecord

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "patients.json"


def load_patients() -> List[PatientRecord]:
    raw = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return [PatientRecord(**item) for item in raw]


def get_patient(patient_id: str) -> Optional[PatientRecord]:
    for patient in load_patients():
        if patient.patient_id == patient_id:
            return patient
    return None
