# ui/windows/trello_window.py
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame, QScrollArea, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt

from services.ticket_service import (
    listar_tickets_por_usuario,
    listar_todos_tickets,
    atualizar_ticket_status
)

from ui.components.trello_card import TrelloCard
from ui.dialogs.ticket_detail_dialog import TicketDetailDialog
from ui.dialogs.criar_ticket_dialog import CriarTicketDialog
from ui.styles import BUTTON_STYLE, PRIMARY_BUTTON_STYLE


class TrelloColumn(QFrame):
    """Coluna individual do Kanban com barra de rolagem e contador."""
    def __init__(self, titulo, status, color_accent="#3B82F6", parent_window=None):
        super().__init__()

        self.status = status
        self.color_accent = color_accent
        self.parent_window = parent_window
        self.setAcceptDrops(True)
        self.setMinimumWidth(320)

        self.setup_ui(titulo)

    def setup_ui(self, titulo):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        # Cabeçalho da coluna
        header_layout = QHBoxLayout()
        header_layout.setSpacing(8)

        # Pill do status
        self.badge_indicator = QLabel()
        self.badge_indicator.setFixedSize(10, 18)
        self.badge_indicator.setStyleSheet(f"background-color: {self.color_accent}; border-radius: 4px;")

        self.lbl_titulo = QLabel(titulo)
        self.lbl_titulo.setStyleSheet("font-size: 15px; font-weight: 700;")

        self.lbl_count = QLabel("0")
        self.lbl_count.setStyleSheet(
            "background-color: rgba(140, 140, 140, 0.15); font-weight: 700; "
            "font-size: 12px; padding: 2px 8px; border-radius: 10px;"
        )

        header_layout.addWidget(self.badge_indicator)
        header_layout.addWidget(self.lbl_titulo)
        header_layout.addStretch()
        header_layout.addWidget(self.lbl_count)

        layout.addLayout(header_layout)

        # Scroll Area para os cards da coluna
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        self.scroll_content = QWidget()
        self.cards_container = QVBoxLayout(self.scroll_content)
        self.cards_container.setContentsMargins(2, 2, 2, 2)
        self.cards_container.setSpacing(8)
        self.cards_container.addStretch()

        self.scroll.setWidget(self.scroll_content)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

        self.setStyleSheet(f"""
            TrelloColumn {{
                background-color: rgba(140, 140, 140, 0.05);
                border-radius: 12px;
                border: 1px solid rgba(140, 140, 140, 0.18);
            }}
        """)

    def set_count(self, count: int):
        self.lbl_count.setText(str(count))

    # ------ Drag & Drop --------------------------------------------------
    def dragEnterEvent(self, event):
        event.acceptProposedAction()
        self.setStyleSheet(f"""
            TrelloColumn {{
                background-color: rgba(37, 99, 235, 0.08);
                border-radius: 12px;
                border: 2px dashed #2563EB;
            }}
        """)

    def dragLeaveEvent(self, event):
        self.setStyleSheet(f"""
            TrelloColumn {{
                background-color: rgba(140, 140, 140, 0.05);
                border-radius: 12px;
                border: 1px solid rgba(140, 140, 140, 0.18);
            }}
        """)

    def dropEvent(self, event):
        self.setStyleSheet(f"""
            TrelloColumn {{
                background-color: rgba(140, 140, 140, 0.05);
                border-radius: 12px;
                border: 1px solid rgba(140, 140, 140, 0.18);
            }}
        """)

        try:
            id_ticket = int(event.mimeData().text())
            atualizar_ticket_status(id_ticket, self.status)
            event.acceptProposedAction()
            if self.parent_window:
                self.parent_window.recarregar()
        except Exception as exc:
            print(f"Erro no drop: {exc}")


class TrelloWindow(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario

        self.setWindowTitle("📊 Quadro Kanban - Gerenciamento de Tickets")
        self.setMinimumSize(1150, 680)

        self.setup_ui()
        self.recarregar()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 18, 20, 18)
        main_layout.setSpacing(14)

        # Cabeçalho Principal
        top_bar = QHBoxLayout()
        top_bar.setSpacing(12)

        header_title = QLabel("📊 Quadro Kanban")
        header_title.setStyleSheet("font-size: 22px; font-weight: 700;")
        top_bar.addWidget(header_title)

        self.lbl_stats = QLabel("Total: 0 tickets")
        self.lbl_stats.setStyleSheet("font-size: 13px; opacity: 0.75; font-weight: 500;")
        top_bar.addWidget(self.lbl_stats)

        top_bar.addStretch()

        btn_refresh = QPushButton("🔄 Atualizar")
        btn_refresh.setMinimumHeight(38)
        btn_refresh.setCursor(Qt.PointingHandCursor)
        btn_refresh.setStyleSheet(BUTTON_STYLE)
        btn_refresh.clicked.connect(self.recarregar)
        top_bar.addWidget(btn_refresh)

        btn_novo = QPushButton("➕ Novo Ticket")
        btn_novo.setMinimumHeight(38)
        btn_novo.setCursor(Qt.PointingHandCursor)
        btn_novo.setStyleSheet(PRIMARY_BUTTON_STYLE)
        btn_novo.clicked.connect(self.novo_ticket)
        top_bar.addWidget(btn_novo)

        main_layout.addLayout(top_bar)

        # Colunas do Kanban
        columns_layout = QHBoxLayout()
        columns_layout.setSpacing(16)

        self.coluna_pendente = TrelloColumn("Pendente", "Pendente", color_accent="#64748B", parent_window=self)
        self.coluna_andamento = TrelloColumn("Em andamento", "Em andamento", color_accent="#F59E0B", parent_window=self)
        self.coluna_concluido = TrelloColumn("Concluído", "Concluído", color_accent="#10B981", parent_window=self)

        columns_layout.addWidget(self.coluna_pendente)
        columns_layout.addWidget(self.coluna_andamento)
        columns_layout.addWidget(self.coluna_concluido)

        main_layout.addLayout(columns_layout)
        self.setLayout(main_layout)

    def recarregar(self):
        """Atualiza todas as colunas do quadro."""
        colunas = [self.coluna_pendente, self.coluna_andamento, self.coluna_concluido]

        # Limpar cards das colunas
        for col in colunas:
            while col.cards_container.count():
                item = col.cards_container.takeAt(0)
                w = item.widget()
                if w:
                    w.deleteLater()

        # Buscar tickets
        if self.usuario.get("tipo") == "admin":
            tickets = listar_todos_tickets()
        else:
            tickets = listar_tickets_por_usuario(self.usuario)

        counts = {"Pendente": 0, "Em andamento": 0, "Concluído": 0}

        for t in tickets:
            status = str(t.get("status", "Pendente"))

            card = TrelloCard(t, usuario=self.usuario, on_click=self.visualizar_ticket)

            if "pendente" in status.lower():
                self.coluna_pendente.cards_container.addWidget(card)
                counts["Pendente"] += 1
            elif "andamento" in status.lower() or "triagem" in status.lower():
                self.coluna_andamento.cards_container.addWidget(card)
                counts["Em andamento"] += 1
            elif "concl" in status.lower():
                self.coluna_concluido.cards_container.addWidget(card)
                counts["Concluído"] += 1

        # Adicionar stretch final em cada coluna
        for col in colunas:
            col.cards_container.addStretch()

        self.coluna_pendente.set_count(counts["Pendente"])
        self.coluna_andamento.set_count(counts["Em andamento"])
        self.coluna_concluido.set_count(counts["Concluído"])

        self.lbl_stats.setText(f"Total: {len(tickets)} ticket(s)")

    def visualizar_ticket(self, ticket):
        dlg = TicketDetailDialog(ticket, self.usuario, parent=self)
        if dlg.exec():
            self.recarregar()

    def novo_ticket(self):
        dlg = CriarTicketDialog(self.usuario, parent=self)
        if dlg.exec():
            self.recarregar()

