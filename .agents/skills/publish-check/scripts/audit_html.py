"""Compatibility entry point for the former HTML audit."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[4]
if __name__ == "__main__":
    for action in ("check", "audit"):
        result = subprocess.run([sys.executable, "scripts/notebook.py", action, *sys.argv[1:]], cwd=root)
        if result.returncode:
            sys.exit(result.returncode)
