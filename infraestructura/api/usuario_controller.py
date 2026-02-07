from fastapi import APIRouter, HTTPException
from domain.usuario import Usuario
from application.services.usuario_service import UsuarioService
from infraestructura.adapters.usuario_memory_repository import UsuarioMemoryRepository

router = APIRouter()

repo = UsuarioMemoryRepository()
service = UsuarioService(repo)


@router.post("/usuarios")
def crear(usuario: Usuario):
    return service.crear_usuario(usuario)


@router.get("/usuarios")
def listar():
    return service.listar_usuarios()


@router.get("/usuarios/{idusuario}")
def obtener(idusuario: int):
    usuario = service.obtener_usuario(idusuario)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@router.put("/usuarios/{idusuario}")
def actualizar(idusuario: int, usuario: Usuario):
    actualizado = service.actualizar_usuario(idusuario, usuario)
    if not actualizado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return actualizado


@router.delete("/usuarios/{idusuario}")
def eliminar(idusuario: int):
    eliminado = service.eliminar_usuario(idusuario)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"mensaje": "Usuario eliminado"}
