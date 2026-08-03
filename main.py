"""
main.py
Ponto de entrada principal do Sistema de Controle de Tickets.
Inicializa configurações de banco de dados, aplica temas visuais e roteia o usuário
para a tela correta (Login, Painel Admin ou Painel Membro).
"""

import sys
from PySide6.QtWidgets import QApplication

from core.settings import inicializar_sistema, carregar_settings
from ui.windows.main_window import MainWindow
from ui.windows.member_window import MemberWindow
from ui.windows.admin_window import AdminWindow
from ui.theme import ThemeManager


def main():
    """Inicializa as dependências da aplicação e executa a interface gráfica Qt."""

    # 1. Garante que o banco SQLite, pastas de anexos e configs existam
    inicializar_sistema()

    # 2. Carrega preferências persistidas no arquivo settings.json
    settings = carregar_settings()

    # 3. Inicializa a aplicação gráfica Qt
    app = QApplication(sys.argv)

    # 4. Aplica o tema salvo pelo usuário (Claro ou Escuro)
    ThemeManager.apply_theme(app, settings.get("tema"))

    # 5. Roteamento: verifica se o Login Automático está ativado
    usuario = settings.get("usuario")
    login_auto = settings.get("login_automatico", False)

    if login_auto and usuario:
        # Se habilitado, direciona diretamente para o painel correspondente
        if usuario.get("tipo") == "admin":
            window = AdminWindow(usuario)
        else:
            window = MemberWindow(usuario)
    else:
        # Fluxo padrão: abre a tela inicial do sistema (Login/Cadastro)
        window = MainWindow()

    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())

