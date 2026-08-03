from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QSizePolicy
from PySide6.QtCore import Qt

from ui.styles import CARD_STYLE


class TicketCard(QWidget):
    def __init__(self, ticket, usuario=None, on_click=None, visualizar_callback=None):
        super().__init__()

        self.ticket = dict(ticket)
        self.usuario = usuario
        self.on_click = on_click or visualizar_callback

        self.setCursor(Qt.PointingHandCursor)
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(14, 12, 14, 12)
        main_layout.setSpacing(8)

        # Título
        titulo = QLabel(f"📌 {self.ticket.get('titulo', '')}")
        titulo.setStyleSheet("font-weight: 600; font-size: 15px;")
        titulo.setWordWrap(True)

        # Linha de meta: status, categoria e data
        meta_layout = QHBoxLayout()
        meta_layout.setSpacing(10)

        status_text = str(self.ticket.get('status', 'Pendente'))
        categoria_text = str(self.ticket.get('categoria', 'Geral'))
        data_text = str(self.ticket.get('data_hora', ''))

        status_map = {
            'pendente': '#64748B',      # Slate
            'triagem': '#0284C7',       # Sky Blue
            'em andamento': '#D97706',  # Amber/Orange
            'concluído': '#16A34A',     # Green
            'concluido': '#16A34A',     # Green
            'cancelado': '#DC2626'      # Red
        }

        key = status_text.strip().lower()
        status_color = status_map.get(key, '#64748B')

        status_badge = QLabel(f"  {status_text}  ")
        status_badge.setStyleSheet(
            f"background-color: {status_color}; color: #FFFFFF; "
            "border-radius: 6px; font-weight: 600; font-size: 12px; padding: 3px 8px;"
        )
        status_badge.setFixedHeight(24)

        categoria_lbl = QLabel(f"🏷️ {categoria_text}")
        categoria_lbl.setStyleSheet("font-size: 13px; opacity: 0.85;")

        criador_text = self.ticket.get('usuario_criador', '')
        criador_lbl = QLabel(f"👤 {criador_text}") if criador_text else QLabel("")
        criador_lbl.setStyleSheet("font-size: 13px; opacity: 0.85;")

        data_lbl = QLabel(f"🕒 {data_text}")
        data_lbl.setStyleSheet("font-size: 12px; opacity: 0.7;")

        meta_layout.addWidget(status_badge)
        meta_layout.addWidget(categoria_lbl)
        if criador_text:
            meta_layout.addWidget(criador_lbl)
        meta_layout.addStretch(1)
        meta_layout.addWidget(data_lbl)

        main_layout.addWidget(titulo)
        main_layout.addLayout(meta_layout)

        self.setLayout(main_layout)
        self.setStyleSheet(
            CARD_STYLE +
            """
            TicketCard {
                border: 1px solid rgba(125, 125, 125, 0.2);
                border-radius: 10px;
                background-color: rgba(125, 125, 125, 0.05);
            }
            TicketCard:hover {
                border-color: #2563EB;
                background-color: rgba(37, 99, 235, 0.04);
            }
            """
        )
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.on_click:
                self.on_click(self.ticket)

