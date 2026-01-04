# utils/helpers.py
"""
Funções utilitárias simples usadas em partes do sistema que ainda operam via terminal.

Observação:
- Este módulo existe principalmente para manter compatibilidade com fluxos antigos.
- A UI moderna (PySide6) não utiliza input() ou terminal, porém mantemos as funções
  para evitar quebra em controllers legados.
"""

import os
from typing import Callable, Optional

try:
    # Import local dialog adapter se disponível
    from ui.dialogs import confirm as _qt_confirm, alert as _qt_alert, prompt as _qt_prompt
    from PySide6.QtWidgets import QApplication
except Exception:
    _qt_confirm = None
    _qt_alert = None
    _qt_prompt = None
    QApplication = None


def _has_qt_app() -> bool:
    return QApplication is not None and QApplication.instance() is not None


def confirmar(msg: str) -> bool:
    """
    Confirmação genérica. Se houver um QApplication ativo, usa `ui.dialogs.confirm`.
    Caso contrário, faz fallback para input().
    """
    if _has_qt_app() and _qt_confirm:
        return _qt_confirm(msg)
    resposta = input(msg).strip().lower()
    return resposta in {"s", "sim", "y", "yes"}


def limpar_terminal():
    """
    Em modo GUI não há necessidade de limpar terminal — função torna-se no-op.
    Em modo não-GUI, mantém comportamento original.
    """
    if _has_qt_app():
        return
    comando = "cls" if os.name == "nt" else "clear"
    os.system(comando)


def confirmar_acao(msg: str) -> bool:
    """
    Confirmação específica para ações sensíveis. Preferência por diálogo GUI quando disponível.
    """
    if _has_qt_app() and _qt_confirm:
        return _qt_confirm(msg)
    resposta = input(msg).strip().lower()
    return resposta in {"s", "sim"}
