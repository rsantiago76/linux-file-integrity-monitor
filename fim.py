#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path
import yaml
from rich.console import Console

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("baseline"); b.add_argument("--config", required=True); b.add_argument("--out", required=True)
    v = sub.add_parser("verify"); v.add_argument("--config", required=True); v.add_argument("--baseline", required=True)
    args = p.parse_args()

    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    Console().print(f"[bold]Starter[/bold] {args.cmd} with config={cfg}")
    Console().print("Implement: hashing, baseline JSON, verify diff, optional inotify watch + notifications.")

if __name__ == "__main__":
    main()
