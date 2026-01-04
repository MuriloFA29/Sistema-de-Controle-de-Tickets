# ui/windows/window_manager.py
"""
Window Manager global responsável por:
- Garantir que cada janela identificada por nome só exista uma vez.
- Prevenir múltiplas instâncias de janelas iguais.
- Facilitar abertura, fechamento e rastreamento de janelas.

Este módulo é útil principalmente para telas que não devem ser abertas repetidas vezes,
como dashboards, tela principal, relatórios etc.
"""

from PySide6.QtWidgets import QWidget


class WindowManager:
    def __init__(self):
        # Armazena janelas abertas por nome
        self.windows: dict[str, QWidget] = {}

    # -----------------------------------------------------------
    # ✅ Abrir janela
    # -----------------------------------------------------------
    def open(self, name: str, window: QWidget):
        """
        Abre uma janela mantendo referência única.
        Se já existir, apenas traz à frente.
        """
        if name in self.windows:
            existing = self.windows[name]

            # Se janela foi fechada sem o manager saber
            if not hasattr(existing, "isVisible") or not existing.isVisible():
                del self.windows[name]
                self.windows[name] = window
                window.show()
                return

            # Janela já existe → traz para frente
            existing.raise_()
            existing.activateWindow()
        else:
            self.windows[name] = window
            window.show()

    # -----------------------------------------------------------
    # ✅ Fechar janela específica
    # -----------------------------------------------------------
    def close(self, name: str):
        """
        Fecha apenas uma janela registrada.
        """
        janela = self.windows.get(name)
        if janela:
            janela.close()
            del self.windows[name]

    # -----------------------------------------------------------
    # ✅ Fechar todas
    # -----------------------------------------------------------
    def close_all(self):
        """
        Fecha todas as janelas monitoradas.
        """
        for janela in list(self.windows.values()):
            if hasattr(janela, "close"):
                janela.close()
        self.windows.clear()

    # -----------------------------------------------------------
    # ✅ Obter janela
    # -----------------------------------------------------------
    def get(self, name: str) -> QWidget | None:
        """
        Retorna uma janela pelo nome, se existir.
        """
        return self.windows.get(name)


# Instância global única
window_manager = WindowManager()
