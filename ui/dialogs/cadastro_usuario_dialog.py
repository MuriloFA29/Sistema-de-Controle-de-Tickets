from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QHBoxLayout
from PySide6.QtCore import Qt

from controllers.usuario_controller import cadastrar_usuario, verificar_existe_admin


class CadastroUsuarioDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Cadastrar Usuário")
        self.setMinimumSize(420, 240)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        titulo = QLabel("Novo Usuário")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(
            "font-size: 18px; font-weight: bold; margin-bottom: 6px; color:#111;")

        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText("Nome")
        self.input_nome.setStyleSheet(self._input_style())

        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Usuário (único)")
        self.input_user.setStyleSheet(self._input_style())

        self.input_senha = QLineEdit()
        self.input_senha.setPlaceholderText("Senha")
        self.input_senha.setEchoMode(QLineEdit.Password)
        self.input_senha.setStyleSheet(self._input_style())

        # botões
        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)

        btn_cancel = QPushButton("Cancelar")
        btn_cancel.setCursor(Qt.PointingHandCursor)
        btn_cancel.setStyleSheet(self._action_button_style())
        btn_cancel.clicked.connect(self.reject)

        btn_salvar = QPushButton("Cadastrar")
        btn_salvar.setCursor(Qt.PointingHandCursor)
        btn_salvar.setStyleSheet(self._action_button_style())
        btn_salvar.clicked.connect(self.salvar_usuario)

        btn_row.addStretch(1)
        btn_row.addWidget(btn_cancel)
        btn_row.addWidget(btn_salvar)

        layout.addWidget(titulo)
        layout.addWidget(self.input_nome)
        layout.addWidget(self.input_user)
        layout.addWidget(self.input_senha)
        layout.addLayout(btn_row)

        # estilo geral leve para combinar com app
        self.setStyleSheet('''
            QWidget { background-color: #f7f9fb; }
            QLabel { color: #222; font-size: 13px; }
        ''')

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
                self, "OK", f"Usuário cadastrado como {tipo}.")
            self.accept()
        except Exception as exc:
            QMessageBox.warning(
                self, "Erro", f"Falha ao cadastrar usuário:\n{exc}")

    def _action_button_style(self) -> str:
        return '''
            QPushButton {
                background-color: #E5E5E5;
                border: 1px solid #C9C9C9;
                padding: 8px 12px;
                border-radius: 8px;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #DDDDDD; }
            QPushButton:pressed { background-color: #CCCCCC; }
        '''

    def _input_style(self) -> str:
        return '''
            QLineEdit {
                background-color: #ffffff;
                color: #000000;
                border: 1px solid #cccccc;
                border-radius: 6px;
                padding: 6px;
            }
        '''
