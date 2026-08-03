# ui/windows/ticket_report_window.py

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QScrollArea, QHBoxLayout,
    QLineEdit, QPushButton, QComboBox, QFileDialog, QMessageBox
)
from PySide6.QtCore import Qt

from ui.components.ticket_card import TicketCard
from ui.dialogs.ticket_detail_dialog import TicketDetailDialog
from ui.styles import BUTTON_STYLE

from services.ticket_service import listar_todos_tickets
from fpdf import FPDF


class TicketReportWindow(QWidget):
    def __init__(self, usuario=None):
        super().__init__()
        self.usuario = usuario

        self.todos_tickets = []
        self.tickets_filtrados = []

        # Agora o relatório cobre finalizados (Concluídos + Cancelados)
        self.setWindowTitle("Relatório - Tickets Finalizados")
        self.setMinimumSize(950, 600)

        self.setup_ui()
        self.carregar_tickets()

    # ================================================================
    #   UI
    # ================================================================
    def setup_ui(self):
        layout = QVBoxLayout()

        # ------------------------------------------------------------
        # Filtros
        # ------------------------------------------------------------
        filtros = QHBoxLayout()

        self.input_busca = QLineEdit()
        self.input_busca.setPlaceholderText("Buscar por título, descrição...")
        self.input_busca.textChanged.connect(self.aplicar_filtros)

        self.combo_categoria = QComboBox()
        self.combo_categoria.addItem("Todas as categorias")
        self.combo_categoria.currentIndexChanged.connect(self.aplicar_filtros)

        self.combo_usuario = QComboBox()
        self.combo_usuario.addItem("Todos os usuários")
        self.combo_usuario.currentIndexChanged.connect(self.aplicar_filtros)

        self.combo_status = QComboBox()
        self.combo_status.addItems(
            ["Todos os status", "Concluído", "Cancelado"])
        self.combo_status.currentIndexChanged.connect(self.aplicar_filtros)

        from ui.styles import PRIMARY_BUTTON_STYLE, INPUT_STYLE
        self.input_busca.setStyleSheet(INPUT_STYLE)
        self.combo_categoria.setStyleSheet(INPUT_STYLE)
        self.combo_usuario.setStyleSheet(INPUT_STYLE)
        self.combo_status.setStyleSheet(INPUT_STYLE)

        btn_pdf = QPushButton("🖨 Exportar PDF")
        btn_pdf.clicked.connect(self.exportar_pdf)
        btn_pdf.setStyleSheet(PRIMARY_BUTTON_STYLE)
        btn_pdf.setCursor(Qt.PointingHandCursor)

        filtros.addWidget(self.input_busca)
        filtros.addWidget(self.combo_categoria)
        filtros.addWidget(self.combo_usuario)
        filtros.addWidget(self.combo_status)
        filtros.addWidget(btn_pdf)

        layout.addLayout(filtros)

        # ------------------------------------------------------------
        # Contagem
        # ------------------------------------------------------------
        self.label_total = QLabel("Total: 0 ticket(s) finalizado(s)")
        self.label_total.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(self.label_total)

        # ------------------------------------------------------------
        # Scroll
        # ------------------------------------------------------------
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)

        self.scroll.setWidget(self.scroll_content)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

    # ================================================================
    #   Carregar Tickets
    # ================================================================
    def carregar_tickets(self):
        # Carrega todos e mantém apenas finalizados (Concluídos + Cancelados)
        todos = listar_todos_tickets()

        def _is_finalizado(t):
            status = str(t.get("status", "")).lower()
            return ("concl" in status) or ("cancel" in status)

        self.todos_tickets = [t for t in todos if _is_finalizado(t)]

        # Preencher combos de categoria/usuário sem duplicar opções
        self._popular_combos()
        self.aplicar_filtros()

    def _popular_combos(self):
        # Limpa e repopula para evitar duplicações ao recarregar
        self.combo_categoria.blockSignals(True)
        self.combo_usuario.blockSignals(True)

        self.combo_categoria.clear()
        self.combo_usuario.clear()

        self.combo_categoria.addItem("Todas as categorias")
        self.combo_usuario.addItem("Todos os usuários")

        categorias = sorted({str(t.get("categoria", ""))
                            for t in self.todos_tickets if t.get("categoria")})
        usuarios = sorted({str(t.get("usuario_criador", ""))
                          for t in self.todos_tickets if t.get("usuario_criador")})

        for c in categorias:
            self.combo_categoria.addItem(c)

        for u in usuarios:
            self.combo_usuario.addItem(u)

        self.combo_categoria.blockSignals(False)
        self.combo_usuario.blockSignals(False)

    # ================================================================
    #   Aplicar Filtros
    # ================================================================
    def aplicar_filtros(self):
        termo = self.input_busca.text().lower().strip()
        categoria_sel = self.combo_categoria.currentText()
        usuario_sel = self.combo_usuario.currentText()
        status_sel = self.combo_status.currentText().lower()

        self.tickets_filtrados = []

        for t in self.todos_tickets:
            # Status (Concluído/Cancelado) ou Todos
            status_txt = str(t.get("status", "")).lower()
            if status_sel != "todos os status":
                if status_sel == "concluído":
                    if "concl" not in status_txt:
                        continue
                elif status_sel == "cancelado":
                    if "cancel" not in status_txt:
                        continue

            # Categoria
            if categoria_sel != "Todas as categorias" and str(t.get("categoria", "")) != categoria_sel:
                continue

            # Usuário
            if usuario_sel != "Todos os usuários" and str(t.get("usuario_criador", "")) != usuario_sel:
                continue

            # Busca
            if termo:
                titulo = str(t.get("titulo", "")).lower()
                descricao = str(t.get("descricao", "")).lower()
                if termo not in titulo and termo not in descricao:
                    continue

            self.tickets_filtrados.append(t)

        self.renderizar_tickets()

    # ================================================================
    #   Renderizar
    # ================================================================
    def renderizar_tickets(self):
        # limpar
        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if not self.tickets_filtrados:
            msg = QLabel("Nenhum ticket encontrado.")
            msg.setAlignment(Qt.AlignCenter)
            msg.setStyleSheet("font-size: 16px;")
            self.scroll_layout.addWidget(msg)
        else:
            for ticket in self.tickets_filtrados:
                card = TicketCard(
                    ticket,
                    usuario={"tipo": "membro"},  # impede edição
                    visualizar_callback=self.visualizar_ticket
                )
                self.scroll_layout.addWidget(card)

        self.label_total.setText(
            f"Total: {len(self.tickets_filtrados)} ticket(s) finalizado(s)"
        )

    # ================================================================
    #   Visualizar Ticket
    # ================================================================
    def visualizar_ticket(self, ticket):
        dlg = TicketDetailDialog(ticket, {"tipo": "membro"})  # bloqueia edição
        dlg.exec()

    # ================================================================
    #   Exportar PDF
    # ================================================================
    def exportar_pdf(self):
        caminho, _ = QFileDialog.getSaveFileName(
            self,
            "Salvar PDF",
            "relatorio_tickets_finalizados.pdf",
            "PDF (*.pdf)"
        )
        if not caminho:
            return

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 14)
        pdf.cell(
            0, 10, "Relatório de Tickets Finalizados (Concluídos e Cancelados)", ln=True, align="C")
        pdf.ln(6)

        for t in self.tickets_filtrados:
            id_ticket = str(t.get('id_ticket', ''))
            titulo = str(t.get('titulo', ''))
            usuario = str(t.get('usuario_criador', ''))
            categoria = str(t.get('categoria', ''))
            data = str(t.get('data_hora', ''))
            descricao = str(t.get('descricao', ''))
            status = str(t.get('status', ''))

            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 8, f"#{id_ticket} - {titulo}", ln=True)

            pdf.set_font("Arial", size=10)
            pdf.multi_cell(
                0, 6,
                f"Status: {status}\n"
                f"Usuário: {usuario}\n"
                f"Categoria: {categoria}\n"
                f"Data: {data}\n"
                f"Descrição: {descricao}\n"
                "--------------------------------------------"
            )

        pdf.output(caminho)
        QMessageBox.information(self, "Sucesso", "PDF exportado com sucesso!")

    def _action_button_style(self):
        return BUTTON_STYLE
