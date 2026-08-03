# 🎫 Sistema de Controle de Tickets (Desktop App)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Qt](https://img.shields.io/badge/PySide6-Qt6-green?logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?logo=sqlite&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-MVC%20%2F%20Layered-orange)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

Um sistema desktop moderno e completo de **Gerenciamento de Tickets e Chamados de Suporte**, construído em **Python** utilizando **PySide6 (Qt6)** e **SQLite3**. Projetado com arquitetura em camadas (MVC/Layered Architecture), criptografia de senhas (SHA-256), suporte a anexos, Quadro Kanban interativo (Drag & Drop), relatórios em PDF e alternância de temas (Claro e Escuro).

---

## 🎯 Destaques do Projeto

- **📊 Quadro Kanban (Trello)**: Gestão visual de chamados por colunas (`Pendente`, `Em andamento`, `Concluído`) com funcionalidade **Drag & Drop** e indicadores dinâmicos.
- **🔐 Controle de Acesso Baseado em Níveis (RBAC)**:
  - **Administrador**: Gestão global de chamados, alteração de status, relatórios e controle de usuários.
  - **Membro**: Abertura de novos chamados, acompanhamento de tickets próprios e visualização do Kanban.
- **🛡️ Criptografia & Segurança**: Senhas armazenadas com **Hash SHA-256** e migração transparente de dados legados.
- **🖥️ Captura Automática de Metadados**: Registra automaticamente o nome da máquina (hostname) e o usuário do sistema operacional.
- **📎 Suporte a Anexos**: Upload seguro e isolado no diretório `./attachments` com abertura direta pelo sistema.
- **🎨 Design System Flexível**: Alternância de temas **Claro (Light)** e **Escuro (Dark/Slate)** com persistência de preferências em JSON.
- **🖨️ Exportação de Relatórios**: Geração automática de documentos PDF para chamados finalizados através do `FPDF`.

---

## 📂 Arquitetura do Projeto (MVC / Layered)

```text
Sistema de Controle de Tickets/
│
├── main.py                    # Ponto de entrada principal e inicializador da UI Qt
├── core/                      # Configurações globais e inicialização de ambiente
│   └── settings.py            # Persistência de preferências (theme, login auto)
├── data/                      # Camada de Persistência de Dados
│   ├── database.py            # Conexão SQLite, Chaves Estrangeiras e Migrações
│   ├── schema.sql             # Definição DDL das tabelas (usuarios, tickets)
│   └── banco.db               # Banco de dados SQLite local
├── models/                    # Modelos de Domínio (POO)
│   ├── usuario.py             # Entidade Usuario (id, nome, usuario, senha, tipo)
│   └── ticket.py              # Entidade Ticket (id, titulo, status, maquina, anexos)
├── services/                  # Regras de Negócio & CRUD (Service Layer)
│   ├── usuario_service.py     # Autenticação, Hashing SHA-256 e gestão de usuários
│   └── ticket_service.py      # Operações de tickets, busca por perfil e Kanban
├── controllers/               # Controladores de Fluxo (Controller Layer)
│   ├── usuario_controller.py
│   └── ticket_controller.py
├── ui/                        # Interface Gráfica (PySide6 / Qt6)
│   ├── theme.py               # Gerenciador de Temas (Dark Slate / Light Mode)
│   ├── styles.py              # Design System centralizado (Gradientes, QSS)
│   ├── components/            # Componentes visuais (TicketCard, TrelloCard)
│   ├── dialogs/               # Modais (Criar Ticket, Detalhes, Cadastro)
│   └── windows/               # Janelas Principais (Login, Admin, Membro, Trello, Relatórios)
├── utils/                     # Utilitários e Segurança (Security, Helpers)
└── attachments/               # Diretório local isolado para anexos enviados
```

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
- **Python 3.10** ou superior instalado.
- Sistema Operacional: Windows, Linux ou macOS.

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/Sistema-de-Controle-de-Tickets.git
   cd Sistema-de-Controle-de-Tickets
   ```

2. **(Opcional) Crie e ative um ambiente virtual:**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/macOS:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install PySide6 fpdf
   ```

4. **Execute a aplicação:**
   ```bash
   python main.py
   ```

---

## 🛠️ Tecnologias e Conceitos Aplicados

- **Python 3.12**: Linguagem principal.
- **PySide6 (Qt for Python)**: Framework GUI moderno com suporte a QSS (Qt Style Sheets) e manipulação gráfica de eventos.
- **SQLite3**: Banco de dados relacional embarcado com suporte a **Foreign Keys** (`PRAGMA foreign_keys = ON`).
- **FPDF**: Biblioteca para geração dinâmica de relatórios em documento PDF.
- **Hashlib (SHA-256)**: Criptografia unidirecional para segurança de credenciais.
- **Princípios SOLID & Clean Code**: Separação clara entre camada visual (UI), controle (Controllers), regras de negócio (Services) e modelo (Models).

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---
*Desenvolvido como projeto de portfólio para demonstrar engenharia de software com Python, PySide6 e SQLite.*
