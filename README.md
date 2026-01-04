# Sistema de Controle de Tickets

Este é um sistema de controle de tickets desenvolvido em Python, com interface gráfica utilizando PySide6 e persistência de dados em banco de dados SQL. O sistema permite criar, visualizar, atualizar e gerenciar tickets, contando com controle de usuários por nível de acesso e uma interface moderna com suporte a modo claro e escuro.

## Como Rodar

### Requisitos

- Python 3.10 ou superior.
- Dependências do projeto.
- Sistema Operacional: Windows (aplicação desktop)

### Passos

1. **Clone o repositório:**
   Se ainda não tiver o projeto, clone-o para sua máquina local com o comando:
   ```bash
   git clone https://github.com/seu-usuario/Sistema-de-Controle-de-Tickets.git

2. **Acesse a pasta do projeto**
   ```bash
   cd Sistema-de-Controle-de-Tickets

3. **Instale as dependências**
   ```bash
   pip install pyside6
   ```

   ```bash
   pip install fpdf

4. **Execute o projeto**
   ```bash
   python main.py

## Projeto: Sistema de Controle de Tickets (Ticket Management App)

Este projeto é um sistema de gerenciamento de tickets com interface gráfica (GUI), desenvolvido em Python utilizando PySide6. Ele permite que usuários criem e acompanhem tickets, com controle de permissões entre administradores e membros, além de persistência de dados em banco de dados SQL.

### Funcionalidades:
- Criação de tickets com título, descrição, prioridade e data.
- Criação, visualização, edição e fechamento de tickets.
- Sistema de usuários com níveis de acesso:
  - Admin: visualiza e gerencia todos os tickets.
  - Membro: visualiza apenas seus próprios tickets.
- Interface gráfica moderna e intuitiva.
- Alternância entre modo claro e modo escuro.
- Persistência de dados em banco de dados SQL (SQLite).

### Estrutura do Projeto:
- main.py — Ponto de entrada da aplicação.
- controllers/ — Camada de controle e fluxo da aplicação.
- core/ — Configurações centrais e inicialização do sistema.
- models/ — Modelos de dados e interação com o banco de dados.
- services/ — Regras de negócio e serviços do sistema.
- data/ — Arquivos e configuração do banco de dados.
- ui/ — Interface gráfica desenvolvida com PySide6.
  - components/ — Componentes reutilizáveis da interface.
  - dialogs/ — Janelas de diálogo e modais.
  - windows/ — Janelas principais do sistema.
  - themes/ — Temas visuais (modo claro e escuro).
- utils/ — Funções utilitárias e auxiliares.
- attachments/ — Arquivos anexados aos tickets.

### Conceitos Aplicados:
- Programação Orientada a Objetos (POO) com classes para janelas e componentes da interface.
- Desenvolvimento de aplicação desktop com interface gráfica usando PySide6 (Qt).
- Arquitetura MVC-like aplicada a aplicações desktop.
- Persistência de dados utilizando SQLite.
- Operações CRUD com SQL (INSERT, SELECT, UPDATE, DELETE).
- Controle de usuários e níveis de permissão (admin e membro).
- Manipulação de arquivos JSON para configurações persistentes.
- Inicialização automática do sistema (banco, pastas e configurações).

### Funcionalidades Extras:
- Exportação de tickets concluídos e cancelados em formato .pdf.
- Login automático configurável via sistema de settings.
- Interface gráfica simples e elegante, com tema claro e escuro, mantendo o último tema utilizado ao fechar a aplicação.
