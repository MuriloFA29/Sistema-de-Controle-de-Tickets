import os
import json

# Caminho fixo para configs no C:
CONFIG_DIR = r".\data"
CONFIG_FILE = os.path.join(CONFIG_DIR, "settings.json")


def inicializar_sistema():
    """Inicializa banco, anexos e settings.json."""
    from data.database import inicializar_db
    inicializar_db()
    print("✅ Sistema inicializado e banco de dados pronto.")

    # criar pasta de anexos se não existir
    attachments_dir = os.path.join(os.getcwd(), "attachments")
    if not os.path.exists(attachments_dir):
        os.makedirs(attachments_dir)

    # criar pasta de configs se não existir
    os.makedirs(CONFIG_DIR, exist_ok=True)

    # criar settings.json padrão se não existir
    if not os.path.exists(CONFIG_FILE):
        salvar_settings({
            "tema": "light",
            "idioma": "pt-BR",
            "usuario": None,
            "login_automatico": False
        })


def carregar_settings():
    """Carrega o settings.json."""
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_settings(settings: dict):
    """Salva o settings.json."""
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=4, ensure_ascii=False)
