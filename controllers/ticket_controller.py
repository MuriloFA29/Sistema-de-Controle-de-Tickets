from services.ticket_service import listar_tickets_concluidos
from services.ticket_service import criar_ticket, listar_tickets_por_usuario, atualizar_ticket_status
from services.ticket_service import listar_tickets_concluidos


def criar_ticket_flow(usuario, titulo, descricao="", anexos="", categoria="Geral"):
    return criar_ticket(usuario, titulo, descricao, anexos, categoria)


def listar_tickets_flow(usuario):
    return listar_tickets_por_usuario(usuario)


def atualizar_status_ticket_flow(id_ticket, novo_status):
    atualizar_ticket_status(id_ticket, novo_status)


def listar_tickets_concluidos_flow():
    return listar_tickets_concluidos()
