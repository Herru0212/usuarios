from application.ports.usuario_repository import UsuarioRepository
from domain.usuario import Usuario

class UsuarioMemoryRepository(UsuarioRepository):

    def __init__(self):
        self.usuarios = {}

    def crear(self, usuario: Usuario):
        self.usuarios[usuario.idusuario] = usuario
        return usuario

    def listar(self):
        return list(self.usuarios.values())

    def obtener(self, idusuario: int):
        return self.usuarios.get(idusuario)

    def actualizar(self, idusuario: int, usuario: Usuario):
        if idusuario in self.usuarios:
            self.usuarios[idusuario] = usuario
            return usuario
        return None

    def eliminar(self, idusuario: int):
        return self.usuarios.pop(idusuario, None)
