from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QSizePolicy
from PySide6.QtCore import Qt

from ui.styles import CARD_STYLE


class TicketCard(QWidget):
    def __init__(self, ticket, usuario=None, on_click=None, visualizar_callback=None):
        super().__init__()

        # Convertendo Row → dict (corrige o erro do .get())
        self.ticket = dict(ticket)

        self.usuario = usuario
        self.on_click = on_click or visualizar_callback

        self.setup_ui()

    # ---------------------------
    # UI
    # ---------------------------
    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(8)

        # Título
        titulo = QLabel(f"📌 {self.ticket.get('titulo', '')}")
        titulo.setStyleSheet("font-weight: bold; font-size: 16px;")
        titulo.setWordWrap(True)

        # Linha com status (badge), categoria e data
        meta_layout = QHBoxLayout()
        meta_layout.setSpacing(10)

        status_text = str(self.ticket.get('status', 'Pendente'))
        categoria_text = str(self.ticket.get('categoria', ''))
        data_text = str(self.ticket.get('data_hora', ''))

        # Mapa de cores para cada status
        status_map = {
            'pendente': '#7F8C8D',      # cinza
            'triagem': '#3498DB',       # azul
            'em andamento': '#E67E22',  # laranja
            'concluído': '#2ECC71',     # verde
            'concluido': '#2ECC71',     # verde (sem acento)
            'cancelado': '#E74C3C'      # vermelho
        }

        key = status_text.strip().lower()
        status_color = status_map.get(key, '#6C757D')  # default cinza escuro

        status_badge = QLabel(status_text)
        status_badge.setStyleSheet(
            f"background-color: {status_color}; color: #ffffff; "
            "padding: 6px 10px; border-radius: 12px; font-weight: bold;"
        )
        status_badge.setFixedHeight(28)

        categoria_lbl = QLabel(categoria_text)
        categoria_lbl.setStyleSheet("padding: 2px 6px;")

        # Spacer para empurrar a data para a direita
        data_lbl = QLabel(data_text)
        data_lbl.setStyleSheet("padding: 4px 8px; border-radius: 6px;")

        meta_layout.addWidget(status_badge)
        meta_layout.addWidget(categoria_lbl)
        meta_layout.addStretch(1)
        meta_layout.addWidget(data_lbl)

        main_layout.addWidget(titulo)
        main_layout.addLayout(meta_layout)

        self.setLayout(main_layout)

        # visual style: usa CARD_STYLE centralizado (sem cores fixas)
        self.setStyleSheet(CARD_STYLE)

        # garante que o widget ocupe horizontalmente
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

    # ---------------------------
    # Interação (clique)
    # ---------------------------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.on_click:
                self.on_click(self.ticket)
