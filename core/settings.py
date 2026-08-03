"""
core/settings.py
Módulo responsável pela inicialização da infraestrutura do sistema e
pela persistência segura de preferências do usuário (settings.json).
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(BASE_DIR, "data")
CONFIG_FILE = os.path.join(CONFIG_DIR, "settings.json")


def inicializar_sistema():
    """Garante a infraestrutura inicial do sistema.
    - Inicializa/migra o banco de dados SQLite.
    - Cria os diretórios locais de anexos e configurações.
    - Gera o arquivo settings.json padrão se não existir.
    """
    from data.database import inicializar_db
    inicializar_db()

    # Garantir existência do diretório de anexos local
    attachments_dir = os.path.join(os.getcwd(), "attachments")
    os.makedirs(attachments_dir, exist_ok=True)
    os.makedirs(CONFIG_DIR, exist_ok=True)

    # Gerar configurações padrão na primeira execução
    if not os.path.exists(CONFIG_FILE):
        salvar_settings({
            "tema": "light",
            "idioma": "pt-BR",
            "usuario": None,
            "login_automatico": False
        })


def carregar_settings() -> dict:
    """Carrega o dicionário de configurações do arquivo settings.json.
    
    Returns:
        dict: Dicionário com preferências (tema, idioma, usuario, login_automatico).
    """
    if not os.path.exists(CONFIG_FILE):
        return {"tema": "light", "idioma": "pt-BR", "usuario": None, "login_automatico": False}
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, dict):
                return {"tema": "light", "idioma": "pt-BR", "usuario": None, "login_automatico": False}
            return data
    except Exception:
        return {"tema": "light", "idioma": "pt-BR", "usuario": None, "login_automatico": False}


def salvar_settings(settings: dict):
    """Salva o dicionário de configurações no settings.json preservando todas as chaves.
    
    Args:
        settings (dict): Dicionário contendo as chaves atualizadas a serem salvas.
    """
    os.makedirs(CONFIG_DIR, exist_ok=True)
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=4, ensure_ascii=False)
    except Exception as exc:
        print(f"Erro ao salvar configurações: {exc}")


