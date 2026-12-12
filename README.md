# Ouvidoria Colaborativa (MySQL) & Locadora de Filmes

Repositório desenvolvido para a disciplina utilizando **Python**, **MySQL** e controle de versão com **Git/GitHub**.

## Estrutura do Repositório

- **`criar_banco.sql`**: Script SQL de criação do banco `ouvidoria` e da tabela `manifestacoes`.
- **`operacoesbd.py`**: Camada de acesso ao MySQL (inserção, listagem, pesquisa parcial por nome e pesquisa por índice/ID).
- **`main.py`**: Interface de terminal da Ouvidoria.
- **`tests/`**: Testes unitários das operações de banco de dados.
- **`locadora/locadora.py`**: Sistema de Locadora de Filmes em Python.

## Como Executar a Ouvidoria

1. Crie o banco de dados no MySQL:
   `sudo mysql < criar_banco.sql`
2. Crie e ative o ambiente virtual e instale as dependências:
   `python3 -m venv .venv && source .venv/bin/activate && python -m pip install -r requirements.txt`
3. Configure as variáveis de ambiente e execute:
   `export OUVIDORIA_DB_USER=root`
   `export OUVIDORIA_DB_PASSWORD="sua-senha"`
   `python main.py`

## Como Executar a Locadora de Filmes

`python3 locadora/locadora.py`

## Fluxo Git/GitHub Utilizado

- Desenvolvimento organizado em branch dedicada (`feature/operacoes-bd`) e integrado à `main`.
# Nota
