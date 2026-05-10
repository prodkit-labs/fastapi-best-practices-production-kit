from __future__ import annotations

from fastapi.testclient import TestClient

from prodkit_fastapi_practices.app import app


def main() -> None:
    client = TestClient(app)
    for path in [
        "/health",
        "/checklist",
        "/settings-guard",
        "/observability",
        "/deployment-decision",
    ]:
        response = client.get(path)
        response.raise_for_status()
        print(path, response.json())


if __name__ == "__main__":
    main()
