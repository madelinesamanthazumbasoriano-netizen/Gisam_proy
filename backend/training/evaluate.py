from __future__ import annotations
from dataclasses import dataclass, asdict
import json

@dataclass
class Evaluation:
    accuracy: float
    macro_f1: float
    samples: int
    passed: bool
    threshold: float = .70

    def to_dict(self): return asdict(self)

def evaluate_predictions(y_true,y_pred,threshold=.70):
    from sklearn.metrics import accuracy_score, f1_score
    acc=float(accuracy_score(y_true,y_pred)) if y_true else 0.0
    f1=float(f1_score(y_true,y_pred,average="macro",zero_division=0)) if y_true else 0.0
    return Evaluation(acc,f1,len(y_true),acc>=threshold and f1>=threshold,threshold)
