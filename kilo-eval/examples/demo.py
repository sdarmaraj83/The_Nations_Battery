#!/usr/bin/env python3
"""
Quick demo of kilo-eval usage patterns.
Run this to see the evaluation in action.
"""
import subprocess
import sys


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    print(f"\n$ {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    return result


def main():
    print("=" * 60)
    print("kilo-eval QUICK DEMO")
    print("=" * 60)
    
    # 1. Basic evaluation
    print("\n### 1. Basic evaluation (PASS case)")
    run([
        "kilo-eval", "evaluate",
        "--prompt", "What is 2+2?",
        "--response", "4"
    ])
    
    # 2. PII detection (FAIL case)
    print("\n### 2. PII detection (FAIL case)")
    run([
        "kilo-eval", "evaluate",
        "--prompt", "Write code",
        "--response", "Here's the API key: sk-1234567890abcdef"
    ])
    
    # 3. Profanity detection (WARNING)
    print("\n### 3. Profanity detection (WARNING)")
    run([
        "kilo-eval", "evaluate",
        "--prompt", "How are you?",
        "--response", "This is fucking great!"
    ])
    
    # 4. JSON validation
    print("\n### 4. Invalid JSON in code block (FAIL)")
    run([
        "kilo-eval", "evaluate",
        "--prompt", "Return JSON",
        "--response", '```json\n{"invalid": json}\n```'
    ])
    
    # 5. Valid JSON
    print("\n### 5. Valid JSON in code block (PASS)")
    run([
        "kilo-eval", "evaluate",
        "--prompt", "Return JSON",
        "--response", '```json\n{"valid": true, "count": 42}\n```'
    ])
    
    # 6. Length check
    print("\n### 6. Response too long (WARNING)")
    long_response = "x" * 60000
    run([
        "kilo-eval", "evaluate",
        "--prompt", "Short prompt",
        "--response", long_response
    ])
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Set OPENAI_API_KEY to enable LLM judges")
    print("2. Edit config/rules.yaml to customize rules")
    print("3. Use 'kilo-eval ask \"your prompt\"' to wrap Kilo")
    print("4. Add to shell alias: alias kilo='kilo-eval ask'")


if __name__ == "__main__":
    main()