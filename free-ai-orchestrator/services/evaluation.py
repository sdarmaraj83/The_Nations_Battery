"""kilo-eval integration for response evaluation."""
from __future__ import annotations
import subprocess
import json
from typing import Optional
from dataclasses import dataclass


@dataclass
class EvaluationResult:
    overall_pass: bool
    overall_score: float
    results: list
    raw: dict


class KiloEval:
    def __init__(self, kilo_eval_bin: str = "kilo-eval", config: str = "eval/rules.yaml"):
        self.kilo_eval_bin = kilo_eval_bin
        self.config = config

    def evaluate(self, prompt: str, response: str) -> EvaluationResult:
        """Run kilo-eval on prompt/response pair."""
        cmd = [
            self.kilo_eval_bin, "evaluate",
            "--prompt", prompt,
            "--response", response,
            "--config", self.config,
            "--json"
        ]

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode not in [0, 1]:  # 1 = failed checks, 0 = passed
            raise RuntimeError(f"kilo-eval error: {result.stderr}")

        data = json.loads(result.stdout)
        return EvaluationResult(
            overall_pass=data["overall_pass"],
            overall_score=data["overall_score"],
            results=data["results"],
            raw=data
        )

    def evaluate_batch(self, pairs: list[tuple[str, str]]) -> list[EvaluationResult]:
        """Evaluate multiple prompt/response pairs."""
        return [self.evaluate(p, r) for p, r in pairs]

    def check_passed(self, result: EvaluationResult, min_score: float = 70) -> bool:
        """Check if evaluation meets minimum threshold."""
        return result.overall_pass and result.overall_score >= min_score