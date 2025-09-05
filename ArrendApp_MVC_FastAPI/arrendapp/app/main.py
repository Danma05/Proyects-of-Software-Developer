from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .db import Base, engine
from .controllers import viviendas, arriendos

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ArrendApp")
app.include_router(viviendas.router)
app.include_router(arriendos.router)

# servir frontend estático
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def root():
    return {"ok": True, "msg": "ArrendApp API. Ir a /static para UI simple."}
