import unittest

from operacoesbd import adicionar_manifestacao, buscar_por_id, buscar_por_nome


class CursorFalso:
    def __init__(self):
        self.executada = None
        self.lastrowid = 17
        self.resultados = [(17, "Ana", "Sugestão", None)]
        self.fechado = False

    def execute(self, consulta, parametros):
        self.executada = (consulta, parametros)

    def fetchall(self):
        return self.resultados

    def close(self):
        self.fechado = True


class ConexaoFalsa:
    def __init__(self):
        self.cursor_falso = CursorFalso()
        self.commits = 0
        self.rollbacks = 0

    def cursor(self):
        return self.cursor_falso

    def commit(self):
        self.commits += 1

    def rollback(self):
        self.rollbacks += 1


class OperacoesBancoDadosTests(unittest.TestCase):
    def test_busca_por_nome_usa_like_com_parametro(self):
        conexao = ConexaoFalsa()

        resultado = buscar_por_nome(conexao, "Ana")

        consulta, parametros = conexao.cursor_falso.executada
        self.assertIn("nome LIKE %s", consulta)
        self.assertEqual(parametros, ("%Ana%",))
        self.assertEqual(resultado, conexao.cursor_falso.resultados)
        self.assertTrue(conexao.cursor_falso.fechado)

    def test_busca_por_indice_usa_parametro(self):
        conexao = ConexaoFalsa()

        buscar_por_id(conexao, 17)

        consulta, parametros = conexao.cursor_falso.executada
        self.assertIn("WHERE id = %s", consulta)
        self.assertEqual(parametros, (17,))

    def test_cadastro_confirma_e_retorna_indice_gerado(self):
        conexao = ConexaoFalsa()

        indice = adicionar_manifestacao(conexao, "Ana", "Sugestão")

        self.assertEqual(indice, 17)
        self.assertEqual(conexao.commits, 1)
        self.assertEqual(conexao.rollbacks, 0)
        self.assertEqual(
            conexao.cursor_falso.executada[1],
            ("Ana", "Sugestão"),
        )


if __name__ == "__main__":
    unittest.main()
