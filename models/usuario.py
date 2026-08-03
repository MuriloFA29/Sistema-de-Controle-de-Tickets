"""
models/usuario.py
Modelo de dados da entidade Usuario.
Representa um usuário cadastrado no sistema (Administrador ou Membro).
"""


class Usuario:
    """Classe de domínio que representa um Usuário no sistema."""

    def __init__(self, id_usuario: int, nome: str, usuario: str, senha: str, tipo: str):
        """Inicializa um novo objeto Usuario.

        Args:
            id_usuario (int): Identificador único (Primary Key).
            nome (str): Nome completo do usuário.
            usuario (str): Nome de login único.
            senha (str): Hash SHA-256 da senha.
            tipo (str): Perfil de acesso ('admin' ou 'membro').
        """
        self.id_usuario = id_usuario
        self.nome = nome
        self.usuario = usuario
        self.senha = senha
        self.tipo = tipo

    def is_admin(self) -> bool:
        """Verifica se o usuário possui perfil Administrador."""
        return self.tipo == "admin"

    def is_membro(self) -> bool:
        """Verifica se o usuário possui perfil Membro."""
        return self.tipo == "membro"

