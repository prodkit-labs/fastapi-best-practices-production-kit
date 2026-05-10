from prodkit_fastapi_practices.checks import build_full_report, check_settings
from prodkit_fastapi_practices.fixtures import read_json


def test_production_unsafe_settings_fail() -> None:
    report = build_full_report(
        read_json("settings.production-unsafe.json"),
        read_json("observability.json"),
        read_json("deployment-decision.json"),
    )

    assert report["summary"]["fail"] == 3
    assert report["summary"]["warn"] == 2
    statuses = {check["id"]: check["status"] for check in report["checks"]}
    assert statuses["settings.debug"] == "fail"
    assert statuses["settings.secret_length"] == "fail"
    assert statuses["settings.cors"] == "fail"
    assert statuses["observability.log_fields"] == "pass"
    assert statuses["deployment.unresolved_items"] == "warn"


def test_local_settings_warn_without_failing() -> None:
    checks = check_settings(read_json("settings.local.json"))

    assert all(check["status"] != "fail" for check in checks)


def test_observability_fixture() -> None:
    fixture = read_json("observability.json")

    assert "request_id" in fixture["required_log_fields"]
    assert "http_requests_total" in fixture["required_metrics"]
