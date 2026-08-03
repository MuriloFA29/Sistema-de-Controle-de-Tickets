"""
controllers/ticket_controller.py
Controlador intermediário do fluxo de tickets.
Conecta os eventos da interface gráfica às regras de negócio da camada de serviço.
"""

from services.ticket_service import (
    criar_ticket,
    listar_tickets_por_usuario,
    atualizar_ticket_status,
    listar_tickets_concluidos
)


def criar_ticket_flow(usuario, titulo: str, descricao: str = "", anexos: str = "", categoria: str = "Geral"):
    """Fluxo de criação de ticket via controller."""
    return criar_ticket(usuario, titulo, descricao, anexos, categoria)


def listar_tickets_flow(usuario):
    """Fluxo de listagem de tickets por usuário via controller."""
    return listar_tickets_por_usuario(usuario)


def atualizar_status_ticket_flow(id_ticket: int, novo_status: str):
    """Fluxo de atualização de status do ticket via controller."""
    atualizar_ticket_status(id_ticket, novo_status)


def listar_tickets_concluidos_flow():
    """Fluxo de obtenção de tickets finalizados via controller."""
    return listar_tickets_concluidos()


