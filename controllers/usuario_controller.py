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


# =========================================================
#  CADASTRO DE USUÁRIO
# =========================================================
def cadastrar_usuario(nome, usuario, senha, tipo="membro"):
    # chamar diretamente a função atualizada
    service_criar_usuario(nome, usuario, senha, tipo)
    print(f"✅ Usuário '{nome}' cadastrado com sucesso.")


# =========================================================
#  LOGIN
# =========================================================
def login(usuario, senha):
    return autenticar(usuario, senha)


# =========================================================
#  ADMIN EXISTENTE?
# =========================================================
def verificar_existe_admin():
    return existe_admin()


# =========================================================
#  LISTAGEM
# =========================================================
def listar_usuarios_simples():
    lista = listar_usuarios()

    print(f"{'ID':<5} {'Nome':<20} {'Usuario':<20} {'Tipo':<10}")
    print("-" * 60)

    for u in lista:
        print(
            f"{u['id_usuario']:<5} {u['nome']:<20} {u['usuario']:<20} {u['tipo']:<10}")


# =========================================================
#  MODIFICAR LOGIN
# =========================================================
def modificar_login_flow(id_membro, novo_usuario, nova_senha):
    atualizar_login_usuario(id_membro, novo_usuario, nova_senha)
    print("✅ Login atualizado com sucesso!")


# =========================================================
#  EXCLUSÃO
# =========================================================
def deletar_usuario_flow(id_membro):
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
