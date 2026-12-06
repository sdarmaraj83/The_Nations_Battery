"""kilo-eval: Global evaluation harness for Kilo."""
from .core.engine import EvaluationEngine, evaluate_response
from .core.evaluator import EvaluationReport, EvaluationResult, Severity, Verdict
from .core.judges import LLMJudge, JudgeResult
from .core.evaluator import create_validator
from .core.judges import create_judge

__version__ = "0.1.0"
__all__ = [
    "EvaluationEngine",
    "evaluate_response",
    "EvaluationReport",
    "EvaluationResult",
    "Severity",
    "Verdict",
    "LLMJudge",
    "JudgeResult",
    "create_validator",
    "create_judge",
]