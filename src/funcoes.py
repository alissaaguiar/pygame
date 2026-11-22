# def calcular_pontos(pontos_atual, pontos_ganhos):
#     """Soma os pontos ganhos à pontuação atual."""
#     return pontos_atual + pontos_ganhos


# def tomar_dano(vida_atual, dano):
#     """Reduz a vida atual com base no dano recebido."""
#     return vida_atual - dano


# def jogador_perdeu(vidas):
#     """Indica se o jogador ficou sem vidas."""
#     return vidas <= 0


# def limitar_valor(valor, minimo, maximo):
#     """Mantém um valor dentro do intervalo [minimo, maximo]."""
#     if valor < minimo:
#         return minimo
#     if valor > maximo:
#         return maximo
#     return valor


# def verificar_colisao(retangulo_1, retangulo_2):
#     """Verifica sobreposição entre dois retângulos do Pygame."""
#     return retangulo_1.colliderect(retangulo_2)

from datetime import datetime
from src import config
from src.dados import DISTRIBUICAO_TERRITORIOS, MISSOES


def criar_estado_inicial():
    return {
        "pontos": 0,
        "territorio_inicial": None,
        "territorio_atual": None,
        "territorios_liberados": set(DISTRIBUICAO_TERRITORIOS.keys()),
        "pontos_por_territorio": {t: 0 for t in DISTRIBUICAO_TERRITORIOS},
        "concluidas": set(),
        "historico": [],
        "status": "EM_ANDAMENTO",  # EM_ANDAMENTO, VITORIA, DERROTA
    }


def max_pontos_territorio(territorio):
    return DISTRIBUICAO_TERRITORIOS[territorio]["qtd"] * config.PONTOS_ACERTO


def percentual_territorio(estado, territorio):
    max_pts = max_pontos_territorio(territorio)
    pts = max(0, estado["pontos_por_territorio"][territorio])
    return (pts / max_pts) * 100.0 if max_pts > 0 else 0.0


def percentual_nacional(estado):
    pts = max(0, estado["pontos"])
    return (pts / config.PONTOS_MAX_NACIONAL) * 100.0


def selecionar_territorio(estado, territorio):
    if estado["territorio_inicial"] is None:
        estado["territorio_inicial"] = territorio
        estado["territorios_liberados"] = {territorio}
        atualizar_desbloqueios(estado)

    if territorio in estado["territorios_liberados"]:
        estado["territorio_atual"] = territorio
        return True
    return False


def atualizar_desbloqueios(estado):
    inicial = estado["territorio_inicial"]
    if inicial is None:
        return
    meta_inicial = max_pontos_territorio(inicial) * config.LIMIAR_DESBLOQUEIO_PCT
    if estado["pontos_por_territorio"][inicial] >= meta_inicial:
        estado["territorios_liberados"] = set(DISTRIBUICAO_TERRITORIOS.keys())


def missoes_do_territorio(territorio):
    return [m for m in MISSOES if m["territorio"] == territorio]


def registrar_resposta(estado, missao, indice_escolhido):
    if missao["id"] in estado["concluidas"] or estado["status"] != "EM_ANDAMENTO":
        return False

    acertou = indice_escolhido == missao["correta"]
    delta = config.PONTOS_ACERTO if acertou else config.PONTOS_ERRO

    estado["pontos"] += delta
    estado["pontos_por_territorio"][missao["territorio"]] += delta
    estado["concluidas"].add(missao["id"])
    estado["historico"].append({
        "id": missao["id"],
        "territorio": missao["territorio"],
        "titulo": missao["titulo"],
        "acertou": acertou,
        "delta": delta,
    })

    atualizar_desbloqueios(estado)
    verificar_fim_de_jogo(estado)
    return acertou


def verificar_fim_de_jogo(estado):
    if estado["pontos"] >= config.META_PONTOS_VITORIA:
        estado["status"] = "VITORIA"
        salvar_resultado_partida(estado)
        return "VITORIA"

    if len(estado["concluidas"]) >= config.TOTAL_MISSOES:
        estado["status"] = "DERROTA"
        salvar_resultado_partida(estado)
        return "DERROTA"

    disponiveis_liberadas = [
        m for m in MISSOES
        if m["territorio"] in estado["territorios_liberados"] and m["id"] not in estado["concluidas"]
    ]
    if not disponiveis_liberadas:
        estado["status"] = "DERROTA"
        salvar_resultado_partida(estado)
        return "DERROTA"

    return "EM_ANDAMENTO"


def ler_recorde():
    try:
        conteudo = config.CAMINHO_RECORDE.read_text(encoding="utf-8").strip()
        return int(conteudo) if conteudo else 0
    except (FileNotFoundError, ValueError):
        return 0


def salvar_resultado_partida(estado):
    pts = estado["pontos"]
    recorde_atual = ler_recorde()
    if pts > recorde_atual:
        config.CAMINHO_RECORDE.write_text(str(pts), encoding="utf-8")

    data_str = datetime.now().strftime("%d/%m/%Y %H:%M")
    linha = f"{data_str} | Status: {estado['status']} | Pontos: {pts} ({percentual_nacional(estado):.1f}%)\n"
    with open(config.CAMINHO_RANKING, "a", encoding="utf-8") as arq:
        arq.write(linha)