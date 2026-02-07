from pydantic import BaseModel

class Usuario(BaseModel):
    idusuario: int
    nombre: str
    email: str