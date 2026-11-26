import pytest

from app.api.v1 import health


class FakeResponse:
    is_success = True
    status_code = 200


class FakeClient:
    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, traceback):
        return None

    async def get(self, url, headers):
        assert url.endswith("/models")
        assert headers["Accept"] == "application/json"
        return FakeResponse()


@pytest.mark.asyncio
async def test_readiness_reports_gateway_reachability(monkeypatch):
    monkeypatch.setattr(health.httpx, "AsyncClient", lambda timeout: FakeClient())

    result = await health.readiness_check()

    assert result["status"] == "ready"
    assert result["gateway"]["reachable"] is True
    assert result["gateway"]["status_code"] == 200
