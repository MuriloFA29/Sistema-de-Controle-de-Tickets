from data.database import get_db_connection


def criar_usuario(nome, usuario, senha, tipo):
    """
    Cria um novo usuário no sistema.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO usuarios (nome, usuario, senha, tipo)
        VALUES (?, ?, ?, ?)
    """, (nome, usuario, senha, tipo))
    conn.commit()
    conn.close()


def autenticar(usuario, senha):
    """
    Autentica um usuário pelo campo 'usuario' e senha.
    Retorna um dict com os dados do usuário ou None se inválido.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM usuarios
        WHERE usuario = ? AND senha = ?
    """, (usuario, senha))
    user = cur.fetchone()
    conn.close()
    return dict(user) if user else None


def existe_admin():
    """
    Retorna True se houver pelo menos um admin cadastrado.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) as qtd FROM usuarios WHERE tipo = 'admin'")
    count = cur.fetchone()["qtd"]
    conn.close()
    return count > 0


def listar_membros():
    """
    Retorna todos os usuários do tipo 'membro'.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios WHERE tipo = 'membro'")
    membros = cur.fetchall()
    conn.close()
    return [dict(u) for u in membros]


def listar_usuarios():
    """
    Retorna todos os usuários, ordenados pelo nome.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios ORDER BY nome ASC")
    users = cur.fetchall()
    conn.close()
    return [dict(u) for u in users]


def obter_usuario_por_id(id_usuario):
    """
    Retorna os dados de um usuário pelo ID.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios WHERE id_usuario = ?", (id_usuario,))
    user = cur.fetchone()
    conn.close()
    return dict(user) if user else None


def atualizar_login_usuario(id_usuario, usuario, senha):
    """
    Atualiza usuário e senha de um usuário existente.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE usuarios
        SET usuario=?, senha=?
        WHERE id_usuario=?
    """, (usuario, senha, id_usuario))
    conn.commit()
    conn.close()


def deletar_usuario(id_usuario):
    """
    Remove um usuário do sistema pelo ID.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM usuarios WHERE id_usuario=?", (id_usuario,))
    conn.commit()
    conn.close()
