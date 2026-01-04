from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QTextEdit,
    QPushButton, QComboBox, QMessageBox, QScrollArea, QWidget,
    QSizePolicy, QGroupBox
)
from PySide6.QtCore import Qt
import os
from functools import partial
from controllers.ticket_controller import atualizar_status_ticket_flow
from ui.styles import TITLE_STYLE, INPUT_STYLE, BUTTON_STYLE


class TicketDetailDialog(QDialog):
    """Diálogo de detalhe de ticket (duas colunas) com rodapé de ações.

    Layout:
    - Área principal com 2 colunas: esquerda (título, descrição), direita (metadados, anexos)
    - Rodapé: status, informações e botões Cancelar / Salvar
    """

    def __init__(self, ticket: dict, usuario: dict, parent=None):
        super().__init__(parent)
        self.ticket = dict(ticket)
        self.usuario = usuario

        self.setWindowTitle(f"Ticket #{self.ticket.get('id_ticket', '')}")
        self.setMinimumSize(1000, 600)
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout()
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(12)

        # Conteúdo principal: duas colunas
        content = QHBoxLayout()
        content.setSpacing(18)

        # Coluna esquerda: título + descrição
        left = QVBoxLayout()
        left.setSpacing(10)

        titulo = QLabel(self.ticket.get('titulo', ''))
        titulo.setWordWrap(True)
        titulo.setStyleSheet(TITLE_STYLE.replace(
            'font-size: 28px', 'font-size:20px'))
        left.addWidget(titulo)

        desc_label = QLabel('Descrição')
        desc_label.setStyleSheet('font-weight:bold;')
        left.addWidget(desc_label)

        descricao = QTextEdit(self.ticket.get('descricao', ''))
        descricao.setReadOnly(True)
        descricao.setMinimumHeight(300)
        descricao.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        descricao.setStyleSheet(INPUT_STYLE)
        left.addWidget(descricao)

        content.addLayout(left, 3)

        # Coluna direita: metadados + anexos
        right = QVBoxLayout()
        right.setSpacing(10)

        meta_box = QGroupBox('Metadados')
        meta_layout = QVBoxLayout()
        meta_layout.setSpacing(6)

        categoria = QLabel(f"Categoria: {self.ticket.get('categoria', '')}")
        data = QLabel(f"Data: {self.ticket.get('data_hora', '')}")
        maquina = QLabel(f"Máquina: {self.ticket.get('maquina_usuario', '')}")
        usuario_maquina = QLabel(
            f"Usuário da máquina: {self.ticket.get('usuario_maquina', '')}")

        for w in (categoria, data, maquina, usuario_maquina):
            meta_layout.addWidget(w)

        meta_box.setLayout(meta_layout)
        right.addWidget(meta_box)

        # Anexos
        anexos_box = QGroupBox('Anexos')
        anexos_layout = QVBoxLayout()
        anexos_layout.setContentsMargins(6, 6, 6, 6)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setMinimumHeight(200)

        scroll_content = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_layout.setContentsMargins(4, 4, 4, 4)
        scroll_layout.setSpacing(6)
        scroll_content.setLayout(scroll_layout)

        raw_anexos = self.ticket.get('anexos', []) or []
        if isinstance(raw_anexos, str):
            anexos = [a for a in raw_anexos.split(';') if a.strip()]
        else:
            anexos = list(raw_anexos)

        if not anexos:
            lbl = QLabel('Nenhum anexo.')
            lbl.setStyleSheet('')
            scroll_layout.addWidget(lbl)
        else:
            # Para cada anexo: apenas um botão com o nome completo
            for caminho in anexos:
                caminho = str(caminho)
                nome = os.path.basename(caminho) or caminho

                btn = QPushButton(nome)
                btn.setStyleSheet(BUTTON_STYLE)
                btn.setCursor(Qt.PointingHandCursor)
                btn.setToolTip(caminho)
                btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                btn.clicked.connect(partial(self._open_attachment, caminho))

                scroll_layout.addWidget(btn)

        scroll.setWidget(scroll_content)
        anexos_layout.addWidget(scroll)
        anexos_box.setLayout(anexos_layout)
        right.addWidget(anexos_box)

        content.addLayout(right, 2)

        root.addLayout(content)

        # Rodapé: status + informações + ações
        footer = QHBoxLayout()
        footer.setSpacing(12)

        footer.addStretch(1)
        footer.addWidget(QLabel('Status:'))
        self.combo_status = QComboBox()
        statuses = ['Pendente', 'Triagem',
                    'Em andamento', 'Concluído', 'Cancelado']
        self.combo_status.addItems(statuses)

        # seleção case-insensitive e tolerante a acentos/variações
        current = str(self.ticket.get('status', 'Pendente'))
        current_norm = current.lower()
        selected_index = 0
        for i, s in enumerate(statuses):
            if s.lower() == current_norm:
                selected_index = i
                break

        self.combo_status.setCurrentIndex(selected_index)
        self.combo_status.setFixedWidth(160)
        self.combo_status.setStyleSheet('padding:6px;')
        if self.usuario.get('tipo') != 'admin':
            self.combo_status.setDisabled(True)
        footer.addWidget(self.combo_status)

        info_lbl = QLabel(
            f"Criado por: {self.ticket.get('usuario_criador', '')}    ID: {self.ticket.get('id_ticket', '')}")
        # sem cor fixa
        info_lbl.setStyleSheet('margin-left:12px;')
        footer.addWidget(info_lbl)

        # Ações
        cancelar = QPushButton('Cancelar')
        cancelar.setStyleSheet(BUTTON_STYLE)
        cancelar.setCursor(Qt.PointingHandCursor)
        cancelar.clicked.connect(self.reject)
        footer.addWidget(cancelar)

        salvar = QPushButton('Salvar')
        salvar.setStyleSheet(BUTTON_STYLE)
        salvar.setCursor(Qt.PointingHandCursor)
        salvar.clicked.connect(self.salvar)
        footer.addWidget(salvar)

        root.addLayout(footer)

        # estilo geral
        self.setStyleSheet('''
            QLabel { font-size: 13px; }
        ''')

        self.setLayout(root)

    def _resolve_path(self, caminho: str) -> str:
        # tenta absoluto, relativo e dentro de ./attachments
        if os.path.isabs(caminho) and os.path.exists(caminho):
            return caminho
        cand = os.path.join(os.getcwd(), caminho)
        if os.path.exists(cand):
            return cand
        cand2 = os.path.join(os.getcwd(), 'attachments', caminho)
        return cand2

    def _open_attachment(self, caminho: str):
        path = self._resolve_path(caminho)
        if os.path.exists(path):
            try:
                os.startfile(path)
            except Exception as exc:
                QMessageBox.warning(
                    self, 'Erro', f'Não foi possível abrir o anexo:\n{exc}')
        else:
            QMessageBox.warning(
                self, 'Erro', f'Arquivo não encontrado:\n{path}')

    def salvar(self):
        # apenas admin pode salvar alterações de status
        if self.usuario.get('tipo') != 'admin':
            self.reject()
            return
        novo = self.combo_status.currentText()
        try:
            atualizar_status_ticket_flow(self.ticket.get('id_ticket'), novo)
            QMessageBox.information(self, 'Sucesso', 'Status atualizado.')
            self.accept()
        except Exception as exc:
            QMessageBox.warning(
                self, 'Erro', f'Falha ao atualizar status:\n{exc}')

    def _action_button_style(self) -> str:
        # usar estilo centralizado para respeitar tema (light/dark)
        return BUTTON_STYLE
