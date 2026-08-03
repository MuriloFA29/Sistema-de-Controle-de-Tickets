from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QLineEdit, QTextEdit, QPushButton,
    QFileDialog, QListWidget, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt
from controllers.ticket_controller import criar_ticket_flow
import shutil
import os

from ui.styles import BUTTON_STYLE, PRIMARY_BUTTON_STYLE, INPUT_STYLE


class CriarTicketDialog(QDialog):
    def __init__(self, usuario, parent=None):
        super().__init__(parent)
        self.usuario = usuario
        self.setWindowTitle("➕ Criar Novo Ticket")
        self.setMinimumSize(640, 520)

        self.anexos = []
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(14)

        titulo_lbl = QLabel("➕ Novo Ticket")
        titulo_lbl.setAlignment(Qt.AlignCenter)
        titulo_lbl.setStyleSheet("font-size: 20px; font-weight: bold;")

        self.titulo_input = QLineEdit()
        self.titulo_input.setPlaceholderText("Título do ticket")
        self.titulo_input.setMinimumHeight(38)
        self.titulo_input.setStyleSheet(INPUT_STYLE)

        self.descricao_input = QTextEdit()
        self.descricao_input.setPlaceholderText("Descrição detalhada do problema ou solicitação...")
        self.descricao_input.setMinimumHeight(150)
        self.descricao_input.setStyleSheet(INPUT_STYLE)

        self.categoria_input = QLineEdit()
        self.categoria_input.setPlaceholderText("Categoria (ex: Suporte, Hardware, Rede)")
        self.categoria_input.setMinimumHeight(38)
        self.categoria_input.setStyleSheet(INPUT_STYLE)

        # Lista de anexos
        anexos_label = QLabel("Anexos:")
        anexos_label.setStyleSheet("font-weight: 600;")
        self.anexos_list = QListWidget()
        self.anexos_list.setMinimumHeight(100)
        self.anexos_list.setStyleSheet(INPUT_STYLE)

        # Botões de ação
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)

        self.anexo_btn = QPushButton("📎 Adicionar Anexo")
        self.anexo_btn.setStyleSheet(BUTTON_STYLE)
        self.anexo_btn.setCursor(Qt.PointingHandCursor)
        self.anexo_btn.clicked.connect(self.adicionar_anexo)

        btn_layout.addWidget(self.anexo_btn)
        btn_layout.addStretch()

        # Botões Salvar / Cancelar
        actions_layout = QHBoxLayout()
        actions_layout.setSpacing(10)
        actions_layout.addStretch()

        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.setStyleSheet(BUTTON_STYLE)
        self.cancel_btn.setCursor(Qt.PointingHandCursor)
        self.cancel_btn.setMinimumWidth(100)
        self.cancel_btn.clicked.connect(self.reject)

        self.salvar_btn = QPushButton("Salvar Ticket")
        self.salvar_btn.setStyleSheet(PRIMARY_BUTTON_STYLE)
        self.salvar_btn.setCursor(Qt.PointingHandCursor)
        self.salvar_btn.setMinimumWidth(140)
        self.salvar_btn.clicked.connect(self.salvar_ticket)

        actions_layout.addWidget(self.cancel_btn)
        actions_layout.addWidget(self.salvar_btn)

        layout.addWidget(titulo_lbl)
        layout.addWidget(self.titulo_input)
        layout.addWidget(QLabel("Descrição:"))
        layout.addWidget(self.descricao_input)
        layout.addWidget(self.categoria_input)
        layout.addWidget(anexos_label)
        layout.addWidget(self.anexos_list)
        layout.addLayout(btn_layout)
        layout.addLayout(actions_layout)

        self.setLayout(layout)


    def adicionar_anexo(self):
        # Garante que pasta attachments exista
        attachments_dir = os.path.join(os.getcwd(), "attachments")
        os.makedirs(attachments_dir, exist_ok=True)

        caminho_original, _ = QFileDialog.getOpenFileName(
            self, "Selecionar anexo")
        if not caminho_original:
            return

        nome_arquivo = os.path.basename(caminho_original)
        destino = os.path.join(attachments_dir, nome_arquivo)

        # Evita sobrescrever arquivos
        contador = 1
        base, ext = os.path.splitext(nome_arquivo)
        while os.path.exists(destino):
            nome_arquivo = f"{base}_{contador}{ext}"
            destino = os.path.join(attachments_dir, nome_arquivo)
            contador += 1

        try:
            shutil.copy2(caminho_original, destino)
        except Exception as exc:
            QMessageBox.warning(
                self, "Erro", f"Não foi possível copiar o anexo:\n{exc}")
            return

        # Armazena apenas o nome do arquivo e atualiza UI
        self.anexos.append(nome_arquivo)
        self.anexos_list.addItem(nome_arquivo)
        QMessageBox.information(
            self, "Anexo", f"Anexo adicionado: {nome_arquivo}")

    def salvar_ticket(self):
        titulo = self.titulo_input.text().strip()
        descricao = self.descricao_input.toPlainText().strip()
        categoria = self.categoria_input.text().strip()

        if not titulo or not descricao:
            QMessageBox.warning(
                self, "Atenção", "Preencha título e descrição antes de salvar.")
            return

        anexos_str = ";".join(self.anexos)

        try:
            criar_ticket_flow(self.usuario, titulo,
                              descricao, anexos_str, categoria)
            QMessageBox.information(
                self, "Sucesso", "Ticket criado com sucesso.")
            self.accept()
        except Exception as exc:
            QMessageBox.critical(
                self, "Erro", f"Falha ao criar ticket:\n{exc}")
            return
