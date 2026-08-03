from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt

from core.settings import carregar_settings, salvar_settings
from ui.dialogs.criar_ticket_dialog import CriarTicketDialog
from ui.windows.ticket_list_window import TicketListWindow
from utils.security import hash_sha256
from ui.styles import BUTTON_STYLE, PRIMARY_BUTTON_STYLE, TITLE_STYLE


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
        from PySide6.QtWidgets import QGridLayout
        from ui.styles import SUBTITLE_STYLE

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 35, 40, 35)
        layout.setSpacing(20)

        titulo = QLabel(f"👋 Bem-vindo, {self.usuario.get('nome', '')}")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(TITLE_STYLE)

        subtitulo = QLabel("Seu painel pessoal de chamados e suporte")
        subtitulo.setAlignment(Qt.AlignCenter)
        subtitulo.setStyleSheet(SUBTITLE_STYLE)

        layout.addWidget(titulo)
        layout.addWidget(subtitulo)

        from ui.styles import PURPLE_BUTTON_STYLE, CYAN_BUTTON_STYLE

        grid = QGridLayout()
        grid.setSpacing(16)

        btn_criar = QPushButton("➕ Criar Novo Ticket")
        btn_trello = QPushButton("📊 Quadro Kanban (Trello)")
        btn_listar = QPushButton("📋 Meus Tickets")
        btn_toggle_login = QPushButton("⚙️ Alternar Login Automático")

        btn_criar.setStyleSheet(PRIMARY_BUTTON_STYLE)
        btn_trello.setStyleSheet(PURPLE_BUTTON_STYLE)
        btn_listar.setStyleSheet(CYAN_BUTTON_STYLE)
        btn_toggle_login.setStyleSheet(BUTTON_STYLE)

        for b in (btn_criar, btn_trello, btn_listar, btn_toggle_login):
            b.setMinimumHeight(56)
            b.setCursor(Qt.PointingHandCursor)

        btn_criar.clicked.connect(self.abrir_criar_ticket)
        btn_trello.clicked.connect(self.abrir_trello)
        btn_listar.clicked.connect(self.abrir_listagem)
        btn_toggle_login.clicked.connect(self.toggle_login_auto)

        grid.addWidget(btn_criar, 0, 0)
        grid.addWidget(btn_trello, 0, 1)
        grid.addWidget(btn_listar, 1, 0)
        grid.addWidget(btn_toggle_login, 1, 1)

        layout.addLayout(grid)
        layout.addStretch()
        self.setLayout(layout)

    # ---------------------------------------------------
    # Ações
    # ---------------------------------------------------
    def abrir_criar_ticket(self):
        self.criar_ticket_dlg = CriarTicketDialog(self.usuario, self)
        self.criar_ticket_dlg.exec()

    def abrir_listagem(self):
        self.ticket_list_janela = TicketListWindow(self.usuario)
        self.ticket_list_janela.show()

    def abrir_trello(self):
        from ui.windows.trello_window import TrelloWindow
        self.trello_janela = TrelloWindow(self.usuario)
        self.trello_janela.show()

    def toggle_login_auto(self):
        settings = carregar_settings()
        atual = settings.get("login_automatico", False)

        novo_estado = not atual
        settings["login_automatico"] = novo_estado
        settings["usuario"] = dict(self.usuario) if novo_estado else None

        salvar_settings(settings)

        QMessageBox.information(
            self,
            "Configuração",
            f"Login automático {'ativado' if novo_estado else 'desativado'}."
        )

