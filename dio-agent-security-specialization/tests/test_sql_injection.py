import unittest

from examples.app_fixed import criar_banco as criar_banco_seguro
from examples.app_fixed import login_seguro
from examples.app_vulnerable import criar_banco as criar_banco_vulneravel
from examples.app_vulnerable import login_vulneravel


class SqlInjectionLabTests(unittest.TestCase):
    def test_login_legitimo_funciona_na_versao_vulneravel(self):
        conexao = criar_banco_vulneravel()
        try:
            resultado = login_vulneravel(conexao, "ana", "senha-ficticia-ana")
            self.assertEqual(len(resultado), 1)
            self.assertEqual(resultado[0][1], "ana")
        finally:
            conexao.close()

    def test_payload_altera_consulta_vulneravel_no_banco_em_memoria(self):
        conexao = criar_banco_vulneravel()
        try:
            payload = "' OR '1'='1' -- "
            resultado = login_vulneravel(conexao, payload, "qualquer")
            self.assertEqual(len(resultado), 2)
        finally:
            conexao.close()

    def test_consulta_parametrizada_nao_altera_sintaxe_sql(self):
        conexao = criar_banco_seguro()
        try:
            payload = "' OR '1'='1' -- "
            resultado = login_seguro(conexao, payload, "qualquer")
            self.assertEqual(resultado, [])
        finally:
            conexao.close()

    def test_login_legitimo_funciona_na_versao_corrigida(self):
        conexao = criar_banco_seguro()
        try:
            resultado = login_seguro(conexao, "ana", "senha-ficticia-ana")
            self.assertEqual(len(resultado), 1)
            self.assertEqual(resultado[0][1], "ana")
        finally:
            conexao.close()


if __name__ == "__main__":
    unittest.main()
