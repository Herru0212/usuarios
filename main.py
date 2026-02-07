from fastapi import FastAPI
from infraestructura.api.usuario_controller import router

app = FastAPI(title="Microservicio Usuarios")

app.include_router(router)
