"""
data/database.py
Gerenciamento de conexões com o banco de dados SQLite (banco.db),
ativação de suporte a Chaves Estrangeiras (Foreign Keys) e rotinas de
migração automática de esquema para retrocompatibilidade.
"""

import os
import sqlite3
import sys


def resource_path(path):
    """Retorna o caminho absoluto do recurso, funcionando tanto em dev quanto em binário PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, path)
    return path


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "banco.db")


def get_db_connection() -> sqlite3.Connection:
    """Cria e retorna uma conexão ativa com o banco de dados SQLite.
    Ativa o suporte a Foreign Keys (PRAGMA foreign_keys = ON) e configura row_factory para dicionário.
    
    Returns:
        sqlite3.Connection: Conexão SQLite configurada.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn


def inicializar_db():
    """Inicializa as tabelas do sistema a partir do schema.sql e executa migração dinâmica de esquema.
    Garante a criação das tabelas 'usuarios' e 'tickets' e associa tickets legados ao campo id_usuario.
    """
    from pathlib import Path
    schema_file = Path(__file__).parent / "schema.sql"
    conn = get_db_connection()
    with open(schema_file, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()

    # Migração dinâmica: adiciona a coluna id_usuario caso o banco venha de versão antiga
    try:
        cur = conn.cursor()
        cur.execute("PRAGMA table_info(tickets)")
        colunas = [row["name"] for row in cur.fetchall()]
        if "id_usuario" not in colunas:
            cur.execute("ALTER TABLE tickets ADD COLUMN id_usuario INTEGER REFERENCES usuarios(id_usuario)")
            conn.commit()

            # Migrar tickets legados associando id_usuario pelo nome ou login do criador
            cur.execute("""
                UPDATE tickets
                SET id_usuario = (
                    SELECT u.id_usuario FROM usuarios u
                    WHERE u.nome = tickets.usuario_criador OR u.usuario = tickets.usuario_criador
                    LIMIT 1
                )
                WHERE id_usuario IS NULL
            """)
            conn.commit()
    except Exception as exc:
        print(f"Nota na migração de esquema: {exc}")

    conn.close()


