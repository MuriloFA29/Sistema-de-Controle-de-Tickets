from datetime import datetime
import socket
import getpass


class Ticket:
    def __init__(self, usuario_criador, titulo, descricao="", anexos="", categoria="Geral"):
        """
        usuario_criador: str (nome ou ID do usuário)
        """
        self.usuario_criador = usuario_criador  # agora é string
        self.data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.maquina_usuario = socket.gethostname()
        self.usuario_maquina = getpass.getuser()
        self.status = "Pendente"
        self.titulo = titulo
        self.descricao = descricao
        self.anexos = anexos
        self.categoria = categoria
