from fastapi import Body, Depends, Request
from fastapi.responses import HTMLResponse, JSONResponse

from common import CONFIG, application, call
from master.auth import authorize, router
from master.reports import render_report


app = application("master", dependencies=[Depends(authorize)])
app.include_router(router)


@app.get("/status")
def status():
    result = {"master": {"service": "master", "status": "ok"}}
    for service in ("storage", "collector", "ml"):
        try:
            result[service] = call(service, "GET", "/health").json()
        except Exception:
            result[service] = {"status": "unavailable"}
    return result


@app.post("/collect")
def collect():
    return call("collector", "POST", "/collect").json()


@app.get("/sources")
def sources():
    return call("collector", "GET", "/sources").json()


@app.post("/collect/remote")
def collect_remote(body: dict = Body(...)):
    return call("collector", "POST", "/collect/remote", json=body).json()


@app.get("/settings")
def settings():
    return {
        **{
            key: CONFIG["ml"][key]
            for key in (
                "classes",
                "frames",
                "size",
                "height",
                "epochs",
                "epsilon",
                "sampling",
                "noise_sigma",
            )
        },
        "api_port": CONFIG["ports"]["master"],
    }


@app.get("/videos")
def videos():
    return call("storage", "GET", "/records/videos").json()


@app.get("/batch")
def batch(request: Request):
    return call("collector", "GET", "/batch", params=request.query_params).json()


@app.get("/models")
def models():
    return call("ml", "GET", "/models").json()


@app.post("/models", status_code=201)
def create_model(body: dict = Body(...)):
    return call("ml", "POST", "/models", json=body).json()


@app.get("/models/{model_id}")
def summary(model_id: str):
    return call("ml", "GET", "/models/" + model_id).json()


@app.post("/models/{model_id}/train", status_code=202)
def train(model_id: str, body: dict = Body(...)):
    return call("ml", "POST", f"/models/{model_id}/train", json=body).json()


@app.get("/runs")
def runs():
    return call("ml", "GET", "/runs").json()


@app.get("/runs/{run_id}")
def get_run(run_id: str):
    return call("ml", "GET", "/runs/" + run_id).json()


@app.get("/runs/{run_id}/report")
def report(run_id: str):
    run = get_run(run_id)
    return HTMLResponse(
        render_report(run),
        headers={
            "Content-Disposition": f'attachment; filename="report-{run["id"]}.html"'
        },
    )


@app.get("/runs/{run_id}/export")
def export(run_id: str):
    run = get_run(run_id)
    run.pop("previews", None)
    return JSONResponse(
        run,
        headers={"Content-Disposition": f'attachment; filename="run-{run["id"]}.json"'},
    )


@app.post("/experiments")
def experiment(body: dict = Body(...)):
    return call("ml", "POST", "/experiments", json=body).json()
