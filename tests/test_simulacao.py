import unittest
from scripts.simulacao import Evento, Politica, Resultado, avaliar, cenarios


class TesteControles(unittest.TestCase):
    def test_resultados_dos_seis_cenarios(self):
        esperados = [
            Resultado(5, 4, 0, 1, 0),
            Resultado(3, 3, 2, 0, 0),
            Resultado(5, 4, 0, 1, 0),
            Resultado(3, 3, 2, 0, 0),
            Resultado(4, 3, 0, 1, 0),
            Resultado(3, 3, 1, 0, 1),
        ]
        for (_, nome, eventos, politica), esperado in zip(cenarios(), esperados):
            with self.subTest(politica=nome):
                self.assertEqual(avaliar(eventos, politica), esperado)

    def test_mfa_bloqueia_acesso_sem_segundo_fator(self):
        r = avaliar([Evento("lab-web", True)], Politica(exigir_mfa=True))
        self.assertEqual(r.sucessos, 0)
        self.assertEqual(r.falhas, 1)

    def test_mfa_aceita_segundo_fator_valido(self):
        r = avaliar([Evento("lab-web", True, True)], Politica(exigir_mfa=True))
        self.assertEqual(r.sucessos, 1)

    def test_falhas_da_mesma_conta_nao_acionam_correlacao(self):
        r = avaliar([Evento("lab-a", False)] * 3, Politica(limite_identidades=3))
        self.assertEqual(r.alertas, 0)

    def test_conservacao_dos_eventos(self):
        for _, _, eventos, politica in cenarios():
            r = avaliar(eventos, politica)
            self.assertEqual(r.permitidas + r.bloqueadas, len(eventos))
            self.assertEqual(r.falhas + r.sucessos, r.permitidas)


if __name__ == "__main__":
    unittest.main()
