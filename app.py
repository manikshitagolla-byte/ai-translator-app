from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from deep_translator import GoogleTranslator

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"translation": ""}
    )


@app.post("/", response_class=HTMLResponse)
async def translate(
    request: Request, text: str = Form(...), target_language: str = Form(...)
):
    translated = GoogleTranslator(source="auto", target=target_language).translate(text)

    return templates.TemplateResponse(
        request=request, name="index.html", context={"translation": translated}
    )
