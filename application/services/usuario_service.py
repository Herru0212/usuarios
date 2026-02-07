from application.ports.usuario_repository import UsuarioRepository
from domain.usuario import Usuario

class UsuarioService:

    def __init__(self, repository: UsuarioRepository):
        self.repository = repository

    def crear_usuario(self, usuario: Usuario):
        return self.repository.crear(usuario)

    def listar_usuarios(self):
        return self.repository.listar()

    def obtener_usuario(self, idusuario: int):
        return self.repository.obtener(idusuario)

    def actualizar_usuario(self, idusuario: int, usuario: Usuario):
        return self.repository.actualizar(idusuario, usuario)

    def eliminar_usuario(self, idusuario: int):
        return self.repository.eliminar(idusuario)
