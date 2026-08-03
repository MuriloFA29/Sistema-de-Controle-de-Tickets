"""
services/usuario_service.py
Camada de serviço para gerenciamento de contas de usuário e autenticação.
Implementa segurança via hash SHA-256 e migração transparente de senhas legadas.
"""

from data.database import get_db_connection
from utils.security import hash_sha256


def criar_usuario(nome: str, usuario: str, senha: str, tipo: str):
    """Cria um novo usuário no banco de dados com senha criptografada via SHA-256.

    Args:
        nome (str): Nome completo do usuário.
        usuario (str): Nome de login (único).
        senha (str): Senha em texto puro (será convertida em hash SHA-256).
        tipo (str): Perfil do usuário ('admin' ou 'membro').
    """
    senha_hash = hash_sha256(senha)
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO usuarios (nome, usuario, senha, tipo)
        VALUES (?, ?, ?, ?)
    """, (nome, usuario, senha_hash, tipo))
    conn.commit()
    conn.close()


def autenticar(usuario: str, senha: str) -> dict | None:
    """Autentica o usuário comparando o hash SHA-256 da senha.
    Possui suporte a migração automática transparente se a senha estivesse salva em texto puro.

    Args:
        usuario (str): Login do usuário.
        senha (str): Senha digitada no formulário de login.

    Returns:
        dict | None: Dicionário com os dados do usuário autenticado ou None se incorreto.
    """
    senha_hash = hash_sha256(senha)
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM usuarios
        WHERE usuario = ?
    """, (usuario,))
    user = cur.fetchone()

    if not user:
        conn.close()
        return None

    user_dict = dict(user)
    senha_banco = user_dict["senha"]

    if senha_banco == senha_hash or senha_banco == senha:
        # Migração transparente: atualiza para hash SHA-256 no primeiro login válido
        if senha_banco == senha and senha_banco != senha_hash:
            cur.execute("UPDATE usuarios SET senha = ? WHERE id_usuario = ?", (senha_hash, user_dict["id_usuario"]))
            conn.commit()
            user_dict["senha"] = senha_hash

        conn.close()
        return user_dict

    conn.close()
    return None


def existe_admin() -> bool:
    """Verifica se existe ao menos um usuário com perfil Administrador cadastrado."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) as qtd FROM usuarios WHERE tipo = 'admin'")
    count = cur.fetchone()["qtd"]
    conn.close()
    return count > 0


def listar_membros() -> list[dict]:
    """Retorna todos os usuários com o perfil 'membro'."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios WHERE tipo = 'membro'")
    membros = cur.fetchall()
    conn.close()
    return [dict(u) for u in membros]


def listar_usuarios() -> list[dict]:
    """Retorna todos os usuários cadastrados ordenados pelo nome."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios ORDER BY nome ASC")
    users = cur.fetchall()
    conn.close()
    return [dict(u) for u in users]


def obter_usuario_por_id(id_usuario: int) -> dict | None:
    """Obtém os dados completos de um usuário através do id_usuario."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios WHERE id_usuario = ?", (id_usuario,))
    user = cur.fetchone()
    conn.close()
    return dict(user) if user else None


def atualizar_login_usuario(id_usuario: int, usuario: str, senha: str):
    """Atualiza o nome de usuário e re-criptografa a nova senha com hash SHA-256."""
    senha_hash = hash_sha256(senha)
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE usuarios
        SET usuario=?, senha=?
        WHERE id_usuario=?
    """, (usuario, senha_hash, id_usuario))
    conn.commit()
    conn.close()


def deletar_usuario(id_usuario: int):
    """Remove o cadastro do usuário pelo id_usuario."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM usuarios WHERE id_usuario=?", (id_usuario,))
    conn.commit()
    conn.close()

