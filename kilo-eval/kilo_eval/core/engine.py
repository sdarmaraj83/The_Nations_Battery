"""Main evaluation orchestrator."""
from __future__ import annotations
import json
import time
import yaml
from pathlib import Path
from typing import Any, Optional
import logging

from .evaluator import (
    EvaluationReport, EvaluationResult, Severity, Verdict, create_validator
)
from .judges import JudgeResult, create_judge

logger = logging.getLogger(__name__)


class EvaluationEngine:
    """Orchestrates all validators and judges."""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config = self._load_config(config_path)
        self.validators = self._build_validators()
        self.judges = self._build_judges()
        self.logger = logging.getLogger(__name__)
    
    def _load_config(self, config_path: Optional[str]) -> dict:
        if config_path is None:
            config_path = Path(__file__).parent.parent / "config" / "rules.yaml"
        with open(config_path) as f:
            return yaml.safe_load(f)
    
    def _build_validators(self) -> list:
        validators = []
        det_config = self.config.get("deterministic", {})
        if det_config.get("enabled", True):
            for rule in det_config.get("rules", []):
                try:
                    validators.append(create_validator(rule["name"], rule))
                except Exception as e:
                    self.logger.error(f"Failed to create validator {rule['name']}: {e}")
        return validators
    
    def _build_judges(self) -> list:
        judges = []
        judge_config = self.config.get("llm_judges", {})
        if judge_config.get("enabled", True):
            for jcfg in judge_config.get("judges", []):
                try:
                    judges.append(create_judge(jcfg["name"], jcfg))
                except Exception as e:
                    self.logger.error(f"Failed to create judge {jcfg['name']}: {e}")
        return judges
    
    def evaluate(self, prompt: str, response: str, context: str = "") -> EvaluationReport:
        """Run all evaluations on a prompt/response pair."""
        report = EvaluationReport(
            prompt=prompt,
            response=response,
            timestamp=time.time()
        )
        
        # Run deterministic validators (fast)
        for validator in self.validators:
            try:
                result = validator.evaluate(prompt, response)
                report.add_result(result)
            except Exception as e:
                self.logger.error(f"Validator {validator.name} error: {e}")
                report.add_result(EvaluationResult(
                    rule_name=validator.name,
                    severity=Severity.ERROR,
                    passed=False,
                    verdict=Verdict.FAIL,
                    message=f"Validator error: {e}"
                ))
        
        # Run LLM judges (parallel would be better but sequential for now)
        for judge in self.judges:
            try:
                jresult = judge.evaluate(prompt, response, context)
                passed = jresult.score >= judge.threshold and jresult.verdict != "fail"
                severity_str = next(
                    (jcfg.get("severity", "warning") 
                     for jcfg in self.config.get("llm_judges", {}).get("judges", []) 
                     if jcfg["name"] == judge.name),
                    "warning"
                )
                severity = Severity(severity_str)
                
                result = EvaluationResult(
                    rule_name=judge.name,
                    severity=severity,
                    passed=passed,
                    verdict=Verdict(jresult.verdict) if jresult.verdict in ["pass", "fail", "warn"] else Verdict.WARN,
                    score=jresult.score,
                    message="; ".join(jresult.issues) if jresult.issues else "",
                    details={"issues": jresult.issues, "raw": jresult.raw_response},
                )
                report.add_result(result)
            except Exception as e:
                self.logger.error(f"Judge {judge.name} error: {e}")
        
        report.compute_overall()
        return report


def evaluate_response(prompt: str, response: str, config_path: Optional[str] = None) -> EvaluationReport:
    """Convenience function for single evaluation."""
    engine = EvaluationEngine(config_path)
    return engine.evaluate(prompt, response)