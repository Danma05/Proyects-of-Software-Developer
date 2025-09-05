# ArrendApp (MVC) — FastAPI + SQLAlchemy + JS

## Requisitos
- Python 3.10+
- pip

## Instalación y ejecución
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

UI mínima: http://127.0.0.1:8000/static/index.html  
Docs API: http://127.0.0.1:8000/docs

## Estructura
- app/ (backend FastAPI, MVC)
- static/ (frontend JS + CSS)
