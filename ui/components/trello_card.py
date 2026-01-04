from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout
from PySide6.QtCore import Qt, QMimeData
from PySide6.QtGui import QDrag


class TrelloCard(QWidget):
    def __init__(self, ticket):
        super().__init__()
        self.ticket = ticket

        self.setStyleSheet("""
            background-color: #2d2d2d;
            border-radius: 8px;
            padding: 10px;
            margin: 5px;
        """)
        self.setFixedHeight(80)

        layout = QVBoxLayout()

        titulo = QLabel(f"{ticket['titulo']}")
        titulo.setStyleSheet("font-size: 15px; font-weight: bold;")

        status = QLabel(f"Status: {ticket['status']}")
        status.setStyleSheet("font-size: 12px; color: #b0b0b0;")

        categoria = QLabel(f"Categoria: {ticket['categoria']}")
        categoria.setStyleSheet("font-size: 12px; color: #b0b0b0;")

        layout.addWidget(titulo)
        layout.addWidget(status)
        layout.addWidget(categoria)

        self.setLayout(layout)

    # ------------------------------------------
    # DRAG & DROP → iniciar arrasto do card
    # ------------------------------------------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            drag = QDrag(self)
            mime_data = QMimeData()

            # Envia ID do ticket durante o arrasto
            mime_data.setText(str(self.ticket["id_ticket"]))

            drag.setMimeData(mime_data)
            drag.exec(Qt.MoveAction)
