from __future__ import annotations

from prodkit_fastapi_practices.checks import build_full_report
from prodkit_fastapi_practices.fixtures import read_json, write_json


def main() -> None:
    report = build_full_report(
        read_json("settings.production-unsafe.json"),
        read_json("observability.json"),
        read_json("deployment-decision.json"),
    )
    write_json("checklist-report.json", report)
    print("Generated checklist report.")


if __name__ == "__main__":
    main()
