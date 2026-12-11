# Ouvidoria colaborativa

Aplicação de terminal em Python para registrar, listar e pesquisar manifestações
em um banco de dados MySQL. A pesquisa por nome aceita parte do nome; a pesquisa
por índice usa o identificador gerado pelo banco.

## Requisitos

- Python 3.9 ou superior
- MySQL 8.0 ou compatível

## Configuração

1. Crie o banco e a tabela executando `criar_banco.sql` no MySQL:

   ```sh
   mysql -u root -p < criar_banco.sql
   ```

2. Crie e ative um ambiente virtual e instale a dependência:

   ```sh
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Configure a conexão por variáveis de ambiente. Os valores padrão são
   `localhost:3306`, usuário `root`, senha vazia e banco `ouvidoria`.

   ```sh
   export OUVIDORIA_DB_HOST=localhost
   export OUVIDORIA_DB_PORT=3306
   export OUVIDORIA_DB_USER=root
   export OUVIDORIA_DB_PASSWORD='sua-senha'
   export OUVIDORIA_DB_NAME=ouvidoria
   ```

   No Windows PowerShell, use `$env:OUVIDORIA_DB_PASSWORD="sua-senha"` (e
   configure da mesma forma as outras variáveis, se necessário). Não inclua
   senhas ou arquivos `.env` no Git.

4. Inicie o programa:

   ```sh
   python main.py
   ```

## Colaboração com Git e GitHub

1. Cada integrante clona o repositório e cria uma branch para sua tarefa:

   ```sh
   git clone https://github.com/maxwellguimaraes/ouvidoria-colaborativa.git
   cd ouvidoria-colaborativa
   git switch -c feat/minha-tarefa
   ```

2. Faça commits pequenos e descritivos na sua branch; publique-a e abra um Pull
   Request para revisão antes de integrar à branch principal.

3. Dividam as tarefas entre os integrantes e registrem decisões, problemas e
   revisão nos Issues e Pull Requests do GitHub. Não compartilhem credenciais do
   banco; cada pessoa deve configurar suas próprias variáveis de ambiente.

## Funcionalidades

- Listar manifestações cadastradas
- Pesquisar manifestações pelo nome (busca parcial)
- Pesquisar uma manifestação pelo índice/ID
- Cadastrar uma manifestação com nome e mensagem
