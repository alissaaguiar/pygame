import pytest

from src import config, dados, funcoes, sprites


@pytest.fixture
def estado_norte():
    estado = funcoes.criar_estado_inicial()
    funcoes.selecionar_territorio(estado, "Norte")
    return estado


def test_catalogo_25_missoes_5_territorios():
    contagem = dados.validar_missoes(config.TOTAL_MISSOES, config.TERRITORIOS)
    assert len(dados.MISSOES) == 25
    assert contagem == {
        "Norte": 5,
        "Nordeste": 5,
        "Centro-Oeste": 5,
        "Suldeste": 5,
        "Sul": 5,
    }
    ids = [m["id"] for m in dados.MISSOES]
    assert len(ids) == len(set(ids))


def test_estado_inicial_e_selecao_territorio():
    estado = funcoes.criar_estado_inicial()
    assert estado["status"] == "EM_ANDAMENTO"
    assert estado["pontos"] == 0
    assert estado["territorio_inicial"] is None
    assert estado["territorios_liberados"] == set()

    ok = funcoes.selecionar_territorio(estado, "Norte")
    assert ok is True
    assert estado["territorio_inicial"] == "Norte"
    assert estado["territorio_atual"] == "Norte"
    assert estado["territorios_liberados"] == {"Norte"}


def test_desbloqueio_40_porcento_territorio_inicial():
    estado = funcoes.criar_estado_inicial()
    funcoes.selecionar_territorio(estado, "Norte")
    missoes_norte = funcoes.missoes_do_territorio("Norte")

    # 1 acerto = 20 pts em 100 possíveis = 20% (não libera)
    funcoes.registrar_resultado_missao(estado, missoes_norte[0], True)
    assert estado["territorios_liberados"] == {"Norte"}

    # 2 acertos = 40 pts = 40% (libera todos)
    funcoes.registrar_resultado_missao(estado, missoes_norte[1], True)
    assert estado["territorios_liberados"] == set(config.TERRITORIOS)


def test_pontuacao_acerto_erro_e_nao_repete(estado_norte):
    missao = funcoes.missoes_do_territorio("Norte")[0]
    funcoes.registrar_resultado_missao(estado_norte, missao, True)
    assert estado_norte["pontos"] == 20
    funcoes.registrar_resultado_missao(estado_norte, missao, True)
    assert estado_norte["pontos"] == 20  # não repete

    missao2 = funcoes.missoes_do_territorio("Norte")[1]
    funcoes.registrar_resultado_missao(estado_norte, missao2, False)
    assert estado_norte["pontos"] == 10


def test_registrar_resposta_quiz(estado_norte):
    quiz = next(m for m in dados.MISSOES if m["tipo"] == "QUIZ" and m["territorio"] == "Norte")
    acertou = funcoes.registrar_resposta(estado_norte, quiz, quiz["correta"])
    assert acertou is True
    assert estado_norte["pontos"] == 20
    errado = funcoes.registrar_resposta(estado_norte, next(m for m in dados.MISSOES if m["id"] != quiz["id"] and m["territorio"] == "Norte"), 999)
    assert errado is False
    assert estado_norte["pontos"] == 10


def test_vitoria_atinge_275():
    estado = funcoes.criar_estado_inicial()
    funcoes.selecionar_territorio(estado, "Norte")
    # 14 acertos * 20 = 280 >= 275
    for missao in dados.MISSOES[:14]:
        funcoes.registrar_resultado_missao(estado, missao, True)
    assert estado["pontos"] >= config.META_PONTOS_VITORIA
    assert estado["status"] == "VITORIA"


def test_derrota_ao_concluir_25_sem_meta(tmp_path, monkeypatch):
    # evita gravar recorde/ranking real
    monkeypatch.setattr(config, "CAMINHO_RECORDE", tmp_path / "recorde.txt")
    monkeypatch.setattr(config, "CAMINHO_RANKING", tmp_path / "ranking.txt")

    estado = funcoes.criar_estado_inicial()
    funcoes.selecionar_territorio(estado, "Norte")
    # acerta 2 no território inicial para liberar os demais (regra 40%), depois erra o resto
    missoes_norte = funcoes.missoes_do_territorio("Norte")
    funcoes.registrar_resultado_missao(estado, missoes_norte[0], True)
    funcoes.registrar_resultado_missao(estado, missoes_norte[1], True)
    assert estado["territorios_liberados"] == set(config.TERRITORIOS)

    for missao in dados.MISSOES:
        if missao["id"] not in estado["concluidas"]:
            funcoes.registrar_resultado_missao(estado, missao, False)
    assert len(estado["concluidas"]) == 25
    assert estado["pontos"] < config.META_PONTOS_VITORIA
    assert estado["status"] == "DERROTA"


def test_ponto_no_poligono_e_hit_territorio():
    # ponto central aproximado do Norte
    assert sprites.ponto_no_poligono((250, 230), config.DISTRIBUICAO_TERRITORIOS["Norte"]["poligono"]) is True
    assert sprites.ponto_no_poligono((10, 10), config.DISTRIBUICAO_TERRITORIOS["Norte"]["poligono"]) is False
    assert sprites.obter_territorio_no_ponto((455, 255)) == "Nordeste"
    assert sprites.obter_territorio_no_ponto((315, 485)) == "Sul"
    assert sprites.obter_territorio_no_ponto((5, 5)) is None