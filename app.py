from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="DevOps practice app")

# отдаем статику из папки static
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def index():
    """Простейший фронт, который дергает API."""
    index_file = BASE_DIR / "static" / "index.html"
    if index_file.exists():
        return index_file.read_text(encoding="utf-8")
    return "<h1>Index not found</h1>"


@app.get("/api/health")
async def health():
    """Эндпоинт для проверки живости сервиса."""
    return {"status": "ok"}


@app.get("/api/info")
async def info():
    """Пример простого бэкенд-метода."""
    return {
        "app": "devops-practice",
        "description": "Simple FastAPI app for Linux+systemd practice",
    }
