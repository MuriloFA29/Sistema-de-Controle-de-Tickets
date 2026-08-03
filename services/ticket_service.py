"""
services/ticket_service.py
Camada de serviços e regras de negócio para gerenciamento de tickets.
Realiza operações CRUD no SQLite para criação, listagem, atualização de status e relatórios.
"""

from data.database import get_db_connection
from models.ticket import Ticket
import sqlite3


def criar_ticket(usuario_criador, titulo: str, descricao: str = "", anexos: str = "", categoria: str = "Geral") -> Ticket:
    """Cria e persiste um novo chamado (ticket) no banco de dados SQLite.

    Args:
        usuario_criador (str | dict): Dados ou nome do usuário autor do chamado.
        titulo (str): Título principal do chamado.
        descricao (str, optional): Detalhamento do problema. Defaults to "".
        anexos (str, optional): String com nomes de arquivos anexos separados por ';'. Defaults to "".
        categoria (str, optional): Categoria do chamado. Defaults to "Geral".

    Returns:
        Ticket: Objeto Ticket instanciado e salvo.
    """
    id_usuario = None
    if isinstance(usuario_criador, dict):
        id_usuario = usuario_criador.get("id_usuario")
        nome_criador = usuario_criador.get("nome", "Desconhecido")
    else:
        nome_criador = str(usuario_criador)

    ticket = Ticket(usuario_criador, titulo, descricao, anexos, categoria, id_usuario=id_usuario)

    conn = get_db_connection()
    cur = conn.cursor()

    if not ticket.id_usuario:
        cur.execute("SELECT id_usuario FROM usuarios WHERE nome = ? OR usuario = ? LIMIT 1", (nome_criador, nome_criador))
        user_row = cur.fetchone()
        if user_row:
            ticket.id_usuario = user_row["id_usuario"]

    cur.execute("""
        INSERT INTO tickets (id_usuario, usuario_criador, data_hora, maquina_usuario, usuario_maquina, status, titulo, descricao, anexos, categoria)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        ticket.id_usuario,
        ticket.usuario_criador,
        ticket.data_hora,
        ticket.maquina_usuario,
        ticket.usuario_maquina,
        ticket.status,
        ticket.titulo,
        ticket.descricao,
        ticket.anexos,
        ticket.categoria
    ))
    conn.commit()
    conn.close()
    return ticket


def listar_tickets_por_usuario(usuario) -> list[dict]:
    """Retorna os tickets cadastrados pertencentes a um usuário específico.

    Args:
        usuario (str | dict): Nome ou dicionário com id_usuario do solicitante.

    Returns:
        list[dict]: Lista de dicionários representando cada ticket.
    """
    conn = get_db_connection()
    cur = conn.cursor()

    if isinstance(usuario, dict):
        id_user = usuario.get("id_usuario")
        nome_user = usuario.get("nome", "")
    else:
        id_user = None
        nome_user = str(usuario)

    if id_user:
        cur.execute("SELECT * FROM tickets WHERE id_usuario = ? OR usuario_criador = ? ORDER BY data_hora DESC", (id_user, nome_user))
    else:
        cur.execute("SELECT * FROM tickets WHERE usuario_criador = ? ORDER BY data_hora DESC", (nome_user,))

    resultados = cur.fetchall()
    conn.close()
    return [dict(t) for t in resultados]


def atualizar_ticket_status(id_ticket: int, novo_status: str):
    """Atualiza o status de um ticket existente (ex: Pendente -> Em andamento -> Concluído).

    Args:
        id_ticket (int): ID identificador do ticket.
        novo_status (str): Novo texto de status a ser atribuído.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE tickets SET status = ? WHERE id_ticket = ?", (novo_status, id_ticket))
    conn.commit()
    conn.close()


def listar_todos_tickets() -> list[dict]:
    """Retorna todos os tickets cadastrados no sistema ordenados do mais recente para o mais antigo.

    Returns:
        list[dict]: Lista global de chamados.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tickets ORDER BY data_hora DESC")
    tickets = cur.fetchall()
    conn.close()
    return [dict(t) for t in tickets]


def listar_tickets_concluidos() -> list[dict]:
    """Retorna todos os tickets que possuem o status 'Concluído'.

    Returns:
        list[dict]: Lista de tickets finalizados.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM tickets
        WHERE status = 'Concluído'
        ORDER BY data_hora DESC
    """)
    lista = cur.fetchall()
    conn.close()
    return [dict(t) for t in lista]


