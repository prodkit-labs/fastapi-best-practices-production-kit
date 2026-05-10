# Contributing

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest -q
python scripts/run_checklist.py
python scripts/scan_public_boundary.py
```

Keep fixtures local and synthetic.
