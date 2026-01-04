# ui/windows/update_ticket_window.py

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QComboBox, QPushButton,
    QTextEdit, QMessageBox
)
from PySide6.QtCore import Qt

from services.ticket_service import (
    listar_tickets_por_usuario,
    listar_todos_tickets,
    atualizar_ticket_status,
    atualizar_ticket_descricao
)
from ui.styles import TITLE_STYLE, PRIMARY_BUTTON_STYLE, INPUT_STYLE


class UpdateTicketWindow(QWidget):
    """
    Janela dedicada exclusivamente a atualização de tickets.
    Admin atualiza qualquer ticket.
    Membros atualizam apenas seus próprios tickets.
    """

    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario

        self.setWindowTitle("Atualizar Ticket")
        self.setMinimumSize(700, 550)

        self.tickets = []

        self.setup_ui()
        self.carregar_tickets()

    # -------------------------------------------------------------
    # ✅ UI Setup
    # -------------------------------------------------------------
    def setup_ui(self):
        layout = QVBoxLayout()

        titulo = QLabel("Atualizar Ticket")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(TITLE_STYLE)

        # Seleção do ticket
        self.combo_tickets = QComboBox()
        self.combo_tickets.currentIndexChanged.connect(self.mostrar_detalhes)

        # Status
        self.combo_status = QComboBox()
        self.combo_status.addItems(["Pendente", "Em andamento", "Concluído"])

        # Descrição
        self.input_descricao = QTextEdit()
        self.input_descricao.setPlaceholderText("Digite uma nova descrição...")
        self.input_descricao.setStyleSheet(INPUT_STYLE)

        # Botão salvar
        btn_salvar = QPushButton("Salvar Alterações")
        btn_salvar.setStyleSheet(PRIMARY_BUTTON_STYLE)
        btn_salvar.clicked.connect(self.salvar_alteracoes)

        layout.addWidget(titulo)
        layout.addWidget(QLabel("Selecione o ticket:"))
        layout.addWidget(self.combo_tickets)

        layout.addWidget(QLabel("Status:"))
        layout.addWidget(self.combo_status)

        layout.addWidget(QLabel("Descrição:"))
        layout.addWidget(self.input_descricao)

        layout.addWidget(btn_salvar)

        self.setLayout(layout)

    # -------------------------------------------------------------
    # ✅ Carregar Tickets
    # -------------------------------------------------------------
    def carregar_tickets(self):
        """Carrega tickets do usuário ou todos se for admin."""
        if self.usuario["tipo"] == "admin":
            self.tickets = listar_todos_tickets()
        else:
            self.tickets = listar_tickets_por_usuario(self.usuario["nome"])

        self.combo_tickets.clear()

        if not self.tickets:
            self.combo_tickets.addItem("Nenhum ticket encontrado")
            return

        for t in self.tickets:
            self.combo_tickets.addItem(
                f"#{t['id_ticket']} - {t['titulo']}",
                userData=t
            )

        self.mostrar_detalhes()

    # -------------------------------------------------------------
    # ✅ Mostrar Detalhes ao Selecionar Ticket
    # -------------------------------------------------------------
    def mostrar_detalhes(self):
        ticket = self.combo_tickets.currentData()
        if not ticket:
            return

        self.combo_status.setCurrentText(ticket["status"])
        self.input_descricao.setPlainText(ticket["descricao"])

    # -------------------------------------------------------------
    # ✅ Salvar Alterações
    # -------------------------------------------------------------
    def salvar_alteracoes(self):
        ticket = self.combo_tickets.currentData()
        if not ticket:
            return

        id_ticket = ticket["id_ticket"]
        novo_status = self.combo_status.currentText()
        nova_desc = self.input_descricao.toPlainText()

        atualizar_ticket_status(id_ticket, novo_status)
        atualizar_ticket_descricao(id_ticket, nova_desc)

        QMessageBox.information(
            self,
            "Sucesso",
            "Ticket atualizado com sucesso!"
        )

        self.carregar_tickets()
