import time

import httpx
import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def gateway(monkeypatch):
    import master.app as master
    import master.auth as auth

    monkeypatch.setattr(auth, "sessions", {})
    calls = []

    def backend(service, method, path, **kwargs):
        calls.append((service, method, path))
        if path.endswith("/health"):
            value = {"status": "ok"}
        elif (
            path in {"/models", "/runs", "/records/videos", "/sources"}
            and method == "GET"
        ):
            value = []
        else:
            value = {"id": "example", "status": "completed", "type": "experiment"}
        return httpx.Response(200, json=value)

    monkeypatch.setattr(master, "call", backend)
    with TestClient(master.app) as client:
        yield client, auth, calls


def login(client, username, **extra):
    return client.post(
        "/auth/login",
        json={"username": username, "password": username + "123", **extra},
    )


def test_anonymous_and_invalid_login_are_rejected(gateway):
    client, auth, calls = gateway
    assert client.get("/health").status_code == 200
    assert client.get("/models").status_code == 401
    assert client.post("/collect").status_code == 401
    assert not calls
    assert (
        client.post(
            "/auth/login", json={"username": "viewer", "password": "wrong"}
        ).status_code
        == 401
    )
    assert (
        client.post(
            "/auth/login", json={"username": "missing", "password": "wrong"}
        ).status_code
        == 401
    )
    assert not auth.sessions
    client.cookies.set(auth.COOKIE, "fake-session")
    assert client.get("/auth/me").status_code == 401


def test_viewer_can_read_and_download_but_cannot_write(gateway):
    client, auth, calls = gateway
    response = login(client, "viewer", role="researcher")
    assert response.json() == {"username": "viewer", "role": "viewer"}
    cookie = response.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie
    for path in [
        "/status",
        "/sources",
        "/settings",
        "/videos",
        "/batch",
        "/models",
        "/models/example",
        "/runs",
        "/runs/example",
        "/runs/example/report",
        "/runs/example/export",
    ]:
        assert client.get(path).status_code == 200, path
    before = len(calls)
    for path in [
        "/collect",
        "/collect/remote",
        "/models",
        "/models/example/train",
        "/experiments",
    ]:
        assert client.post(path, json={}).status_code == 403, path
    assert len(calls) == before
    assert client.get("/auth/me").json()["role"] == "viewer"


def test_researcher_can_write_and_logout_revokes_session(gateway):
    client, auth, calls = gateway
    assert login(client, "researcher").status_code == 200
    token = client.cookies.get(auth.COOKIE)
    for path, status in [
        ("/collect", 200),
        ("/collect/remote", 200),
        ("/models", 201),
        ("/models/example/train", 202),
        ("/experiments", 200),
    ]:
        assert client.post(path, json={}).status_code == status, path
    assert len(calls) == 5
    assert client.post("/auth/logout").status_code == 204
    assert token not in auth.sessions
    client.cookies.set(auth.COOKIE, token)
    assert client.get("/auth/me").status_code == 401


def test_expired_session_is_rejected(gateway):
    client, auth, calls = gateway
    login(client, "viewer")
    token = client.cookies.get(auth.COOKIE)
    auth.sessions[token] = ("viewer", time.time() - 1)
    assert client.get("/models").status_code == 401
    assert token not in auth.sessions and not calls


def test_gui_proxy_forwards_session_cookie(monkeypatch):
    import visualization.app as gui

    def upstream(service, method, path, **kwargs):
        assert kwargs["headers"]["cookie"] == "vcr_session=example"
        return httpx.Response(
            200,
            json={"role": "viewer"},
            headers={
                "set-cookie": "vcr_session=new; HttpOnly; SameSite=strict; Path=/"
            },
        )

    monkeypatch.setattr(gui, "call", upstream)
    with TestClient(gui.app) as client:
        client.cookies.set("vcr_session", "example")
        response = client.get("/api/auth/me")
        assert response.json()["role"] == "viewer"
        assert "HttpOnly" in response.headers["set-cookie"]
