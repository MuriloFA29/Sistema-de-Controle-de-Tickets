class Usuario:
    def __init__(self, id_usuario, nome, usuario, senha, tipo):
        self.id_usuario = id_usuario
        self.nome = nome
        self.usuario = usuario
        self.senha = senha
        self.tipo = tipo

    def is_admin(self):
        return self.tipo == "admin"

    def is_membro(self):
        return self.tipo == "membro"
