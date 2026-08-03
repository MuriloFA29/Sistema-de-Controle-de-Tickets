from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox, QApplication
)
from PySide6.QtCore import Qt

from ui.windows.admin_window import AdminWindow
from ui.windows.member_window import MemberWindow
from ui.windows.login_window import LoginWindow
from ui.theme import ThemeManager
from ui.styles import BUTTON_STYLE, PRIMARY_BUTTON_STYLE, TITLE_STYLE, SUBTITLE_STYLE


class MainWindow(QMainWindow):
    def __init__(self, settings=None, parent=None):
        super().__init__(parent)

        self.settings = settings or {}
        self.usuario_logado = None

        self.setWindowTitle("Sistema de Controle de Tickets")
        self.setMinimumSize(900, 620)

        self.setup_ui()

    # ---------------------------------------------------
    # UI
    # ---------------------------------------------------
    def setup_ui(self):
        central = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(36, 28, 36, 28)
        layout.setSpacing(18)

        titulo = QLabel("Sistema de Controle de Tickets")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(TITLE_STYLE)

        subtitle = QLabel("Gerenciamento centralizado de suporte e chamados")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet(SUBTITLE_STYLE)

        # Botões
        btn_login = QPushButton("🔐 Login no Sistema")
        btn_login.setMinimumHeight(46)
        btn_login.setCursor(Qt.PointingHandCursor)
        btn_login.setStyleSheet(PRIMARY_BUTTON_STYLE)

        btn_cadastro = QPushButton("📝 Cadastrar Novo Usuário")
        btn_cadastro.setMinimumHeight(44)
        btn_cadastro.setCursor(Qt.PointingHandCursor)
        btn_cadastro.setStyleSheet(BUTTON_STYLE)

        btn_tema = QPushButton()
        btn_tema.setMinimumHeight(44)
        btn_tema.setCursor(Qt.PointingHandCursor)
        btn_tema.setStyleSheet(BUTTON_STYLE)

        btn_sair = QPushButton("❌ Sair")
        btn_sair.setMinimumHeight(44)
        btn_sair.setCursor(Qt.PointingHandCursor)
        btn_sair.setStyleSheet(BUTTON_STYLE)

        btn_login.clicked.connect(self.abrir_login)
        btn_cadastro.clicked.connect(self.abrir_cadastro)
        btn_sair.clicked.connect(self.close)
        btn_tema.clicked.connect(self.toggle_theme)

        layout.addWidget(titulo)
        layout.addWidget(subtitle)
        layout.addWidget(btn_login)
        layout.addWidget(btn_cadastro)
        layout.addWidget(btn_tema)
        layout.addWidget(btn_sair)
        layout.addStretch()

        central.setLayout(layout)
        self.setCentralWidget(central)

        # manter referência para atualizar rótulo do botão de tema
        self._btn_tema = btn_tema
        self._update_theme_label()

    # ---------------------------------------------------
    # Ações
    # ---------------------------------------------------
    def abrir_login(self):
        dlg = LoginWindow()
        if dlg.exec():  # retorna True se login OK
            self.usuario_logado = dlg.usuario
            tipo = self.usuario_logado["tipo"]

            if tipo == "admin":
                self.janela_admin = AdminWindow(self.usuario_logado)
                self.janela_admin.show()
            else:
                self.janela_membro = MemberWindow(self.usuario_logado)
                self.janela_membro.show()

            self.close()

    def abrir_cadastro(self):
        from ui.dialogs.cadastro_usuario_dialog import CadastroUsuarioDialog
        dlg = CadastroUsuarioDialog(parent=self)
        dlg.exec()

    def toggle_theme(self):
        # alterna e reaplica usando ThemeManager
        ThemeManager.toggle_theme(QApplication.instance())
        self._update_theme_label()

    def _update_theme_label(self):
        current = ThemeManager.load_user_theme()
        if current == 'dark':
            self._btn_tema.setText('🌙 Escuro')
        else:
            self._btn_tema.setText('🔆 Claro')
