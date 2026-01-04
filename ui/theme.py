import os
import json
from typing import Optional
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import Qt


class ThemeManager:
    """Gerencia temas (light / dark). Persiste escolha em data/settings.json.

    Aplica tanto stylesheet quanto QPalette para garantir legibilidade no tema escuro
    mesmo quando partes da UI possuem estilos locais.
    """

    SETTINGS_FILE = os.path.join(os.getcwd(), 'data', 'settings.json')

    @classmethod
    def _ensure_settings_dir(cls):
        d = os.path.dirname(cls.SETTINGS_FILE)
        if not os.path.exists(d):
            os.makedirs(d)

    @classmethod
    def load_user_theme(cls) -> str:
        cls._ensure_settings_dir()
        if not os.path.exists(cls.SETTINGS_FILE):
            return 'light'
        try:
            with open(cls.SETTINGS_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('theme', 'light')
        except Exception:
            return 'light'

    @classmethod
    def save_user_theme(cls, theme: str):
        cls._ensure_settings_dir()
        try:
            with open(cls.SETTINGS_FILE, 'w', encoding='utf-8') as f:
                json.dump({'theme': theme}, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    @classmethod
    def apply_theme(cls, app: QApplication, theme: Optional[str] = None):
        if theme is None:
            theme = cls.load_user_theme()
        css = cls._get_stylesheet(theme)
        if css:
            app.setStyleSheet(css)
        # aplicar paleta complementar
        cls._apply_palette(app, theme)
        # persist selection
        cls.save_user_theme(theme)

    @classmethod
    def toggle_theme(cls, app: QApplication):
        current = cls.load_user_theme()
        nxt = 'dark' if current == 'light' else 'light'
        cls.apply_theme(app, nxt)

    @classmethod
    def _apply_palette(cls, app: QApplication, theme: str):
        if theme == 'dark':
            p = QPalette()
            p.setColor(QPalette.Window, QColor('#121212'))
            p.setColor(QPalette.WindowText, QColor('#EAEAEA'))
            p.setColor(QPalette.Base, QColor('#1A1A1A'))
            p.setColor(QPalette.AlternateBase, QColor('#141414'))
            p.setColor(QPalette.ToolTipBase, QColor('#EAEAEA'))
            p.setColor(QPalette.ToolTipText, QColor('#EAEAEA'))
            p.setColor(QPalette.Text, QColor('#EAEAEA'))
            p.setColor(QPalette.Button, QColor('#1F1F1F'))
            p.setColor(QPalette.ButtonText, QColor('#EAEAEA'))
            p.setColor(QPalette.BrightText, QColor('#FF0000'))
            p.setColor(QPalette.Highlight, QColor('#3A7BD5'))
            p.setColor(QPalette.HighlightedText, QColor('#ffffff'))
            # disabled
            p.setColor(QPalette.Disabled, QPalette.Text, QColor('#7A7A7A'))
            app.setPalette(p)
        else:
            # reset to default style palette for light theme
            try:
                default = app.style().standardPalette()
                app.setPalette(default)
            except Exception:
                pass

    @classmethod
    def _get_stylesheet(cls, theme: str) -> str:
        # estilos básicos para uniformizar a interface; pode ser estendido
        if theme == 'dark':
            return """
                QWidget { background-color: #121212; color: #EAEAEA; }
                QLabel { color: #EAEAEA; }
                QGroupBox { border: 1px solid #333; margin-top: 6px; }
                QGroupBox:title { subcontrol-origin: margin; subcontrol-position: top left; padding: 4px 8px; }
                QPushButton { background-color: #1F1F1F; border: 1px solid #333; color: #EAEAEA; padding: 6px 10px; border-radius:6px; }
                QPushButton:hover { background-color: #2A2A2A; }
                QTextEdit, QLineEdit, QPlainTextEdit { background-color: #1A1A1A; color: #EAEAEA; border: 1px solid #333; }
                QScrollArea { background: transparent; }
                QComboBox { background-color: #1A1A1A; color: #EAEAEA; border: 1px solid #333; }
                QHeaderView::section { background-color: #1F1F1F; color: #EAEAEA; }
                QTableView { background-color: #141414; color: #EAEAEA; gridline-color: #2A2A2A; }
                QToolTip { background-color: #EAEAEA; color: #121212; border: 1px solid #444; }
            """
        # light
        return """
            QWidget { background-color: #f7f9fb; color: #222; }
            QLabel { color: #222; }
            QGroupBox { border: 1px solid #E0E0E0; margin-top: 6px; }
            QGroupBox:title { subcontrol-origin: margin; subcontrol-position: top left; padding: 4px 8px; }
            QPushButton { background-color: #E5E5E5; border: 1px solid #C9C9C9; color: #222; padding: 6px 10px; border-radius:6px; }
            QPushButton:hover { background-color: #DDDDDD; }
            QTextEdit, QLineEdit, QPlainTextEdit { background-color: #ffffff; color: #000000; border: 1px solid #cccccc; }
            QScrollArea { background: transparent; }
        """
