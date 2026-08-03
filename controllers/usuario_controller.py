"""
controllers/usuario_controller.py
Controlador do fluxo de autenticação e gestão de usuários.
Intermedeia o cadastro de novos usuários, autenticação e gerenciamento de perfis.
"""

from services.usuario_service import (
    criar_usuario as service_criar_usuario,
    autenticar,
    existe_admin,
    listar_usuarios,
    listar_membros,
    obter_usuario_por_id,
    atualizar_login_usuario,
    deletar_usuario
)
from utils.helpers import confirmar_acao


def cadastrar_usuario(nome: str, usuario: str, senha: str, tipo: str = "membro"):
    """Cadastra um novo usuário no sistema."""
    service_criar_usuario(nome, usuario, senha, tipo)
    print(f"✅ Usuário '{nome}' cadastrado com sucesso.")


def login(usuario: str, senha: str):
    """Realiza a verificação de credenciais de login."""
    return autenticar(usuario, senha)


def verificar_existe_admin() -> bool:
    """Verifica a existência de contas de administrador no sistema."""
    return existe_admin()


def listar_usuarios_simples():
    """Exibe no terminal a lista de usuários cadastrados."""
    lista = listar_usuarios()

    print(f"{'ID':<5} {'Nome':<20} {'Usuario':<20} {'Tipo':<10}")
    print("-" * 60)

    for u in lista:
        print(f"{u['id_usuario']:<5} {u['nome']:<20} {u['usuario']:<20} {u['tipo']:<10}")


def modificar_login_flow(id_membro: int, novo_usuario: str, nova_senha: str):
    """Atualiza as credenciais de um membro existente."""
    atualizar_login_usuario(id_membro, novo_usuario, nova_senha)
    print("✅ Login atualizado com sucesso!")


def deletar_usuario_flow(id_membro: int):
    """Remove um usuário comum do sistema garantindo que administradores não sejam removidos."""
    user = obter_usuario_por_id(id_membro)
    if not user:
        print("Usuário não encontrado.")
        return

    if user["tipo"] == "admin":
        print("❌ Administradores não podem ser removidos.")
        return

    if not confirmar_acao(f"Confirmar exclusão de '{user['nome']}'? (s/n): "):
        print("Ação cancelada.")
        return

    deletar_usuario(id_membro)
    print("✅ Usuário deletado com sucesso.")

