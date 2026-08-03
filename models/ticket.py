"""
models/ticket.py
Modelo de dados da entidade Ticket.
Representa um chamado de suporte com metadados capturados automaticamente (data/hora, hostname e usuário da máquina).
"""

from datetime import datetime
import socket
import getpass


class Ticket:
    """Classe de domínio que representa um Ticket no sistema."""

    def __init__(self, usuario_criador, titulo: str, descricao: str = "", anexos: str = "", categoria: str = "Geral", id_usuario: int = None):
        """Inicializa um novo objeto Ticket.

        Args:
            usuario_criador (str | dict): Nome ou dicionário com dados do usuário criador.
            titulo (str): Título principal do chamado.
            descricao (str, optional): Descrição detalhada do problema. Defaults to "".
            anexos (str, optional): Nomes dos arquivos anexados (separados por ponto e vírgula). Defaults to "".
            categoria (str, optional): Categoria do chamado (ex: Hardware, Rede, Geral). Defaults to "Geral".
            id_usuario (int, optional): ID da chave estrangeira do usuário no banco. Defaults to None.
        """
        if isinstance(usuario_criador, dict):
            self.id_usuario = usuario_criador.get("id_usuario") or id_usuario
            self.usuario_criador = usuario_criador.get("nome", "Desconhecido")
        else:
            self.id_usuario = id_usuario
            self.usuario_criador = str(usuario_criador)

        self.data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.maquina_usuario = socket.gethostname()
        self.usuario_maquina = getpass.getuser()
        self.status = "Pendente"
        self.titulo = titulo
        self.descricao = descricao
        self.anexos = anexos
        self.categoria = categoria


