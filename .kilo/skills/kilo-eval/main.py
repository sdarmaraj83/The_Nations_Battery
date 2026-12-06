#!/usr/bin/env python3
"""
Kilo-eval skill entry point.
This is called by Kilo when user runs /kilo-eval command.
"""
import sys
import os

# Add the kilo-eval package to path
skill_dir = os.path.dirname(os.path.abspath(__file__))
pkg_dir = os.path.join(skill_dir, '..', '..', '..', 'kilo-eval')
sys.path.insert(0, pkg_dir)

from kilo_eval.cli.main import main

if __name__ == "__main__":
    # Convert Kilo-style args to CLI args
    # Kilo passes: /kilo-eval ask "prompt" -> sys.argv = ['main.py', 'ask', 'prompt']
    sys.exit(main())