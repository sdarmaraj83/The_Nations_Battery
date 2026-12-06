"""Kilo CLI integration for agent tasks."""
from __future__ import annotations
import subprocess
import json
from typing import Optional
from pathlib import Path


class KiloCLI:
    def __init__(self, kilo_bin: str = "kilo"):
        self.kilo_bin = kilo_bin
        # Verify kilo exists
        try:
            subprocess.run([kilo_bin, "--version"], capture_output=True, check=True)
        except FileNotFoundError:
            # Try common paths
            for path in ["./kilo-bin/kilo.exe", "~/.kilo/bin/kilo", "/usr/local/bin/kilo"]:
                expanded = Path(path).expanduser()
                if expanded.exists():
                    self.kilo_bin = str(expanded)
                    break

    def run(self, prompt: str, worktree: str = None, model: str = None,
            session: str = None, continue_session: bool = False) -> str:
        """Run kilo with prompt, return stdout."""
        cmd = [self.kilo_bin, "run"]

        if worktree:
            cmd = [self.kilo_bin, "worktree", "create", worktree] + cmd

        if model:
            cmd.extend(["-m", model])
        if session:
            cmd.extend(["-s", session])
        if continue_session:
            cmd.append("-c")

        cmd.append(prompt)

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if result.returncode != 0:
            raise RuntimeError(f"Kilo failed: {result.stderr}")
        return result.stdout

    def spawn_agent(self, prompt: str, worktree: str = None,
                    config: dict = None) -> str:
        """Spawn background agent."""
        cmd = [self.kilo_bin, "agent", "spawn"]
        if worktree:
            cmd.extend(["--worktree", worktree])
        if config:
            import tempfile
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
                json.dump(config, f)
                cmd.extend(["--config", f.name])
        cmd.append(prompt)

        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout

    def list_worktrees(self) -> list:
        result = subprocess.run([self.kilo_bin, "worktree", "list"],
                               capture_output=True, text=True)
        return result.stdout.strip().split('\n') if result.stdout else []

    def get_session(self, session_id: str) -> dict:
        result = subprocess.run([self.kilo_bin, "session", "show", session_id],
                               capture_output=True, text=True)
        return json.loads(result.stdout) if result.stdout else {}