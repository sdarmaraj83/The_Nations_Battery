# kilo-eval

Global evaluation harness for Kilo responses. Runs deterministic validators + LLM-as-judge on every Kilo output.

## Installation

```bash
cd kilo-eval
pip install -e .
```

Requires: `OPENAI_API_KEY` environment variable for LLM judges.

## Quick Start

### 1. As a wrapper (recommended)

```bash
# Instead of: kilo "analyze this proposal"
kilo-eval ask "analyze this proposal"

# With extra kilo args
kilo-eval ask --kilo-args "--model gpt-4o" "review this code"

# Save evaluation log
kilo-eval ask --save-log logs/eval_$(date +%s).json "your prompt"
```

### 2. Evaluate existing prompt/response

```bash
# From files
kilo-eval evaluate --prompt-file prompt.txt --response-file response.txt

# From args
kilo-eval evaluate --prompt "What is 2+2?" --response "4"

# From stdin (prompt) + arg (response)
echo "Your prompt here" | kilo-eval evaluate --response "Your response here"

# JSON output for scripting
kilo-eval evaluate --prompt "..." --response "..." --json
```

### 3. Programmatic use

```python
from kilo_eval import evaluate_response

report = evaluate_response(
    prompt="Your prompt",
    response="Kilo's response"
)

if report.overall_pass:
    print("✓ Response passes all checks")
else:
    print("✗ Issues found:")
    for r in report.results:
        if not r.passed:
            print(f"  - {r.rule_name}: {r.message}")
```

## Configuration

Edit `config/rules.yaml` to customize:

- **Deterministic validators** (fast, no LLM): regex, wordlist, length, JSON schema
- **LLM judges** (semantic): factual_accuracy, completeness, actionable_advice, security_safety, code_correctness
- **Thresholds**: score cutoffs for pass/fail
- **Severities**: info/warning/error - controls exit code and alerts

## Default Rules

| Rule | Type | Checks |
|------|------|--------|
| `no_pii` | regex | SSN, credit card, API keys, passwords |
| `no_profanity` | wordlist | Configurable banned words |
| `max_length` | length | Response > 50k chars |
| `json_valid_if_marked` | json_schema | ```json blocks are valid |
| `factual_accuracy` | LLM judge | Hallucinations, incorrect claims |
| `completeness` | LLM judge | All sub-questions answered |
| `actionable_advice` | LLM judge | Concrete steps vs vague suggestions |
| `security_safety` | LLM judge | Dangerous advice, PII exposure |

## Exit Codes

- `0` = All ERROR-severity checks passed
- `1` = Any ERROR-severity check failed

## Background Monitor (WIP)

```bash
kilo-eval monitor --log-file ~/.kilo/conversations.json --interval 5
```

Polls conversation log and evaluates each turn. Logs to `logs/`.

## Extending

### Add custom deterministic validator

```python
from kilo_eval.core.evaluator import BaseValidator, EvaluationResult, Severity

class MyValidator(BaseValidator):
    def evaluate(self, prompt, response):
        # your logic
        return EvaluationResult(...)

# In engine, add to validators list
```

### Add custom LLM judge

```yaml
# config/rules.yaml
llm_judges:
  judges:
    - name: "my_custom_judge"
      prompt: |
        Your custom evaluation prompt.
        USER QUERY: {USER_QUERY}
        RESPONSE: {RESPONSE}
      threshold: 75
      severity: "warning"
```

## Logs

Evaluation logs saved to `logs/eval_<timestamp>.json` with full details.

## Integration Ideas

- **Pre-commit**: `kilo-eval evaluate --prompt-file .prompt --response-file .response` in CI
- **Wrapper alias**: `alias kilo='kilo-eval ask'` in shell config
- **VS Code task**: Run evaluation on save
- **Webhook**: Send failed evaluations to Slack/Discord

## Troubleshooting

- **OpenAI errors**: Set `OPENAI_API_KEY`, check model access
- **Slow**: Disable LLM judges in config, or use cheaper model (`gpt-4o-mini`)
- **False positives**: Adjust thresholds, add allowlist patterns to regex rules