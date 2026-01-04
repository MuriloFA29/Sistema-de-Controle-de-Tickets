class Theme:
    """Classe base de um tema genérico (cores, bordas, fontes)."""

    # Cores principais
    WINDOW_BG = "#ffffff"
    TEXT_COLOR = "#000000"
    CARD_BG = "#f7f7f7"
    CARD_BORDER = "#d0d0d0"

    INPUT_BG = "#ffffff"
    INPUT_BORDER = "#c8c8c8"

    BUTTON_BG = "#0078d4"         # Azul padrão Windows 11
    BUTTON_BG_HOVER = "#106ebe"
    BUTTON_TEXT = "#ffffff"

    BUTTON_SECONDARY_BG = "#e5e5e5"
    BUTTON_SECONDARY_TEXT = "#000000"

    # Estilização base
    RADIUS = 8
    PADDING = 8


class LightTheme(Theme):
    """Tema claro estilo Windows 11."""
    WINDOW_BG = "#ffffff"
    TEXT_COLOR = "#000000"
    CARD_BG = "#fafafa"
    CARD_BORDER = "#dcdcdc"
    INPUT_BG = "#ffffff"
    INPUT_BORDER = "#bfbfbf"


class DarkTheme(Theme):
    """Tema escuro Windows 11 (iremos ativar depois)."""
    WINDOW_BG = "#1e1e1e"
    TEXT_COLOR = "#e0e0e0"
    CARD_BG = "#2a2a2a"
    CARD_BORDER = "#3a3a3a"
    INPUT_BG = "#2c2c2c"
    INPUT_BORDER = "#444444"
    BUTTON_BG = "#005fb8"
    BUTTON_TEXT = "#ffffff"
    BUTTON_SECONDARY_BG = "#3a3a3a"
    BUTTON_SECONDARY_TEXT = "#ffffff"


# ======================
#  GERENCIADOR DE TEMAS
# ======================
class ThemeManager:
    current_theme = LightTheme()   # Default

    @classmethod
    def set_light(cls):
        cls.current_theme = LightTheme()

    @classmethod
    def set_dark(cls):
        cls.current_theme = DarkTheme()

    @classmethod
    def t(cls):
        """Retorna o tema atual."""
        return cls.current_theme
