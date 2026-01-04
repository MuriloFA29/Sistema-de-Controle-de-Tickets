# Arquivo com estilos reutilizáveis para a aplicação

BUTTON_STYLE = '''
    QPushButton {
        border: 1px solid rgba(0,0,0,0.08);
        padding: 12px;
        border-radius: 8px;
        font-size: 16px;
    }
    QPushButton:hover { background-color: rgba(0,0,0,0.04); }
    QPushButton:pressed { background-color: rgba(0,0,0,0.06); }
'''

# botão principal (ex.: Entrar, Salvar)
PRIMARY_BUTTON_STYLE = '''
    QPushButton {
        background-color: #2D79F2;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 15px;
    }
    QPushButton:hover { background-color: #1F6BE0; }
    QPushButton:pressed { background-color: #1958B8; }
'''

INPUT_STYLE = '''
    QLineEdit, QTextEdit, QPlainTextEdit {
        background: transparent;
        border: 1px solid rgba(0,0,0,0.08);
        border-radius: 6px;
        padding: 6px;
        font-size: 14px;
    }
'''

TITLE_STYLE = '''
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 10px;
'''

SUBTITLE_STYLE = '''
    font-size: 16px;
    margin-bottom: 25px;
'''

# Estilos auxiliares para cards e headers
CARD_STYLE = '''
    QWidget { background-color: rgba(255,255,255,0.02); border-radius: 8px; }
'''
