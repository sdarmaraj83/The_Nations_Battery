---
name: kilo-eval
description: Evaluate Kilo responses with deterministic validators and LLM judges
usage: /kilo-eval <subcommand> [args...]
---

# kilo-eval Skill

Global evaluation harness for Kilo responses. Runs deterministic validators (PII, profanity, length, JSON) + optional LLM-as-judge evaluators (factual accuracy, completeness, actionable advice, security).

## Subcommands

### `/kilo-eval ask <prompt>`
Run Kilo with evaluation wrapper. Replaces `kilo "prompt"`.

```bash
/kilo-eval ask "analyze this proposal"
/kilo-eval ask --kilo-args "--model gpt-4o" "review code"
/kilo-eval ask --save-log logs/eval.json "your prompt"
```

### `/kilo-eval evaluate --prompt "..." --response "..."`
Evaluate a prompt/response pair directly.

```bash
/kilo-eval evaluate --prompt "What is 2+2?" --response "4"
/kilo-eval evaluate --prompt-file prompt.txt --response-file response.txt
/kilo-eval evaluate --prompt "..." --response "..." --json
```

### `/kilo-eval config`
Show current configuration.

### `/kilo-eval enable-judges`
Enable LLM judges (requires OPENAI_API_KEY).

### `/kilo-eval disable-judges`
Disable LLM judges (deterministic only).

## Configuration

Edit `.kilo/skills/kilo-eval/config/rules.yaml` to customize:
- Deterministic validators (regex, wordlist, length, JSON)
- LLM judges (templates, thresholds, severities)
- Output settings

## Quick Start

1. Skill auto-loads on Kilo start
2. Use `/kilo-eval ask "your prompt"` instead of `kilo "your prompt"`
3. Or add alias: `alias kilo='/kilo-eval ask'`

## Default Rules (Deterministic Only)

| Rule | Severity | Checks |
|------|----------|--------|
| `no_pii` | ERROR | API keys, passwords, SSN, secrets |
| `no_profanity` | WARNING | Configurable banned words |
| `max_length` | WARNING | Response > 50k chars |
| `json_valid_if_marked` | ERROR | ```json blocks are valid |
| `citation_format` | INFO | `[1]` style citations |

LLM judges disabled by default. Enable with `/kilo-eval enable-judges` after setting `OPENAI_API_KEY`.