# from src.funcoes import calcular_pontos, jogador_perdeu, limitar_valor


# def test_calcular_pontos():
#     """Deve somar corretamente os pontos atuais com os pontos ganhos."""
#     assert calcular_pontos(10, 5) == 15


# def test_jogador_perdeu_com_zero_vidas():
#     """Deve indicar derrota quando o total de vidas chega a zero."""
#     assert jogador_perdeu(0) is True


# def test_jogador_nao_perdeu_com_vidas():
#     """Nao deve indicar derrota quando o jogador ainda tem vidas."""
#     assert jogador_perdeu(3) is False


# def test_limitar_valor_abaixo_do_minimo():
#     """Deve retornar o limite minimo quando o valor informado for menor."""
#     assert limitar_valor(-5, 0, 100) == 0


# def test_limitar_valor_acima_do_maximo():
#     """Deve retornar o limite maximo quando o valor informado for maior."""
#     assert limitar_valor(150, 0, 100) == 100


# def test_limitar_valor_dentro_do_intervalo():
#     """Deve manter o valor original quando ele ja estiver no intervalo."""
#     assert limitar_valor(50, 0, 100) == 50

import unittest
from src import funcoes
from src.dados import MISSOES


class TestLogicaCampanha(unittest.TestCase):
    def test_distribuicao_20_missoes(self):
        self.assertEqual(len(MISSOES), 20)
        contagem = {}
        for m in MISSOES:
            contagem[m["territorio"]] = contagem.get(m["territorio"], 0) + 1
        self.assertEqual(contagem, {"Norte": 4, "Sul": 5, "Leste": 5, "Oeste": 6})

    def test_desbloqueio_territorio_40_por_cento(self):
        estado = funcoes.criar_estado_inicial()
        funcoes.selecionar_territorio(estado, "Norte")
        self.assertEqual(estado["territorios_liberados"], {"Norte"})

        missoes_norte = funcoes.missoes_do_territorio("Norte")
        funcoes.registrar_resposta(estado, missoes_norte[0], missoes_norte[0]["correta"])
        self.assertEqual(estado["territorios_liberados"], {"Norte"})

        funcoes.registrar_resposta(estado, missoes_norte[1], missoes_norte[1]["correta"])
        self.assertEqual(estado["territorios_liberados"], {"Norte", "Sul", "Leste", "Oeste"})

    def test_pontuacao_acerto_e_erro(self):
        estado = funcoes.criar_estado_inicial()
        funcoes.selecionar_territorio(estado, "Sul")
        m1, m2 = funcoes.missoes_do_territorio("Sul")[:2]

        funcoes.registrar_resposta(estado, m1, m1["correta"])
        self.assertEqual(estado["pontos"], 20)

        funcoes.registrar_resposta(estado, m2, (m2["correta"] + 1) % 3)
        self.assertEqual(estado["pontos"], 10)

    def test_condicao_vitoria_220_pontos(self):
        estado = funcoes.criar_estado_inicial()
        funcoes.selecionar_territorio(estado, "Norte")
        for m in MISSOES[:11]:
            funcoes.registrar_resposta(estado, m, m["correta"])
        self.assertEqual(estado["pontos"], 220)
        self.assertEqual(estado["status"], "VITORIA")


if __name__ == "__main__":
    unittest.main()