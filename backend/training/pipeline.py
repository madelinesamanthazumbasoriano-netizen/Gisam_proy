from dataclasses import dataclass

@dataclass
class TrainingRecord:
    text: str
    label: str
    source: str
    approved: bool = False
    anonymized: bool = False

def approve_for_training(record: TrainingRecord) -> bool:
    return bool(record.approved and record.anonymized and record.text.strip() and record.label.strip())

def training_gate(records):
    return [r for r in records if approve_for_training(r)]
