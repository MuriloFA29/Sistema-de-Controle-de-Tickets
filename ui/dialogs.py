# ui/dialogs.py
"""
Diálogos reutilizáveis baseados em PySide6 para substituir interações de terminal.
Funções:
- confirm(message, title) -> bool
- alert(message, title) -> None
- prompt(message, title, default) -> Optional[str]

Projetado para ser usado quando existir um QApplication ativo. Não faz fallback para terminal.
"""
from typing import Optional

from PySide6.QtWidgets import QMessageBox, QInputDialog, QApplication


def _get_parent():
    """Retorna a janela ativa como parent do diálogo, ou None."""
    try:
        return QApplication.activeWindow()
    except Exception:
        return None


def confirm(message: str, title: str = "Confirmar") -> bool:
    """Mostra um diálogo de confirmação (Sim / Não). Retorna True se o usuário escolher Sim."""
    parent = _get_parent()
    reply = QMessageBox.question(
        parent,
        title,
        message,
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
    )
    return reply == QMessageBox.StandardButton.Yes


def alert(message: str, title: str = "Aviso") -> None:
    """Mostra um diálogo informativo simples."""
    parent = _get_parent()
    QMessageBox.information(parent, title, message)


def prompt(message: str, title: str = "Entrada", default: str = "") -> Optional[str]:
    """Mostra um diálogo para entrada de texto. Retorna a string ou None se cancelado."""
    parent = _get_parent()
    text, ok = QInputDialog.getText(parent, title, message, text=default)
    return text if ok else None
