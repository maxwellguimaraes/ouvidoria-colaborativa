from operacoesbd import *

conexao = criarConexao()

while True:
    print('\n1) Listar \n2) Pesquisar \n3) Adicionar \n4) Sair')
    try:
        opcao = int(input('Digite a sua opção: '))
    except ValueError:
        print('Digite apenas o número da opção.')
        continue

    if opcao == 1:
        filmes = listarBancoDados(conexao, 'select * from Filmes;')
        for item in filmes:
            print('Código:', item[0], '| Nome do filme:', item[1], '| lançado em', item[3])

    elif opcao == 2:
        try:
            codigo_filme = int(input('Insira o código do filme: '))
        except ValueError:
            print('O código precisa ser um número.')
            continue
        consulta = 'select * from Filmes where codigo = %s;'
        filmes = listarBancoDados(conexao, consulta, [codigo_filme])
        if not filmes:
            print('Filme não encontrado.')
        for item in filmes:
            print('Nome do filme:', item[1], '| lançado em', item[3])
            print('Sinopse:', item[2])

    elif opcao == 3:
        titulo = input('Título: ')
        sinopse = input('Sinopse: ')
        try:
            ano = int(input('Ano: '))
        except ValueError:
            print('O ano precisa ser um número.')
            continue
        consulta = 'insert into Filmes (titulo,sinopse,ano) values (%s,%s,%s);'
        codigo = insertNoBancoDados(conexao, consulta, [titulo, sinopse, ano])
        print('Filme cadastrado com sucesso! O código é', codigo)

    elif opcao == 4:
        break

    else:
        print('Opção inválida')

encerrarConexao(conexao)
print('Obrigado por usar o app.')