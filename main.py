# main.py
import sys
from PySide6.QtWidgets import QApplication

from core.settings import inicializar_sistema, carregar_settings
from ui.windows.main_window import MainWindow
from ui.windows.member_window import MemberWindow
from ui.windows.admin_window import AdminWindow
from ui.theme import ThemeManager


def main():
    """Ponto de entrada principal da aplicação."""

    # Inicialização do BD, pastas e demais estruturas
    inicializar_sistema()

    # Carregar configs do usuário (settings.json)
    settings = carregar_settings()

    # Aplicação Qt
    app = QApplication([])

    # aplicar tema salvo pelo usuário
    ThemeManager.apply_theme(app, settings.get("tema"))

    # Decidir qual janela abrir
    usuario = settings.get("usuario")
    login_auto = settings.get("login_automatico", False)

    if login_auto and usuario:
        # Se login automático estiver habilitado e houver usuário salvo
        if usuario.get("tipo") == "admin":
            window = AdminWindow(usuario)
        else:
            window = MemberWindow(usuario)
    else:
        # Fluxo normal: abre tela principal (login, cadastro etc.)
        window = MainWindow()

    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
