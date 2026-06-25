from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import config


app = FastAPI(
    title=config.APP_NAME,
    version="0.1.0",
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static",
)

app.mount(
    "/outputs",
    StaticFiles(directory="outputs"),
    name="outputs",
)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "title": config.APP_NAME,
        },
    )


@app.get("/health")
async def health():

    return {
        "status": "ok",
        "application": config.APP_NAME,
    }