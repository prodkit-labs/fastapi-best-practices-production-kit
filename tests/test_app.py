from fastapi.testclient import TestClient

from prodkit_fastapi_practices.app import app


def test_api_exposes_checklist_and_guard() -> None:
    client = TestClient(app)

    checklist = client.get("/checklist")
    assert checklist.status_code == 200
    assert checklist.json()["summary"]["fail"] == 3

    guard = client.get("/settings-guard")
    assert guard.status_code == 200
    assert guard.json()["summary"]["warn"] == 2
    ids = {check["id"] for check in guard.json()["checks"]}
    assert "observability.metrics" in ids
    assert "deployment.unresolved_items" in ids


def test_api_exposes_observability_and_deployment_decision() -> None:
    client = TestClient(app)

    observability = client.get("/observability")
    assert observability.status_code == 200
    assert "duration_ms" in observability.json()["required_log_fields"]

    deployment = client.get("/deployment-decision")
    assert deployment.status_code == 200
    assert deployment.json()["unresolved_items"]
