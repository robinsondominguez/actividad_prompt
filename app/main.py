from fastapi import FastAPI
from app.config.database import engine, Base

# IMPORTS CORRECTOS (directos)
from app.routers.computer_router import router as computer_router
from app.routers.camper_router import router as camper_router
from app.routers.assignment_router import router as assignment_router

from app.data.initializer import init_data

# Crear app
app = FastAPI(
    title="Campuslands Computer Control API",
    description="Sistema de control interno de computadores",
    version="1.0.0"
)

# Crear tablas
Base.metadata.create_all(bind=engine)

# Registrar routers
app.include_router(computer_router)
app.include_router(camper_router)
app.include_router(assignment_router)

# Inicializar datos
init_data()

# Endpoint base (health check)
@app.get("/")
def root():
    return {"message": "API funcionando correctamente 🚀"}