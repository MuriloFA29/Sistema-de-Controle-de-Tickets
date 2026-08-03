from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt, QMimeData
from PySide6.QtGui import QDrag


class TrelloCard(QWidget):
    def __init__(self, ticket, usuario=None, on_click=None):
        super().__init__()
        self.ticket = dict(ticket)
        self.usuario = usuario
        self.on_click = on_click

        self.setCursor(Qt.PointingHandCursor)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(6)

        # ID + Categoria
        top_layout = QHBoxLayout()
        top_layout.setSpacing(6)

        id_lbl = QLabel(f"#{self.ticket.get('id_ticket', '')}")
        id_lbl.setStyleSheet("font-size: 11px; font-weight: 700; opacity: 0.6;")

        cat_lbl = QLabel(f"🏷️ {self.ticket.get('categoria', 'Geral')}")
        cat_lbl.setStyleSheet("font-size: 11px; font-weight: 500; opacity: 0.85;")

        top_layout.addWidget(id_lbl)
        top_layout.addWidget(cat_lbl)
        top_layout.addStretch()

        # Título
        titulo = QLabel(self.ticket.get('titulo', ''))
        titulo.setStyleSheet("font-size: 14px; font-weight: 600; line-height: 1.2;")
        titulo.setWordWrap(True)

        # Rodapé: Criador + Máquina
        footer_layout = QHBoxLayout()
        footer_layout.setSpacing(6)

        criador_text = self.ticket.get('usuario_criador', '')
        criador = QLabel(f"👤 {criador_text}") if criador_text else QLabel("")
        criador.setStyleSheet("font-size: 11px; opacity: 0.75;")

        data_text = str(self.ticket.get('data_hora', '')).split(" ")[0]
        data_lbl = QLabel(f"📅 {data_text}") if data_text else QLabel("")
        data_lbl.setStyleSheet("font-size: 11px; opacity: 0.6;")

        footer_layout.addWidget(criador)
        footer_layout.addStretch()
        footer_layout.addWidget(data_lbl)

        layout.addLayout(top_layout)
        layout.addWidget(titulo)
        layout.addLayout(footer_layout)

        self.setLayout(layout)

        # Determina a cor da borda de acento conforme status
        status = str(self.ticket.get('status', '')).lower()
        accent_color = "#3B82F6"
        if "concl" in status:
            accent_color = "#10B981"
        elif "andamento" in status:
            accent_color = "#F59E0B"
        elif "cancel" in status:
            accent_color = "#EF4444"

        self.setStyleSheet(f"""
            TrelloCard {{
                background-color: rgba(140, 140, 140, 0.08);
                border: 1px solid rgba(140, 140, 140, 0.2);
                border-left: 4px solid {accent_color};
                border-radius: 8px;
                margin: 3px 0px;
            }}
            TrelloCard:hover {{
                border-color: #2563EB;
                border-left: 4px solid #2563EB;
                background-color: rgba(37, 99, 235, 0.08);
            }}
        """)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_start_pos = event.position().toPoint()
            # Se fornecido callback de clique, aciona para abrir o diálogo de detalhe
            if self.on_click:
                self.on_click(self.ticket)
            
            drag = QDrag(self)
            mime_data = QMimeData()
            mime_data.setText(str(self.ticket["id_ticket"]))
            drag.setMimeData(mime_data)
            drag.exec(Qt.MoveAction)


