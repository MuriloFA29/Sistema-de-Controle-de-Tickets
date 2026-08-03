# Arquivo com estilos reutilizáveis e modernos para a aplicação

BUTTON_STYLE = '''
    QPushButton {
        border: 1px solid rgba(140, 140, 140, 0.3);
        padding: 9px 16px;
        border-radius: 8px;
        font-size: 13px;
        font-weight: 600;
    }
    QPushButton:hover {
        border-color: #3B82F6;
    }
    QPushButton:pressed {
        opacity: 0.8;
    }
    QPushButton:disabled {
        opacity: 0.45;
    }
'''

PRIMARY_BUTTON_STYLE = '''
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #3B82F6, stop:1 #1D4ED8);
        color: #FFFFFF;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-size: 13.5px;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #2563EB, stop:1 #1E40AF);
    }
    QPushButton:pressed {
        background-color: #1E40AF;
    }
'''

PURPLE_BUTTON_STYLE = '''
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #8B5CF6, stop:1 #6D28D9);
        color: #FFFFFF;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-size: 13.5px;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #7C3AED, stop:1 #5B21B6);
    }
    QPushButton:pressed {
        background-color: #5B21B6;
    }
'''

CYAN_BUTTON_STYLE = '''
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0284C7, stop:1 #0369A1);
        color: #FFFFFF;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-size: 13.5px;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0369A1, stop:1 #075985);
    }
    QPushButton:pressed {
        background-color: #075985;
    }
'''

SUCCESS_BUTTON_STYLE = '''
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #10B981, stop:1 #047857);
        color: #FFFFFF;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-size: 13.5px;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #059669, stop:1 #065F46);
    }
    QPushButton:pressed {
        background-color: #065F46;
    }
'''

DANGER_BUTTON_STYLE = '''
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #EF4444, stop:1 #B91C1C);
        color: #FFFFFF;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-size: 13.5px;
    }
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #DC2626, stop:1 #991B1B);
    }
    QPushButton:pressed {
        background-color: #991B1B;
    }
'''

INPUT_STYLE = '''
    QLineEdit, QTextEdit, QPlainTextEdit, QComboBox {
        border: 1px solid rgba(140, 140, 140, 0.3);
        border-radius: 8px;
        padding: 8px 12px;
        font-size: 13px;
    }
    QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus {
        border: 1.5px solid #3B82F6;
    }
'''

TITLE_STYLE = '''
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 6px;
'''

SUBTITLE_STYLE = '''
    font-size: 14px;
    margin-bottom: 20px;
    opacity: 0.85;
'''

CARD_STYLE = '''
    QWidget {
        border-radius: 10px;
    }
'''



