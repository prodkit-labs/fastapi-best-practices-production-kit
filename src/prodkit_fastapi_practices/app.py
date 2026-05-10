from __future__ import annotations

from fastapi import FastAPI

from prodkit_fastapi_practices import __version__
from prodkit_fastapi_practices.checks import build_full_report
from prodkit_fastapi_practices.fixtures import read_json

app = FastAPI(title="FastAPI Best Practices Production Kit", version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.get("/checklist")
def checklist() -> dict[str, object]:
    return read_json("checklist-report.json")


@app.get("/settings-guard")
def settings_guard() -> dict[str, object]:
    settings = read_json("settings.production-unsafe.json")
    return build_full_report(
        settings,
        read_json("observability.json"),
        read_json("deployment-decision.json"),
    )


@app.get("/observability")
def observability() -> dict[str, object]:
    return read_json("observability.json")


@app.get("/deployment-decision")
def deployment_decision() -> dict[str, object]:
    return read_json("deployment-decision.json")
