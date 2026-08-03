from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea, QHBoxLayout, QPushButton, QFrame, QSizePolicy
from PySide6.QtCore import Qt

from ui.components.ticket_card import TicketCard
from ui.dialogs.ticket_detail_dialog import TicketDetailDialog
from ui.dialogs.criar_ticket_dialog import CriarTicketDialog
from ui.styles import BUTTON_STYLE

from services.ticket_service import (
    listar_tickets_por_usuario,
    listar_todos_tickets
)


class TicketListWindow(QWidget):
    def __init__(self, usuario, admin=False):
        super().__init__()
        self.usuario = usuario
        self.admin = admin

        self.setWindowTitle(
            "Todos os Tickets" if admin else f"Meus Tickets - {usuario['nome']}"
        )
        self.setMinimumSize(900, 600)

        self.setup_ui()
        self.carregar_tickets()

    # ================================================================
    #   UI
    # ================================================================
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Cabeçalho com título e ações
        header_layout = QHBoxLayout()
        title = QLabel(self.windowTitle())
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        btn_refresh = QPushButton("🔄 Atualizar")
        btn_refresh.setMinimumHeight(36)
        btn_refresh.clicked.connect(self.carregar_tickets)
        btn_refresh.setStyleSheet(BUTTON_STYLE)
        btn_refresh.setCursor(Qt.PointingHandCursor)
        header_layout.addWidget(btn_refresh)

        if not self.admin:
            from ui.styles import PRIMARY_BUTTON_STYLE
            btn_novo = QPushButton("➕ Novo Ticket")
            btn_novo.setMinimumHeight(36)
            btn_novo.clicked.connect(self.novo_ticket)
            btn_novo.setStyleSheet(PRIMARY_BUTTON_STYLE)
            btn_novo.setCursor(Qt.PointingHandCursor)
            header_layout.addWidget(btn_novo)

        layout.addLayout(header_layout)

        # Área rolável
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setContentsMargins(6, 6, 6, 6)
        self.scroll_layout.setSpacing(10)

        # garante que conteúdos permaneçam no topo
        self.scroll_layout.addStretch(0)

        self.scroll.setWidget(self.scroll_content)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

    # ================================================================
    #   Carregar Tickets
    # ================================================================

    def carregar_tickets(self):
        """Carrega e exibe os tickets no layout de rolagem."""

        tickets = (
            listar_todos_tickets()
            if self.admin
            else listar_tickets_por_usuario(self.usuario['nome'])
        )

        def is_finalizado(ticket):
            # sqlite3.Row permite acesso por chave como um dicionário
            status = str(ticket["status"]).lower()
            return any(chave in status for chave in ("concl", "cancel"))

        tickets = [t for t in tickets if not is_finalizado(t)]

        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        if not tickets:
            msg = QLabel("Nenhum ticket encontrado.")
            msg.setAlignment(Qt.AlignCenter)
            msg.setStyleSheet("font-size: 16px;")
            self.scroll_layout.addWidget(msg)
            self.scroll_layout.addStretch()
            return

        for idx, ticket in enumerate(tickets):
            card = TicketCard(
                ticket,
                usuario=self.usuario,
                visualizar_callback=self.visualizar_ticket
            )
            card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            self.scroll_layout.addWidget(card)

            if idx < len(tickets) - 1:
                line = QFrame()
                line.setFrameShape(QFrame.HLine)
                line.setFrameShadow(QFrame.Sunken)
                self.scroll_layout.addWidget(line)

        self.scroll_layout.addStretch()

    # ================================================================
    #   Visualizar Ticket (com edição para admin)
    # ================================================================

    def visualizar_ticket(self, ticket):
        # admin pode editar status, membro não
        dlg = TicketDetailDialog(ticket, self.usuario)
        if dlg.exec():
            # se houve alterações (aceitar) recarrega lista
            self.carregar_tickets()

    def novo_ticket(self):
        dlg = CriarTicketDialog(self.usuario, parent=self)
        if dlg.exec():
            # recarrega lista após criar
            self.carregar_tickets()

    def _action_button_style(self):
        return BUTTON_STYLE
