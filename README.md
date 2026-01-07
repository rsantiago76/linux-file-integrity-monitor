# linux-file-integrity-monitor

Baseline file hashes and detect drift (scheduled scans or real-time watch).

## Quick start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python fim.py baseline --config configs/default.yml --out baseline.json
python fim.py verify --baseline baseline.json --config configs/default.yml
```

## Repo layout
```text
linux-file-integrity-monitor/
  configs/
    default.yml
  fim/
    baseline.py
    verify.py
    watch.py
  systemd/
    fim-scan.service
    fim-scan.timer
  fim.py

```

## Next steps (cloning the pattern from linux-hardening-toolkit)
- Add config-driven checks/rules (YAML)
- Generate evidence reports (`reports/latest.json` + `reports/latest.md`)
- Add safe remediation/automation scripts
- Add GitHub Actions CI (lint/test)
