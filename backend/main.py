# backend/main.py
from fastapi import FastAPI

def create_app() -> FastAPI:
    app = FastAPI(title="Kavak – Agente Comercial", version="0.1.0")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app

# Uvicorn target => "main:app"
app = create_app()
