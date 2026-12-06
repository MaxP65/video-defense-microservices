import hashlib
import sys
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from master.reports import render_report


def test_report_preserves_denominators_and_escapes_values():
    report = render_report(
        {
            "id": "example",
            "type": "training",
            "status": "completed",
            "diagnostics": {
                "validation": {"correct": 7, "n": 18},
                "decision": "inconclusive",
            },
            "error": "<script>alert(1)</script>",
            "history": [{"train_loss": 0.8, "val_loss": 1.0}],
        }
    )
    assert "7/18" in report
    assert "38.9%" in report
    assert "<script>" not in report
    assert "&lt;script&gt;" in report
    assert "inconclusive" in report
    assert "<svg" in report
    assert "не подтверждают общую устойчивость" in report


def test_saved_experiment_reopens_without_attack(monkeypatch):
    import ml.app as ml

    monkeypatch.setattr(ml, "records", lambda kind: [])
    run = {
        "id": "saved",
        "type": "experiment",
        "status": "completed",
        "previews_file": "frames",
    }
    frames = {"clean": ["original"], "attacked": ["attack"], "purified": ["purified"]}

    def call(service, method, path, **kwargs):
        assert service == "storage" and method == "GET"
        return httpx.Response(200, json=frames if path == "/files/frames" else run)

    def no_attack(*args, **kwargs):
        raise AssertionError("history must not rerun an attack")

    monkeypatch.setattr(ml, "call", call)
    monkeypatch.setattr(ml, "fgsm", no_attack)
    with TestClient(ml.app) as client:
        result = client.get("/runs/saved").json()
        assert result["previews"] == frames
        run.pop("previews_file")
        assert "previews" not in client.get("/runs/saved").json()


def test_gui_proxy_keeps_download_headers(monkeypatch):
    import visualization.app as gui

    monkeypatch.setattr(
        gui,
        "call",
        lambda *args, **kwargs: httpx.Response(
            200,
            text="<html>report</html>",
            headers={
                "content-type": "text/html; charset=utf-8",
                "content-disposition": 'attachment; filename="report.html"',
            },
        ),
    )
    with TestClient(gui.app) as client:
        result = client.get("/api/runs/example/report")
        assert result.text == "<html>report</html>"
        assert result.headers["content-type"].startswith("text/html")
        assert "attachment" in result.headers["content-disposition"]
        assert client.get("/assets/style.css").status_code == 200
        assert client.get("/api/not-a-scenario").status_code == 404


def test_remote_import_deduplicates_and_blocks_split_leakage(monkeypatch):
    import collector.app as collector

    source = collector.sources()[0]
    content = b"video clip"
    existing = {
        "id": "existing",
        "group": source["group"],
        "split": source["split"],
        "sha256": hashlib.sha256(content).hexdigest(),
    }
    monkeypatch.setattr(collector, "records", lambda kind: [existing])
    requests = []

    def remote_request(request):
        requests.append(request)
        return httpx.Response(200, content=content)

    with httpx.Client(transport=httpx.MockTransport(remote_request)) as remote:
        monkeypatch.setattr(collector.httpx, "stream", remote.stream)
        with TestClient(collector.app) as client:
            result = client.post("/collect/remote", json={"source_id": source["id"]})
            assert result.json()["added"] == 0
            assert len(requests) == 1
            existing["split"] = "test"
            assert (
                client.post(
                    "/collect/remote", json={"source_id": source["id"]}
                ).status_code
                == 409
            )
            assert len(requests) == 1
            assert (
                client.post(
                    "/collect/remote", json={"source_id": "unknown"}
                ).status_code
                == 404
            )
