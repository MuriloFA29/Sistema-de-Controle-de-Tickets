# ui/windows/trello_window.py
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame
)
from PySide6.QtCore import Qt

from services.ticket_service import (
    listar_tickets_por_usuario,
    listar_todos_tickets,
    atualizar_ticket_status
)

from ui.components.trello_card import TrelloCard


# =====================================================================
#   COLUNA DO TRELLO
# =====================================================================
class TrelloColumn(QFrame):
    def __init__(self, titulo, status):
        super().__init__()

        self.status = status  # Status que esta coluna representa
        self.setAcceptDrops(True)
        self.setMinimumWidth(300)

        # Tema claro Win11
        self.setStyleSheet("""
            QFrame {
                background-color: #f5f5f5;
                border-radius: 12px;
                border: 1px solid #dcdcdc;
                padding: 10px;
            }
            QLabel {
                color: #000;
                font-size: 18px;
                font-weight: bold;
            }
        """)

        layout = QVBoxLayout()

        titulo_lbl = QLabel(titulo)
        titulo_lbl.setAlignment(Qt.AlignCenter)

        self.cards_container = QVBoxLayout()

        layout.addWidget(titulo_lbl)
        layout.addLayout(self.cards_container)
        layout.addStretch()

        self.setLayout(layout)

    # ------ Drag & Drop --------------------------------------------------
    def dragEnterEvent(self, event):
        event.acceptProposedAction()

    def dropEvent(self, event):
        """Quando o usuário solta um ticket na coluna."""
        id_ticket = int(event.mimeData().text())

        atualizar_ticket_status(id_ticket, self.status)

        event.acceptProposedAction()
        self.parent().recarregar()   # Atualiza o board inteiro


# =====================================================================
#   JANELA PRINCIPAL DO TRELLO
# =====================================================================
class TrelloWindow(QWidget):
    def __init__(self, usuario):
        super().__init__()

        self.usuario = usuario

        self.setWindowTitle("Quadro Trello - Tickets")
        self.setMinimumSize(1200, 650)

        self.setup_ui()
        self.recarregar()

    # -----------------------------------------------------------------
    def setup_ui(self):
        layout = QHBoxLayout()

        # Status REAIS do sistema
        self.coluna_pendente = TrelloColumn("Pendente", "Pendente")
        self.coluna_andamento = TrelloColumn("Em andamento", "Em andamento")
        self.coluna_concluido = TrelloColumn("Concluído", "Concluído")

        layout.addWidget(self.coluna_pendente)
        layout.addWidget(self.coluna_andamento)
        layout.addWidget(self.coluna_concluido)

        self.setLayout(layout)

    # -----------------------------------------------------------------
    def recarregar(self):
        """Atualiza todas as colunas com os tickets corretos."""
        # Limpa cada coluna
        for coluna in [
            self.coluna_pendente,
            self.coluna_andamento,
            self.coluna_concluido
        ]:
            for i in reversed(range(coluna.cards_container.count())):
                w = coluna.cards_container.itemAt(i).widget()
                if w:
                    w.deleteLater()

        # Admin vê tudo, membro vê apenas seus tickets
        if self.usuario["tipo"] == "admin":
            tickets = listar_todos_tickets()
        else:
            tickets = listar_tickets_por_usuario(self.usuario["nome"])

        # Distribuição
        for t in tickets:
            card = TrelloCard(t)

            status = t["status"]

            if status == "Pendente":
                self.coluna_pendente.cards_container.addWidget(card)

            elif status == "Em andamento":
                self.coluna_andamento.cards_container.addWidget(card)

            elif status == "Concluído":
                self.coluna_concluido.cards_container.addWidget(card)
