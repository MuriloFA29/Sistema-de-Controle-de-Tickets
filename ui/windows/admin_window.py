from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
)
from PySide6.QtCore import Qt

from core.settings import carregar_settings, salvar_settings
from ui.dialogs.criar_ticket_dialog import CriarTicketDialog
from ui.windows.ticket_list_window import TicketListWindow
from ui.windows.ticket_report_window import TicketReportWindow
from utils.security import hash_sha256
from ui.styles import PRIMARY_BUTTON_STYLE, TITLE_STYLE


class AdminWindow(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario

        self.setWindowTitle("Painel do Administrador")
        self.setMinimumSize(750, 520)

        self.ticket_list_janela = None
        self.relatorio_window = None
        self.criar_ticket_dlg = None

        self.setup_ui()

    # ==========================================================
    # UI
    # ==========================================================
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 35, 40, 35)
        layout.setSpacing(25)

        # ----------------------------------------
        # TÍTULO
        # ----------------------------------------
        titulo = QLabel(f"Administrador: {self.usuario['nome']}")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(TITLE_STYLE)

        # ----------------------------------------
        # BOTÕES PRINCIPAIS
        # ----------------------------------------
        btn_criar = QPushButton("➕ Criar Ticket")
        btn_listar = QPushButton("📋 Listar Todos os Tickets")
        btn_relatorios = QPushButton("🖨 Tickets Concluídos")
        btn_toggle_login = QPushButton("Alternar Login Automático")

        for b in (btn_criar, btn_listar, btn_relatorios, btn_toggle_login):
            b.setMinimumHeight(60)
            b.setStyleSheet(PRIMARY_BUTTON_STYLE)

        btn_criar.clicked.connect(self.abrir_criar_ticket)
        btn_listar.clicked.connect(self.abrir_listagem)
        btn_relatorios.clicked.connect(self.abrir_relatorio)
        btn_toggle_login.clicked.connect(self.toggle_login_auto)

        # ----------------------------------------
        # ADICIONAR AO LAYOUT
        # ----------------------------------------
        layout.addWidget(titulo)
        layout.addWidget(btn_criar)
        layout.addWidget(btn_listar)
        layout.addWidget(btn_relatorios)
        layout.addWidget(btn_toggle_login)
        layout.addStretch()

        self.setLayout(layout)

    # ==========================================================
    # ABRIR TELAS
    # ==========================================================
    def abrir_criar_ticket(self):
        self.criar_ticket_dlg = CriarTicketDialog(self.usuario, self)
        self.criar_ticket_dlg.exec()

    def abrir_listagem(self):
        self.ticket_list_janela = TicketListWindow(self.usuario, admin=True)
        self.ticket_list_janela.show()

    def abrir_relatorio(self):
        self.relatorio_window = TicketReportWindow(self.usuario)
        self.relatorio_window.show()

    # ==========================================================
    # LOGIN AUTOMÁTICO
    # ==========================================================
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
