from mysql.connector import Error

from operacoesbd import (
    adicionar_manifestacao,
    buscar_por_id,
    buscar_por_nome,
    conectar,
    encerrar_conexao,
    listar_manifestacoes,
)


def exibir_manifestacoes(manifestacoes):
    if not manifestacoes:
        print("Nenhuma manifestação encontrada.")
        return

    for manifestacao in manifestacoes:
        identificador, nome, mensagem, criado_em = manifestacao
        print(f"\nÍndice: {identificador} | Nome: {nome} | Registrada em: {criado_em}")
        print(f"Manifestação: {mensagem}")


def ler_indice():
    try:
        return int(input("Digite o índice da manifestação: "))
    except ValueError:
        print("O índice precisa ser um número inteiro.")
        return None


def executar():
    conexao = conectar()
    try:
        while True:
            print(
                "\n1) Listar manifestações"
                "\n2) Pesquisar por nome"
                "\n3) Pesquisar por índice"
                "\n4) Registrar manifestação"
                "\n5) Sair"
            )
            try:
                opcao = int(input("Digite sua opção: "))
            except ValueError:
                print("Digite apenas o número da opção.")
                continue

            if opcao == 1:
                exibir_manifestacoes(listar_manifestacoes(conexao))
            elif opcao == 2:
                nome = input("Digite o nome para pesquisar: ").strip()
                if not nome:
                    print("O nome não pode ficar vazio.")
                    continue
                exibir_manifestacoes(buscar_por_nome(conexao, nome))
            elif opcao == 3:
                indice = ler_indice()
                if indice is not None:
                    exibir_manifestacoes(buscar_por_id(conexao, indice))
            elif opcao == 4:
                nome = input("Nome: ").strip()
                mensagem = input("Manifestação: ").strip()
                if not nome or not mensagem:
                    print("Nome e manifestação são obrigatórios.")
                    continue
                indice = adicionar_manifestacao(conexao, nome, mensagem)
                print(f"Manifestação registrada com sucesso! Índice: {indice}")
            elif opcao == 5:
                break
            else:
                print("Opção inválida.")
    finally:
        encerrar_conexao(conexao)


if __name__ == "__main__":
    try:
        executar()
    except Error as erro:
        print(f"Erro ao acessar o MySQL: {erro}")
