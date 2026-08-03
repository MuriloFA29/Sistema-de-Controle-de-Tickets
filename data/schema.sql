-- Tabela de usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    usuario TEXT UNIQUE NOT NULL,
    senha TEXT NOT NULL,
    tipo TEXT NOT NULL
);


-- Tabela de tickets
CREATE TABLE IF NOT EXISTS tickets (
    id_ticket INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario INTEGER,
    usuario_criador TEXT NOT NULL,
    data_hora TEXT NOT NULL,
    maquina_usuario TEXT NOT NULL,
    usuario_maquina TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Pendente',
    titulo TEXT NOT NULL,
    descricao TEXT,
    anexos TEXT,
    categoria TEXT DEFAULT 'Geral',
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE
);

