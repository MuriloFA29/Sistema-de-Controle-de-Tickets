from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QHBoxLayout
from PySide6.QtCore import Qt

from controllers.usuario_controller import cadastrar_usuario, verificar_existe_admin
from ui.styles import BUTTON_STYLE, PRIMARY_BUTTON_STYLE, INPUT_STYLE, TITLE_STYLE


class CadastroUsuarioDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Cadastrar Usuário")
        self.setMinimumSize(420, 280)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(12)

        titulo = QLabel("📝 Novo Usuário")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 8px;")

        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText("Nome completo")
        self.input_nome.setMinimumHeight(38)
        self.input_nome.setStyleSheet(INPUT_STYLE)

        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Nome de usuário (único)")
        self.input_user.setMinimumHeight(38)
        self.input_user.setStyleSheet(INPUT_STYLE)

        self.input_senha = QLineEdit()
        self.input_senha.setPlaceholderText("Senha")
        self.input_senha.setEchoMode(QLineEdit.Password)
        self.input_senha.setMinimumHeight(38)
        self.input_senha.setStyleSheet(INPUT_STYLE)

        # botões
        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        btn_cancel = QPushButton("Cancelar")
        btn_cancel.setCursor(Qt.PointingHandCursor)
        btn_cancel.setStyleSheet(BUTTON_STYLE)
        btn_cancel.clicked.connect(self.reject)

        btn_salvar = QPushButton("Cadastrar")
        btn_salvar.setCursor(Qt.PointingHandCursor)
        btn_salvar.setStyleSheet(PRIMARY_BUTTON_STYLE)
        btn_salvar.clicked.connect(self.salvar_usuario)

        btn_row.addStretch(1)
        btn_row.addWidget(btn_cancel)
        btn_row.addWidget(btn_salvar)

        layout.addWidget(titulo)
        layout.addWidget(self.input_nome)
        layout.addWidget(self.input_user)
        layout.addWidget(self.input_senha)
        layout.addLayout(btn_row)

        self.setLayout(layout)

    def salvar_usuario(self):
        nome = self.input_nome.text().strip()
        usuario = self.input_user.text().strip()
        senha = self.input_senha.text().strip()

        if not nome or not usuario or not senha:
            QMessageBox.warning(self, "Atenção", "Preencha todos os campos.")
            return

        tipo = "admin" if not verificar_existe_admin() else "membro"

        try:
            cadastrar_usuario(nome, usuario, senha, tipo)
            QMessageBox.information(
                self, "Sucesso", f"Usuário '{usuario}' cadastrado como {tipo}.")
            self.accept()
        except Exception as exc:
            QMessageBox.warning(
                self, "Erro", f"Falha ao cadastrar usuário:\n{exc}")

