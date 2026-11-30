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
from src.dados import MISSOES


def criar_estado_inicial():
    """Cria o estado inicial da campanha."""
    return {
        "pontos": 0,
        "territorio_inicial": None,
        "territorio_atual": None,
        "territorios_liberados": set(),
        "pontos_por_territorio": {t: 0 for t in config.DISTRIBUICAO_TERRITORIOS},
        "concluidas": set(),
        "historico": [],
        "status": "EM_ANDAMENTO",  # EM_ANDAMENTO, VITORIA, DERROTA
    }


def max_pontos_territorio(territorio):
    return config.DISTRIBUICAO_TERRITORIOS[territorio]["qtd"] * config.PONTOS_ACERTO


def percentual_territorio(estado, territorio):
    max_pts = max_pontos_territorio(territorio)
    pts = max(0, estado["pontos_por_territorio"].get(territorio, 0))
    return (pts / max_pts) * 100.0 if max_pts > 0 else 0.0


def percentual_nacional(estado):
    pts = max(0, estado["pontos"])
    return (pts / config.PONTOS_MAX_NACIONAL) * 100.0


def selecionar_territorio(estado, territorio):
    """Seleciona território no mapa. Primeiro clique define território inicial."""
    if territorio not in config.DISTRIBUICAO_TERRITORIOS:
        return False

    if estado["territorio_inicial"] is None:
        estado["territorio_inicial"] = territorio
        estado["territorios_liberados"] = {territorio}
        atualizar_desbloqueios(estado)

    if territorio in estado["territorios_liberados"]:
        estado["territorio_atual"] = territorio
        return True
    return False


def atualizar_desbloqueios(estado):
    """Libera todos os territórios quando o inicial atinge 40% do apoio máximo.

    O desbloqueio é permanente: após atingir o limiar, os territórios permanecem
    liberados mesmo que a pontuação do território inicial oscile.
    """
    inicial = estado["territorio_inicial"]
    if inicial is None:
        estado["territorios_liberados"] = set()
        return

    todos = set(config.DISTRIBUICAO_TERRITORIOS.keys())
    if estado["territorios_liberados"] == todos:
        return

    meta_inicial = max_pontos_territorio(inicial) * config.LIMIAR_DESBLOQUEIO_PCT
    if estado["pontos_por_territorio"].get(inicial, 0) >= meta_inicial:
        estado["territorios_liberados"] = todos
    else:
        # Mantém apenas o inicial (ou qualquer já liberado manualmente, improvável).
        estado["territorios_liberados"] = {inicial} | {
            t for t in estado.get("territorios_liberados", set()) if t == inicial
        }
        estado["territorios_liberados"] = {inicial}


def missoes_do_territorio(territorio):
    return [m for m in MISSOES if m["territorio"] == territorio]


def missao_disponivel(estado, missao):
    return (
        missao["id"] not in estado["concluidas"]
        and missao["territorio"] in estado["territorios_liberados"]
        and estado["status"] == "EM_ANDAMENTO"
    )


def registrar_resultado_missao(estado, missao, acertou, detalhe=None):
    """Registra resultado de quiz ou minigame. Retorna bool indicando se registrou."""
    if missao["id"] in estado["concluidas"] or estado["status"] != "EM_ANDAMENTO":
        return False

    delta = config.PONTOS_ACERTO if acertou else config.PONTOS_ERRO
    estado["pontos"] += delta
    territorio = missao["territorio"]
    estado["pontos_por_territorio"][territorio] = estado["pontos_por_territorio"].get(territorio, 0) + delta
    estado["concluidas"].add(missao["id"])
    estado["historico"].append(
        {
            "id": missao["id"],
            "territorio": territorio,
            "titulo": missao.get("titulo", ""),
            "tipo": missao.get("tipo", "QUIZ"),
            "acertou": bool(acertou),
            "delta": delta,
            "detalhe": detalhe,
        }
    )

    atualizar_desbloqueios(estado)
    verificar_fim_de_jogo(estado)
    return True


def registrar_resposta(estado, missao, indice_escolhido):
    """Compatibilidade: registra resposta de quiz por índice."""
    acertou = indice_escolhido == missao.get("correta")
    registrado = registrar_resultado_missao(estado, missao, acertou, detalhe={"indice": indice_escolhido})
    return acertou if registrado else False


def verificar_fim_de_jogo(estado):
    if estado["status"] in ("VITORIA", "DERROTA"):
        return estado["status"]

    if estado["pontos"] >= config.META_PONTOS_VITORIA:
        estado["status"] = "VITORIA"
        salvar_resultado_partida(estado)
        return "VITORIA"

    if len(estado["concluidas"]) >= config.TOTAL_MISSOES:
        estado["status"] = "DERROTA"
        salvar_resultado_partida(estado)
        return "DERROTA"

    disponiveis_liberadas = [
        m
        for m in MISSOES
        if m["territorio"] in estado["territorios_liberados"] and m["id"] not in estado["concluidas"]
    ]
    if estado["territorio_inicial"] is not None and not disponiveis_liberadas:
        estado["status"] = "DERROTA"
        salvar_resultado_partida(estado)
        return "DERROTA"

    return "EM_ANDAMENTO"


def ler_recorde(caminho_arquivo=None):
    caminho = caminho_arquivo or config.CAMINHO_RECORDE
    try:
        conteudo = caminho.read_text(encoding="utf-8").strip()
        return int(conteudo) if conteudo else 0
    except (FileNotFoundError, ValueError, OSError):
        return 0


def salvar_resultado_partida(estado, caminho_recorde=None, caminho_ranking=None):
    caminho_recorde = caminho_recorde or config.CAMINHO_RECORDE
    caminho_ranking = caminho_ranking or config.CAMINHO_RANKING
    pts = estado["pontos"]
    recorde_atual = ler_recorde(caminho_recorde)
    try:
        if pts > recorde_atual:
            caminho_recorde.write_text(str(pts), encoding="utf-8")
    except OSError:
        pass

    try:
        data_str = datetime.now().strftime("%d/%m/%Y %H:%M")
        linha = f"{data_str} | Status: {estado['status']} | Pontos: {pts} ({percentual_nacional(estado):.1f}%)\n"
        with open(caminho_ranking, "a", encoding="utf-8") as arq:
            arq.write(linha)
    except OSError:
        pass