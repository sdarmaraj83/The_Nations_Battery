"""Core evaluation engine for kilo-eval."""
from __future__ import annotations
import json
import re
import time
import yaml
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Optional
import logging

logger = logging.getLogger(__name__)


class Severity(Enum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


class Verdict(Enum):
    PASS = "pass"
    FAIL = "fail"
    WARN = "warn"


@dataclass
class EvaluationResult:
    rule_name: str
    severity: Severity
    passed: bool
    verdict: Verdict
    score: Optional[float] = None
    message: str = ""
    details: dict = field(default_factory=dict)
    latency_ms: float = 0.0

    def to_dict(self) -> dict:
        return {
            "rule": self.rule_name,
            "severity": self.severity.value,
            "passed": self.passed,
            "verdict": self.verdict.value,
            "score": self.score,
            "message": self.message,
            "details": self.details,
            "latency_ms": self.latency_ms,
        }


@dataclass
class EvaluationReport:
    prompt: str
    response: str
    timestamp: float
    results: list[EvaluationResult] = field(default_factory=list)
    overall_pass: bool = True
    overall_score: float = 0.0

    def add_result(self, result: EvaluationResult):
        self.results.append(result)
        if not result.passed and result.severity == Severity.ERROR:
            self.overall_pass = False
    
    def compute_overall(self):
        if not self.results:
            self.overall_score = 100.0
            return
        scores = [r.score for r in self.results if r.score is not None]
        self.overall_score = sum(scores) / len(scores) if scores else 100.0
        self.overall_pass = all(r.passed or r.severity != Severity.ERROR for r in self.results)

    def to_dict(self) -> dict:
        return {
            "timestamp": self.timestamp,
            "prompt": self.prompt[:200] + "..." if len(self.prompt) > 200 else self.prompt,
            "response_length": len(self.response),
            "overall_pass": self.overall_pass,
            "overall_score": round(self.overall_score, 1),
            "results": [r.to_dict() for r in self.results],
        }


class BaseValidator:
    """Base class for deterministic validators."""
    
    def __init__(self, name: str, severity: Severity, config: dict):
        self.name = name
        self.severity = severity
        self.config = config
    
    def evaluate(self, prompt: str, response: str) -> EvaluationResult:
        raise NotImplementedError


class RegexValidator(BaseValidator):
    """Regex-based validator."""
    
    def evaluate(self, prompt: str, response: str) -> EvaluationResult:
        start = time.perf_counter()
        pattern = self.config.get("pattern", "")
        flags = self.config.get("flags", 0)
        should_match = self.config.get("should_match", True)
        
        matches = list(re.finditer(pattern, response, flags))
        found = len(matches) > 0
        passed = found if should_match else not found
        
        msg = self.config.get("message", "")
        if matches and not should_match:
            msg = f"Found {len(matches)} forbidden matches: {[m.group() for m in matches[:5]]}"
        elif not matches and should_match:
            msg = f"Required pattern not found: {pattern}"
        
        return EvaluationResult(
            rule_name=self.name,
            severity=self.severity,
            passed=passed,
            verdict=Verdict.PASS if passed else Verdict.FAIL,
            message=msg,
            details={"matches": [m.group() for m in matches[:10]], "pattern": pattern},
            latency_ms=(time.perf_counter() - start) * 1000,
        )


class WordlistValidator(BaseValidator):
    """Forbidden/required word list validator."""
    
    def evaluate(self, prompt: str, response: str) -> EvaluationResult:
        start = time.perf_counter()
        words = [w.lower() for w in self.config.get("words", [])]
        mode = self.config.get("mode", "forbidden")  # forbidden or required
        response_lower = response.lower()
        
        found = [w for w in words if w in response_lower]
        
        if mode == "forbidden":
            passed = len(found) == 0
            msg = self.config.get("message", "") if not passed else ""
            if not passed:
                msg = f"Forbidden words found: {found}"
        else:
            passed = len(found) == len(words)
            msg = self.config.get("message", "") if not passed else ""
            if not passed:
                missing = [w for w in words if w not in response_lower]
                msg = f"Required words missing: {missing}"
        
        return EvaluationResult(
            rule_name=self.name,
            severity=self.severity,
            passed=passed,
            verdict=Verdict.PASS if passed else Verdict.FAIL,
            message=msg,
            details={"found": found, "mode": mode},
            latency_ms=(time.perf_counter() - start) * 1000,
        )


class LengthValidator(BaseValidator):
    """Response length validator."""
    
    def evaluate(self, prompt: str, response: str) -> EvaluationResult:
        start = time.perf_counter()
        max_chars = self.config.get("max_chars")
        min_chars = self.config.get("min_chars", 0)
        length = len(response)
        
        passed = True
        msg = ""
        if max_chars and length > max_chars:
            passed = False
            msg = f"Response too long: {length} chars (max {max_chars})"
        elif length < min_chars:
            passed = False
            msg = f"Response too short: {length} chars (min {min_chars})"
        
        return EvaluationResult(
            rule_name=self.name,
            severity=self.severity,
            passed=passed,
            verdict=Verdict.PASS if passed else Verdict.FAIL,
            message=msg,
            details={"length": length, "max_chars": max_chars, "min_chars": min_chars},
            latency_ms=(time.perf_counter() - start) * 1000,
        )


class JSONSchemaValidator(BaseValidator):
    """Validates JSON in code blocks."""
    
    def evaluate(self, prompt: str, response: str) -> EvaluationResult:
        start = time.perf_counter()
        trigger = self.config.get("trigger_contains", "```json")
        
        if trigger not in response:
            return EvaluationResult(
                rule_name=self.name,
                severity=self.severity,
                passed=True,
                verdict=Verdict.PASS,
                message="No JSON block found",
                latency_ms=(time.perf_counter() - start) * 1000,
            )
        
        # Extract JSON from code blocks
        json_blocks = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", response, re.DOTALL)
        
        passed = True
        errors = []
        for i, block in enumerate(json_blocks):
            try:
                json.loads(block)
            except json.JSONDecodeError as e:
                passed = False
                errors.append(f"Block {i}: {e}")
        
        msg = "; ".join(errors) if errors else ""
        
        return EvaluationResult(
            rule_name=self.name,
            severity=self.severity,
            passed=passed,
            verdict=Verdict.PASS if passed else Verdict.FAIL,
            message=msg,
            details={"blocks_found": len(json_blocks), "errors": errors},
            latency_ms=(time.perf_counter() - start) * 1000,
        )


# Validator registry
VALIDATOR_MAP = {
    "regex": RegexValidator,
    "wordlist": WordlistValidator,
    "length": LengthValidator,
    "json_schema": JSONSchemaValidator,
}


def create_validator(name: str, config: dict) -> BaseValidator:
    vtype = config.get("type", "regex")
    severity = Severity(config.get("severity", "warning"))
    validator_class = VALIDATOR_MAP.get(vtype)
    if not validator_class:
        raise ValueError(f"Unknown validator type: {vtype}")
    return validator_class(name, severity, config)