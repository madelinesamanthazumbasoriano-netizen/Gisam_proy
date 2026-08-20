from dataclasses import dataclass

@dataclass
class ModelVersion:
    name: str
    version: str
    metric: float
    artifact: str

def promote(candidate: ModelVersion, production: ModelVersion | None):
    if production is None or candidate.metric > production.metric:
        return candidate
    return production
