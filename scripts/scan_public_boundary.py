from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_PARTS = [
    ("aff" + "iliate", "strategy"),
    ("opportunity", "pool"),
    ("rev" + "enue",),
    ("private", "pricing"),
    ("sales", "script"),
    ("customer", "data"),
]
SKIP_DIRS = {".git", ".venv", "build", "dist", ".pytest_cache", ".ruff_cache"}


def main() -> None:
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts) or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for parts in BLOCKED_PARTS:
            if " ".join(parts) in text:
                findings.append(f"{path.relative_to(ROOT)}: blocked phrase")
    if findings:
        raise SystemExit("Public boundary scan failed:\n" + "\n".join(findings))
    print("Boundary scan passed.")


if __name__ == "__main__":
    main()
