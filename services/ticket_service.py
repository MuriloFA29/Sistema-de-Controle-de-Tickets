from data.database import get_db_connection
from models.ticket import Ticket
import sqlite3


def criar_ticket(usuario_criador, titulo, descricao="", anexos="", categoria="Geral"):
    """
    Cria um ticket. O usuario_criador deve ser uma string (nome ou ID do usuário).
    """
    if isinstance(usuario_criador, dict):
        # pega o nome do usuário caso venha um dict
        usuario_criador = usuario_criador.get("nome", "Desconhecido")

    ticket = Ticket(usuario_criador, titulo, descricao, anexos, categoria)

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO tickets (usuario_criador, data_hora, maquina_usuario, usuario_maquina, status, titulo, descricao, anexos, categoria)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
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


def listar_tickets_por_usuario(usuario):
    """
    Retorna todos os tickets de um usuário.
    """
    if isinstance(usuario, dict):
        usuario = usuario.get("nome", "Desconhecido")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tickets WHERE usuario_criador = ?", (usuario,))
    resultados = cur.fetchall()
    conn.close()
    return resultados


def atualizar_ticket_status(id_ticket, novo_status):
    """
    Atualiza o status de um ticket pelo ID.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE tickets SET status = ? WHERE id_ticket = ?",
                (novo_status, id_ticket))
    conn.commit()
    conn.close()


def listar_todos_tickets():
    """Retorna todos os tickets cadastrados no sistema."""
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row  # para obter dicionários
    cur = conn.cursor()
    cur.execute("SELECT * FROM tickets ORDER BY data_hora DESC")
    tickets = cur.fetchall()
    conn.close()
    return [dict(t) for t in tickets]


def listar_tickets_concluidos():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM tickets
        WHERE status = 'Concluído'
        ORDER BY data_hora DESC
    """)

    lista = cur.fetchall()
    conn.close()
    return lista
