import pygame

from src import config

_CACHE_IMAGENS = {}
_CACHE_ICONES = {}
_CACHE_SONS = {}


def carregar_fonte(caminho, tamanho, bold=False):
    """Carrega fonte Pixeloid com fallback para SysFont."""
    try:
        if caminho and caminho.exists():
            return pygame.font.Font(str(caminho), tamanho)
    except Exception:
        pass
    nome = "consolas" if not bold else "consolas"
    return pygame.font.SysFont(nome, tamanho, bold=bold)


def carregar_imagem(caminho, escala=None):
    """Carrega imagem com cache e escala nearest-neighbor opcional."""
    if caminho is None:
        return None
    chave = (str(caminho), escala)
    if chave in _CACHE_IMAGENS:
        return _CACHE_IMAGENS[chave]
    try:
        img = pygame.image.load(str(caminho)).convert_alpha()
        if escala:
            img = pygame.transform.scale(img, escala)
        _CACHE_IMAGENS[chave] = img
        return img
    except Exception:
        return None


def obter_icone(tipo, tamanho=(48, 48)):
    """Retorna ícone/sprite por tipo lógico usado nos minigames."""
    chave = (tipo, tamanho)
    if chave in _CACHE_ICONES:
        return _CACHE_ICONES[chave]

    mapping = {
        "certo": config.CAMINHO_IMG_CERTO,
        "errado": config.CAMINHO_IMG_ERRADO,
        "lupa": config.CAMINHO_IMG_LUPA,
        "mao_ia": config.DIR_IMAGENS / "mao_ia.png",
        "robo_ia": config.DIR_IMAGENS / "robo_ia.png",
        "pessoa_real": config.DIR_IMAGENS / "pessoa_real.png",
        "placa_real": config.DIR_IMAGENS / "placa_real.png",
        "placa_ia": config.DIR_IMAGENS / "PLACA_IA.png",
    }
    caminho = mapping.get(tipo)
    img = carregar_imagem(caminho, tamanho)
    if img is None:
        # fallback simples
        surf = pygame.Surface(tamanho, pygame.SRCALPHA)
        cor = config.COR_BLOQUEADO
        if "ia" in tipo or "robo" in tipo or tipo == "sombra":
            cor = config.COR_TOPO_LARANJA
        if "real" in tipo or "pessoa" in tipo:
            cor = config.COR_TOPO_VERDE
        pygame.draw.rect(surf, cor, surf.get_rect(), border_radius=6)
        pygame.draw.rect(surf, config.COR_BORDA, surf.get_rect(), 2, border_radius=6)
        img = surf
    _CACHE_ICONES[chave] = img
    return img


def carregar_som(caminho):
    chave = str(caminho)
    if chave in _CACHE_SONS:
        return _CACHE_SONS[chave]
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        som = pygame.mixer.Sound(str(caminho))
        _CACHE_SONS[chave] = som
        return som
    except Exception:
        _CACHE_SONS[chave] = None
        return None


def tocar_som(tipo):
    caminhos = {
        "click": config.CAMINHO_SOM_CLICK,
        "acerto": config.CAMINHO_SOM_ACERTO,
        "erro": config.CAMINHO_SOM_ERRO,
    }
    caminho = caminhos.get(tipo)
    if not caminho:
        return
    som = carregar_som(caminho)
    if som:
        try:
            som.play()
        except Exception:
            pass


def carregar_sprite_jogador(largura=96, altura=96):
    """Carrega assets/imagens/jogador.png e redimensiona preservando pixel art."""
    img = carregar_imagem(config.CAMINHO_JOGADOR, (largura, altura))
    if img:
        return img
    surf = pygame.Surface((largura, altura), pygame.SRCALPHA)
    pygame.draw.rect(surf, (120, 72, 52), (20, 10, 56, 40))
    pygame.draw.rect(surf, (30, 30, 35), (16, 50, 64, 42))
    return surf


def desenhar_fundo_quadriculado(tela):
    tela.fill(config.COR_FUNDO_GRADE)
    largura, altura = tela.get_size()
    passo = 24
    for x in range(0, largura, passo):
        pygame.draw.line(tela, config.COR_LINHA_GRADE, (x, 0), (x, altura), 1)
    for y in range(0, altura, passo):
        pygame.draw.line(tela, config.COR_LINHA_GRADE, (0, y), (largura, y), 1)


def desenhar_janela_pixel(tela, rect, titulo="", cor_barra=config.COR_TOPO_VERDE, fonte_titulo=None):
    sombra = pygame.Rect(rect.x + 4, rect.y + 4, rect.width, rect.height)
    pygame.draw.rect(tela, (185, 196, 212), sombra)
    pygame.draw.rect(tela, config.COR_JANELA, rect)

    barra_h = 28
    barra_rect = pygame.Rect(rect.x, rect.y, rect.width, barra_h)
    pygame.draw.rect(tela, cor_barra, barra_rect)

    pygame.draw.rect(tela, config.COR_BORDA, rect, 3)
    pygame.draw.line(tela, config.COR_BORDA, (rect.x, rect.y + barra_h), (rect.right, rect.y + barra_h), 3)

    for i in range(3):
        bx = rect.right - 22 * (3 - i)
        by = rect.y + 6
        pygame.draw.rect(tela, config.COR_JANELA, (bx, by, 16, 16))
        pygame.draw.rect(tela, config.COR_BORDA, (bx, by, 16, 16), 2)

    if titulo and fonte_titulo:
        txt = fonte_titulo.render(titulo, True, config.COR_BORDA)
        tela.blit(txt, (rect.x + 10, rect.y + 5))


def desenhar_botao_pixel(tela, rect, texto, fonte, ativo=True, selecionado=False, mouse_pos=(0, 0), cor_override=None):
    hover = ativo and rect.collidepoint(mouse_pos)
    if cor_override is not None:
        cor = cor_override
    elif not ativo:
        cor = config.COR_BLOQUEADO
    elif selecionado:
        cor = config.COR_BOTAO_SEL
    elif hover:
        cor = config.COR_BOTAO_HOVER
    else:
        cor = config.COR_BOTAO

    pygame.draw.rect(tela, cor, rect)
    pygame.draw.rect(tela, config.COR_BORDA, rect, 3)
    interno = rect.inflate(-8, -8)
    pygame.draw.rect(tela, config.COR_BORDA, interno, 1)

    desenhar_texto_quebrado(tela, texto, fonte, config.COR_TEXTO, interno, centralizar=True)


def _cortar_texto_para_largura(texto, fonte, largura_max):
    if fonte.size(texto)[0] <= largura_max:
        return texto
    ellipsis = "..."
    base = texto
    while base and fonte.size(base + ellipsis)[0] > largura_max:
        base = base[:-1]
    return (base.rstrip() + ellipsis) if base else ellipsis


def desenhar_texto_quebrado(tela, texto, fonte, cor, rect, centralizar=False, max_linhas=None):
    palavras = str(texto).split(" ")
    linhas = []
    linha_atual = ""
    largura_util = max(10, rect.width - 10)

    for palavra in palavras:
        teste = f"{linha_atual} {palavra}".strip()
        if fonte.size(teste)[0] <= largura_util:
            linha_atual = teste
        else:
            if linha_atual:
                linhas.append(linha_atual)
            # palavra longa: corta
            while fonte.size(palavra)[0] > largura_util and len(palavra) > 1:
                corte = len(palavra) - 1
                while corte > 1 and fonte.size(palavra[:corte] + "-")[0] > largura_util:
                    corte -= 1
                linhas.append(palavra[:corte] + "-")
                palavra = palavra[corte:]
            linha_atual = palavra
    if linha_atual:
        linhas.append(linha_atual)

    altura_linha = fonte.get_linesize()
    max_por_altura = max(1, (rect.height - 4) // max(1, altura_linha))
    limite = max_por_altura if max_linhas is None else min(max_linhas, max_por_altura)
    if len(linhas) > limite:
        linhas = linhas[:limite]
        linhas[-1] = _cortar_texto_para_largura(linhas[-1], fonte, largura_util)

    total_h = len(linhas) * altura_linha
    y_inicio = rect.y + (rect.height - total_h) // 2 if centralizar else rect.y + 4

    for i, linha in enumerate(linhas):
        surf = fonte.render(linha, True, cor)
        x = rect.x + (rect.width - surf.get_width()) // 2 if centralizar else rect.x + 6
        # clip vertical/horizontal simples
        if y_inicio + i * altura_linha + altura_linha <= rect.y or y_inicio + i * altura_linha >= rect.bottom:
            continue
        tela.blit(surf, (x, y_inicio + i * altura_linha))


def ponto_no_poligono(ponto, poligono):
    """Ray casting para hit-test em polígono."""
    x, y = ponto
    dentro = False
    n = len(poligono)
    if n < 3:
        return False
    j = n - 1
    for i in range(n):
        xi, yi = poligono[i]
        xj, yj = poligono[j]
        intersecta = ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-9) + xi)
        if intersecta:
            dentro = not dentro
        j = i
    return dentro


def desenhar_hint_esc(tela, fonte, texto="ESC: menu"):
    margem = 10
    surf = fonte.render(texto, True, config.COR_TEXTO)
    rect = surf.get_rect()
    bg = pygame.Rect(tela.get_width() - rect.width - margem * 2 - 8, tela.get_height() - rect.height - margem * 2, rect.width + margem, rect.height + 6)
    pygame.draw.rect(tela, config.COR_JANELA, bg)
    pygame.draw.rect(tela, config.COR_BORDA, bg, 2)
    tela.blit(surf, (bg.x + 5, bg.y + 3))


def desenhar_overlay_modal(tela, titulo, linhas, fonte_titulo, fonte_texto, rect=None):
    overlay = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
    overlay.fill((20, 20, 20, 120))
    tela.blit(overlay, (0, 0))
    rect = rect or pygame.Rect(140, 120, 680, 400)
    desenhar_janela_pixel(tela, rect, titulo, config.COR_TOPO_VERDE, fonte_titulo)
    y = rect.y + 46
    for linha in linhas:
        if not linha:
            y += 10
            continue
        h = 56 if len(linha) > 70 else 34
        area = pygame.Rect(rect.x + 24, y, rect.width - 48, h)
        desenhar_texto_quebrado(tela, linha, fonte_texto, config.COR_TEXTO, area)
        y += h - 6
    return rect


def desenhar_mapa_brasil(tela, estado, fonte_titulo, fonte_pequena, mouse_pos):
    """Desenha mapa estilizado do Brasil com 5 territórios clicáveis."""
    # fundo do painel do mapa
    pygame.draw.rect(tela, (214, 231, 214), pygame.Rect(40, 130, 555, 460))
    # contorno geral
    contorno = config.MAPA_BRASIL_CONTORNO
    pygame.draw.polygon(tela, (196, 220, 196), contorno)
    pygame.draw.polygon(tela, config.COR_BORDA, contorno, 3)

    hover_nome = None
    for nome, info in config.DISTRIBUICAO_TERRITORIOS.items():
        pol = info["poligono"]
        if ponto_no_poligono(mouse_pos, pol):
            hover_nome = nome

    for nome, info in config.DISTRIBUICAO_TERRITORIOS.items():
        pol = info["poligono"]
        liberado = nome in estado["territorios_liberados"]
        selecionado = nome == estado.get("territorio_atual")
        hover = nome == hover_nome
        base_cor = info["cor"] if liberado else config.COR_BLOQUEADO
        if hover and liberado and not selecionado:
            base_cor = tuple(min(255, c + 20) for c in base_cor)
        pygame.draw.polygon(tela, base_cor, pol)
        borda_cor = config.COR_TOPO_LARANJA if selecionado else config.COR_BORDA
        borda_w = 5 if selecionado else 3
        pygame.draw.polygon(tela, borda_cor, pol, borda_w)

        lx, ly = info["label_pos"]
        feitas = sum(1 for m_id in [] )  # preenchido pelo chamador via texto
        # rótulo
        label = nome.upper()
        pct = 0
        try:
            from src import funcoes
            pct = funcoes.percentual_territorio(estado, nome)
            feitas = sum(1 for m in funcoes.missoes_do_territorio(nome) if m["id"] in estado["concluidas"])
        except Exception:
            pass
        linha2 = f"{feitas}/{info['qtd']} missões" if liberado else "BLOQUEADO"
        linha3 = f"Apoio: {pct:.0f}%" if liberado else f"Req: {int(config.LIMIAR_DESBLOQUEIO_PCT*100)}% inicial"

        txt1 = fonte_pequena.render(label, True, config.COR_BORDA)
        txt2 = fonte_pequena.render(linha2, True, config.COR_TEXTO)
        txt3 = fonte_pequena.render(linha3, True, config.COR_TEXTO)
        w = max(txt1.get_width(), txt2.get_width(), txt3.get_width()) + 10
        h = txt1.get_height() + txt2.get_height() + txt3.get_height() + 10
        bg = pygame.Rect(lx - w // 2, ly - h // 2, w, h)
        bg_s = pygame.Surface((bg.width, bg.height), pygame.SRCALPHA)
        bg_s.fill((247, 233, 212, 220))
        tela.blit(bg_s, bg.topleft)
        pygame.draw.rect(tela, config.COR_BORDA, bg, 2)
        ty = bg.y + 4
        for s in (txt1, txt2, txt3):
            tela.blit(s, (bg.x + (bg.width - s.get_width()) // 2, ty))
            ty += s.get_height() + 1


def obter_territorio_no_ponto(pos):
    for nome, info in config.DISTRIBUICAO_TERRITORIOS.items():
        if ponto_no_poligono(pos, info["poligono"]):
            return nome
    return None


def limpar_caches():
    _CACHE_IMAGENS.clear()
    _CACHE_ICONES.clear()
    _CACHE_SONS.clear()