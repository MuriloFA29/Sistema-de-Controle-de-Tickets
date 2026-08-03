from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
)
from PySide6.QtCore import Qt

from controllers.usuario_controller import login as login_ctrl
from ui.styles import PRIMARY_BUTTON_STYLE, INPUT_STYLE


class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.setMinimumSize(420, 280)
        self.setModal(True)

        # usuário autenticado será armazenado aqui
        self.usuario = None

        self.setup_ui()

    # ---------------------------------------------------------
    # UI
    # ---------------------------------------------------------
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(36, 32, 36, 32)
        layout.setSpacing(16)

        # Título
        titulo = QLabel("🔐 Entrar no Sistema")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size: 22px; font-weight: bold; margin-bottom: 10px;")

        # Inputs
        self.input_usuario = QLineEdit()
        self.input_usuario.setPlaceholderText("Nome de Usuário")
        self.input_usuario.setMinimumHeight(42)
        self.input_usuario.setStyleSheet(INPUT_STYLE)

        self.input_senha = QLineEdit()
        self.input_senha.setPlaceholderText("Senha")
        self.input_senha.setEchoMode(QLineEdit.Password)
        self.input_senha.setMinimumHeight(42)
        self.input_senha.setStyleSheet(INPUT_STYLE)

        # Botão
        btn_login = QPushButton("Entrar")
        btn_login.setMinimumHeight(44)
        btn_login.setCursor(Qt.PointingHandCursor)
        btn_login.setStyleSheet(PRIMARY_BUTTON_STYLE)
        btn_login.clicked.connect(self.fazer_login)

        layout.addWidget(titulo)
        layout.addWidget(self.input_usuario)
        layout.addWidget(self.input_senha)
        layout.addWidget(btn_login)

        layout.addStretch()
        self.setLayout(layout)

    # ---------------------------------------------------------
    # Lógica de login
    # ---------------------------------------------------------
    def fazer_login(self):
        user = self.input_usuario.text().strip()
        senha = self.input_senha.text().strip()

        if not user or not senha:
            QMessageBox.warning(self, "Erro", "Preencha todos os campos.")
            return

        try:
            usuario = login_ctrl(user, senha)
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao tentar login: {e}")
            return

        if usuario:
            self.usuario = usuario
            self.accept()  # fecha o diálogo com sucesso
        else:
            QMessageBox.warning(self, "Erro", "Usuário ou senha incorretos.")
