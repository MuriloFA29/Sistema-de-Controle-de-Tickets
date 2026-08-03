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
    def load_user_theme(cls) -> str:
        from core.settings import carregar_settings
        settings = carregar_settings()
        return settings.get("tema", "light")

    @classmethod
    def save_user_theme(cls, theme: str):
        from core.settings import carregar_settings, salvar_settings
        settings = carregar_settings()
        settings["tema"] = theme
        salvar_settings(settings)

    @classmethod
    def apply_theme(cls, app: QApplication, theme: Optional[str] = None):
        if theme is None:
            theme = cls.load_user_theme()
        css = cls._get_stylesheet(theme)
        if css:
            app.setStyleSheet(css)
        cls._apply_palette(app, theme)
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
            p.setColor(QPalette.Window, QColor('#0F172A'))        # Slate 900
            p.setColor(QPalette.WindowText, QColor('#F8FAFC'))    # Slate 50
            p.setColor(QPalette.Base, QColor('#1E293B'))          # Slate 800
            p.setColor(QPalette.AlternateBase, QColor('#334155')) # Slate 700
            p.setColor(QPalette.ToolTipBase, QColor('#1E293B'))
            p.setColor(QPalette.ToolTipText, QColor('#F8FAFC'))
            p.setColor(QPalette.Text, QColor('#F8FAFC'))
            p.setColor(QPalette.Button, QColor('#1E293B'))
            p.setColor(QPalette.ButtonText, QColor('#F8FAFC'))
            p.setColor(QPalette.BrightText, QColor('#F43F5E'))
            p.setColor(QPalette.Highlight, QColor('#2563EB'))     # Blue 600
            p.setColor(QPalette.HighlightedText, QColor('#FFFFFF'))
            p.setColor(QPalette.Disabled, QPalette.Text, QColor('#64748B'))
            p.setColor(QPalette.Disabled, QPalette.ButtonText, QColor('#64748B'))
            app.setPalette(p)
        else:
            try:
                default = app.style().standardPalette()
                app.setPalette(default)
            except Exception:
                pass

    @classmethod
    def _get_stylesheet(cls, theme: str) -> str:
        if theme == 'dark':
            return """
                QWidget {
                    color: #F8FAFC;
                }
                QMainWindow, QDialog, QMenu {
                    background-color: #0F172A;
                    color: #F8FAFC;
                }
                QLabel, QPushButton {
                    color: #F8FAFC;
                }
                QGroupBox {
                    border: 1px solid #334155;
                    border-radius: 8px;
                    margin-top: 10px;
                    padding-top: 10px;
                    font-weight: 600;
                    color: #F8FAFC;
                }
                QGroupBox:title {
                    subcontrol-origin: margin;
                    subcontrol-position: top left;
                    padding: 0 6px;
                    color: #94A3B8;
                }
                QLineEdit, QTextEdit, QPlainTextEdit, QComboBox, QListWidget, QListView, QTreeView {
                    background-color: #1E293B;
                    color: #F8FAFC;
                    border: 1px solid #334155;
                    border-radius: 8px;
                    padding: 8px 12px;
                    selection-background-color: #2563EB;
                    selection-color: #FFFFFF;
                }
                QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QListWidget:focus {
                    border: 1.5px solid #3B82F6;
                }
                QComboBox QAbstractItemView {
                    background-color: #1E293B;
                    color: #F8FAFC;
                    border: 1px solid #334155;
                    selection-background-color: #2563EB;
                    selection-color: #FFFFFF;
                }
                QScrollArea {
                    background: transparent;
                    border: none;
                }
                QScrollBar:vertical, QScrollBar:horizontal {
                    background: #0F172A;
                    width: 8px;
                    height: 8px;
                    margin: 0px;
                }
                QScrollBar::handle:vertical, QScrollBar::handle:horizontal {
                    background: #334155;
                    min-height: 20px;
                    min-width: 20px;
                    border-radius: 4px;
                }
                QScrollBar::handle:vertical:hover, QScrollBar::handle:horizontal:hover {
                    background: #475569;
                }
                QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
                QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                    height: 0px;
                    width: 0px;
                }
                QHeaderView::section {
                    background-color: #1E293B;
                    color: #F8FAFC;
                    border: 1px solid #334155;
                    padding: 6px;
                }
                QTableView {
                    background-color: #1E293B;
                    color: #F8FAFC;
                    gridline-color: #334155;
                    border: 1px solid #334155;
                    border-radius: 8px;
                }
                QToolTip {
                    background-color: #1E293B;
                    color: #F8FAFC;
                    border: 1px solid #334155;
                    padding: 4px;
                }
            """
        # Light theme
        return """
            QWidget {
                color: #0F172A;
            }
            QMainWindow, QDialog, QMenu {
                background-color: #F8FAFC;
                color: #0F172A;
            }
            QLabel, QPushButton {
                color: #0F172A;
            }
            QGroupBox {
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: 600;
                color: #0F172A;
            }
            QGroupBox:title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 6px;
                color: #64748B;
            }
            QLineEdit, QTextEdit, QPlainTextEdit, QComboBox, QListWidget, QListView, QTreeView {
                background-color: #FFFFFF;
                color: #0F172A;
                border: 1px solid #CBD5E1;
                border-radius: 8px;
                padding: 8px 12px;
                selection-background-color: #2563EB;
                selection-color: #FFFFFF;
            }
            QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QListWidget:focus {
                border: 1.5px solid #2563EB;
            }
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollBar:vertical, QScrollBar:horizontal {
                background: #F1F5F9;
                width: 8px;
                height: 8px;
                margin: 0px;
            }
            QScrollBar::handle:vertical, QScrollBar::handle:horizontal {
                background: #CBD5E1;
                min-height: 20px;
                min-width: 20px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical:hover, QScrollBar::handle:horizontal:hover {
                background: #94A3B8;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                height: 0px;
                width: 0px;
            }
        """



