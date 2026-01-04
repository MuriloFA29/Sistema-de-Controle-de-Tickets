from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt

from core.settings import carregar_settings, salvar_settings
from ui.dialogs.criar_ticket_dialog import CriarTicketDialog
from ui.windows.ticket_list_window import TicketListWindow
from utils.security import hash_sha256
from ui.styles import PRIMARY_BUTTON_STYLE, TITLE_STYLE


class MemberWindow(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario

        self.setWindowTitle(f"Membro - {usuario['nome']}")
        self.setMinimumSize(750, 520)

        # Referências de janelas
        self.ticket_list_janela = None
        self.criar_ticket_dlg = None

        self.setup_ui()

    # ---------------------------------------------------
    # UI
    # ---------------------------------------------------
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 30, 40, 30)
        layout.setSpacing(25)

        # Título
        titulo = QLabel(f"Bem-vindo, {self.usuario['nome']}")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(TITLE_STYLE)

        # Container de botões
        btn_layout = QVBoxLayout()
        btn_layout.setSpacing(15)

        btn_criar = QPushButton("➕ Criar Novo Ticket")
        btn_listar = QPushButton("📋 Meus Tickets")
        btn_toggle_login = QPushButton("Alternar Login Automático")

        for b in (btn_criar, btn_listar, btn_toggle_login):
            b.setStyleSheet(PRIMARY_BUTTON_STYLE)
            b.setMinimumHeight(50)

        btn_criar.clicked.connect(self.abrir_criar_ticket)
        btn_listar.clicked.connect(self.abrir_listagem)
        btn_toggle_login.clicked.connect(self.toggle_login_auto)

        btn_layout.addWidget(btn_criar)
        btn_layout.addWidget(btn_listar)
        btn_layout.addWidget(btn_toggle_login)
        btn_layout.addStretch()

        layout.addWidget(titulo)
        layout.addLayout(btn_layout)
        layout.addStretch()

        self.setLayout(layout)

    # ---------------------------------------------------
    # Ações
    # ---------------------------------------------------
    def abrir_criar_ticket(self):
        self.criar_ticket_dlg = CriarTicketDialog(self.usuario, self)
        self.criar_ticket_dlg.exec()

    def abrir_listagem(self):
        # Mostra apenas tickets do usuário atual
        self.ticket_list_janela = TicketListWindow(self.usuario)
        self.ticket_list_janela.show()

    def toggle_login_auto(self):
        settings = carregar_settings()
        atual = settings.get("login_automatico", False)

        settings["login_automatico"] = not atual
        # salva usuário atual, mas com senha mascarada
        usuario_seguro = dict(self.usuario)
        if "senha" in usuario_seguro:
            usuario_seguro["senha"] = hash_sha256(usuario_seguro["senha"])
        settings["usuario"] = usuario_seguro

        salvar_settings(settings)

        QMessageBox.information(
            self,
            "Configuração",
            f"Login automático {'ativado' if settings['login_automatico'] else 'desativado'}."
        )
