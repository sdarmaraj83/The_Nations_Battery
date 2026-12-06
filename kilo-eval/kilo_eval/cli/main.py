"""CLI entry point for kilo-eval."""
from __future__ import annotations
import argparse
import json
import sys
import time
from pathlib import Path
from typing import Optional

from kilo_eval.core.engine import EvaluationEngine, evaluate_response
from kilo_eval.core.evaluator import EvaluationReport

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.syntax import Syntax
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

console = Console() if RICH_AVAILABLE else None


def print_report(report: EvaluationReport, verbose: bool = False):
    """Pretty print evaluation report."""
    if RICH_AVAILABLE:
        _print_rich(report, verbose)
    else:
        _print_plain(report, verbose)


def _print_rich(report: EvaluationReport, verbose: bool):
    # Overall status
    status_color = "green" if report.overall_pass else "red"
    console.print(Panel(
        f"[bold]Overall:[/bold] [{status_color}]{'PASS' if report.overall_pass else 'FAIL'}[/{status_color}]  "
        f"[bold]Score:[/bold] {report.overall_score:.1f}/100",
        title="Evaluation Report",
        border_style=status_color
    ))
    
    # Results table
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Rule", style="cyan")
    table.add_column("Severity", justify="center")
    table.add_column("Verdict", justify="center")
    table.add_column("Score", justify="right")
    table.add_column("Message")
    table.add_column("Latency", justify="right")
    
    for r in report.results:
        sev_color = {"info": "blue", "warning": "yellow", "error": "red"}.get(r.severity.value, "white")
        verdict_color = {"pass": "green", "fail": "red", "warn": "yellow"}.get(r.verdict.value, "white")
        
        table.add_row(
            r.rule_name,
            f"[{sev_color}]{r.severity.value.upper()}[/{sev_color}]",
            f"[{verdict_color}]{r.verdict.value.upper()}[/{verdict_color}]",
            f"{r.score:.0f}" if r.score else "N/A",
            r.message[:80] + ("..." if len(r.message) > 80 else ""),
            f"{r.latency_ms:.0f}ms"
        )
    
    console.print(table)
    
    if verbose:
        for r in report.results:
            if r.details:
                console.print(Panel(
                    Syntax(json.dumps(r.details, indent=2), "json"),
                    title=f"Details: {r.rule_name}",
                    border_style="dim"
                ))


def _print_plain(report: EvaluationReport, verbose: bool):
    status = "PASS" if report.overall_pass else "FAIL"
    print(f"\n=== Evaluation Report ===")
    print(f"Overall: {status}  Score: {report.overall_score:.1f}/100")
    print(f"Prompt: {report.prompt[:100]}...")
    print(f"Response length: {report.response_length} chars")
    print()
    
    for r in report.results:
        print(f"  [{r.severity.value.upper()}] {r.rule_name}: {r.verdict.value.upper()}")
        if r.score:
            print(f"    Score: {r.score:.0f}")
        if r.message:
            print(f"    {r.message}")
        print(f"    Latency: {r.latency_ms:.0f}ms")
        if verbose and r.details:
            print(f"    Details: {json.dumps(r.details, indent=4)}")
        print()


def cmd_evaluate(args):
    """Evaluate a prompt/response pair from files or stdin."""
    # Read prompt
    if args.prompt_file:
        prompt = Path(args.prompt_file).read_text()
    elif args.prompt:
        prompt = args.prompt
    else:
        prompt = sys.stdin.read() if not sys.stdin.isatty() else ""
    
    # Read response
    if args.response_file:
        response = Path(args.response_file).read_text()
    elif args.response:
        response = args.response
    else:
        print("Error: No response provided", file=sys.stderr)
        sys.exit(1)
    
    if not prompt:
        print("Error: No prompt provided", file=sys.stderr)
        sys.exit(1)
    
    # Run evaluation
    report = evaluate_response(prompt, response, args.config)
    
    # Output
    if args.json:
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print_report(report, args.verbose)
    
    # Exit code
    sys.exit(0 if report.overall_pass else 1)


def cmd_monitor(args):
    """Background monitor - polls conversation log and evaluates."""
    print("Monitor mode not fully implemented yet. Use 'kilo-eval ask' for now.")
    print(f"Would watch: {args.log_file}")
    print(f"Poll interval: {args.interval}s")


def cmd_ask(args):
    """Wrapper: run kilo, capture response, evaluate."""
    import subprocess
    
    # Build kilo command
    kilo_cmd = ["kilo"]
    if args.kilo_args:
        kilo_cmd.extend(args.kilo_args)
    
    prompt = " ".join(args.prompt) if args.prompt else ""
    if prompt:
        kilo_cmd.append(prompt)
    
    print(f"Running: {' '.join(kilo_cmd)}")
    
    # Run kilo
    try:
        result = subprocess.run(
            kilo_cmd,
            capture_output=True,
            text=True,
            timeout=args.timeout
        )
        response = result.stdout
        if result.stderr:
            response += "\n[STDERR]\n" + result.stderr
    except subprocess.TimeoutExpired:
        print("Kilo timed out", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: 'kilo' command not found in PATH", file=sys.stderr)
        sys.exit(1)
    
    # Evaluate
    report = evaluate_response(prompt, response, args.config)
    
    # Show kilo output first
    print("\n" + "="*60)
    print("KILO RESPONSE:")
    print("="*60)
    print(response)
    print("="*60)
    
    # Then evaluation
    print()
    print_report(report, args.verbose)
    
    # Save log
    if args.save_log:
        log_path = Path(args.save_log)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with open(log_path, "w") as f:
            json.dump(report.to_dict(), f, indent=2)
        print(f"\nLog saved to: {log_path}")
    
    sys.exit(0 if report.overall_pass else 1)


def main():
    parser = argparse.ArgumentParser(
        prog="kilo-eval",
        description="Global evaluation harness for Kilo responses"
    )
    parser.add_argument("-c", "--config", help="Path to rules.yaml")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # evaluate subcommand
    p_eval = subparsers.add_parser("evaluate", help="Evaluate prompt/response pair")
    p_eval.add_argument("--prompt", help="Prompt text")
    p_eval.add_argument("--prompt-file", help="Prompt from file")
    p_eval.add_argument("--response", help="Response text")
    p_eval.add_argument("--response-file", help="Response from file")
    p_eval.set_defaults(func=cmd_evaluate)
    
    # ask subcommand (wrapper)
    p_ask = subparsers.add_parser("ask", help="Run kilo + evaluate")
    p_ask.add_argument("prompt", nargs="*", help="Prompt to send to kilo")
    p_ask.add_argument("--kilo-args", nargs="*", default=[], help="Extra args for kilo")
    p_ask.add_argument("--timeout", type=int, default=120, help="Kilo timeout seconds")
    p_ask.add_argument("--save-log", help="Save evaluation log to file")
    p_ask.set_defaults(func=cmd_ask)
    
    # monitor subcommand
    p_mon = subparsers.add_parser("monitor", help="Background monitor (WIP)")
    p_mon.add_argument("--log-file", default="~/.kilo/conversations.json", help="Conversation log path")
    p_mon.add_argument("--interval", type=int, default=5, help="Poll interval seconds")
    p_mon.set_defaults(func=cmd_monitor)
    
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()