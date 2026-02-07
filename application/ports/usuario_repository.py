from abc import ABC, abstractmethod
from domain.usuario import Usuario

class UsuarioRepository(ABC):

    @abstractmethod
    def crear(self, usuario: Usuario):
        pass

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def obtener(self, idusuario: int):
        pass

    @abstractmethod
    def actualizar(self, idusuario: int, usuario: Usuario):
        pass

    @abstractmethod
    def eliminar(self, idusuario: int):
        pass
