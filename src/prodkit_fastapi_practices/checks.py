from __future__ import annotations

from typing import Any, Literal

Status = Literal["pass", "warn", "fail"]


def check_settings(settings: dict[str, Any]) -> list[dict[str, str]]:
    environment = settings["environment"]
    checks = [
        _result(
            "settings.environment",
            "settings",
            "pass" if environment in {"local", "staging", "production"} else "fail",
            f"environment is {environment}",
            "Use local, staging, or production.",
        ),
        _result(
            "settings.debug",
            "settings",
            "fail" if environment == "production" and settings["debug"] else "pass",
            "debug is enabled" if settings["debug"] else "debug is disabled",
            "Disable debug in production.",
        ),
        _result(
            "settings.secret_length",
            "settings",
            "pass" if len(settings["secret_key"]) >= 32 else "fail",
            "secret length checked",
            "Use at least 32 characters for production secrets.",
        ),
        _result(
            "settings.docs_exposure",
            "settings",
            (
                "warn"
                if environment == "production" and settings["docs_enabled"]
                else "pass"
            ),
            "docs endpoint exposure checked",
            "Disable public docs or protect them in production.",
        ),
        _result(
            "settings.cors",
            "settings",
            (
                "fail"
                if environment == "production" and "*" in settings["cors_origins"]
                else "pass"
            ),
            "cors origins checked",
            "Use explicit origins in production.",
        ),
    ]
    return checks


def build_report(settings: dict[str, Any]) -> dict[str, Any]:
    checks = check_settings(settings)
    return summarize(checks)


def build_full_report(
    settings: dict[str, Any],
    observability: dict[str, Any],
    deployment: dict[str, Any],
) -> dict[str, Any]:
    checks = [
        *check_settings(settings),
        *check_observability(observability),
        *check_deployment(deployment),
    ]
    return summarize(checks)


def check_observability(observability: dict[str, Any]) -> list[dict[str, str]]:
    return [
        _result(
            "observability.log_fields",
            "observability",
            "pass" if "request_id" in observability["required_log_fields"] else "fail",
            "required log fields checked",
            "Include request_id in structured logs.",
        ),
        _result(
            "observability.metrics",
            "observability",
            "pass"
            if "http_requests_total" in observability["required_metrics"]
            else "fail",
            "required metrics checked",
            "Expose request count metrics.",
        ),
    ]


def check_deployment(deployment: dict[str, Any]) -> list[dict[str, str]]:
    unresolved = deployment["unresolved_items"]
    return [
        _result(
            "deployment.unresolved_items",
            "deployment",
            "warn" if unresolved else "pass",
            "deployment decisions checked",
            "Resolve deployment decisions before production rollout.",
        )
    ]


def summarize(checks: list[dict[str, str]]) -> dict[str, Any]:
    return {
        "summary": {
            "pass": sum(1 for check in checks if check["status"] == "pass"),
            "warn": sum(1 for check in checks if check["status"] == "warn"),
            "fail": sum(1 for check in checks if check["status"] == "fail"),
        },
        "checks": checks,
    }


def _result(
    check_id: str,
    category: str,
    status: Status,
    reason: str,
    next_action: str,
) -> dict[str, str]:
    return {
        "id": check_id,
        "category": category,
        "status": status,
        "reason": reason,
        "next_action": next_action,
    }
