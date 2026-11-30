import pygame

from src import config, funcoes, minigames, sprites


INSTRUCOES_MINIGAMES = {
    "captcha": {
        "titulo": "Captcha Anti-Bot",
        "linhas": [
            "Objetivo: identificar quais cartões têm sinais suspeitos de IA/bot.",
            "Como jogar: clique nos cartões suspeitos na grade 3x3 antes do tempo acabar.",
            "Atenção: clicar em cartão legítimo conta como erro. Muitos erros fazem você falhar.",
        ],
    },
    "fato_fake": {
        "titulo": "Fato ou Fake",
        "linhas": [
            "Objetivo: avaliar rapidamente se conteúdos de campanha são confiáveis ou suspeitos.",
            "Como jogar: para cada card, clique em CONFIÁVEL ou SUSPEITO (ou use A/← e B/→).",
            "Atenção: você tem tempo limitado e um máximo de erros. Leia os sinais com cuidado.",
        ],
    },
    "moderacao": {
        "titulo": "Moderação de Live",
        "linhas": [
            "Objetivo: manter a live saudável durante o debate.",
            "Como jogar: aprove perguntas reais e bloqueie spam/desinformação.",
            "Controles: botões na tela ou teclas A/← (aprovar) e B/→ (bloquear).",
        ],
    },
}


class GerenciadorJogo:
    def __init__(self):
        self.fonte_titulo = sprites.carregar_fonte(config.CAMINHO_FONTE_BOLD, 22, bold=True)
        self.fonte_grande = sprites.carregar_fonte(config.CAMINHO_FONTE_BOLD, 30, bold=True)
        self.fonte_texto = sprites.carregar_fonte(config.CAMINHO_FONTE_REGULAR, 16)
        self.fonte_pequena = sprites.carregar_fonte(config.CAMINHO_FONTE_REGULAR, 14)

        self.sprite_jogador_grande = sprites.carregar_sprite_jogador(112, 112)
        self.sprite_jogador_mapa = sprites.carregar_sprite_jogador(76, 76)

        self.tela_atual = "MENU"
        self.tela_retorno = "MENU"
        self.partida_iniciada = False
        self.mostrar_tutorial_mapa = True

        self.estado = funcoes.criar_estado_inicial()
        self.missao_ativa = None
        self.opcao_selecionada = None
        self.feedback_atual = None
        self.minigame_ativo = None
        self.minigame_iniciado = False
        self.scroll_missoes = 0

    @property
    def fontes(self):
        return (self.fonte_texto, self.fonte_pequena, self.fonte_titulo)

    def iniciar_nova_partida(self):
        self.estado = funcoes.criar_estado_inicial()
        self.missao_ativa = None
        self.opcao_selecionada = None
        self.feedback_atual = None
        self.minigame_ativo = None
        self.minigame_iniciado = False
        self.scroll_missoes = 0
        self.partida_iniciada = True
        self.mostrar_tutorial_mapa = True
        self.tela_atual = "MAPA"

    def abrir_menu(self):
        if self.tela_atual != "MENU":
            self.tela_retorno = self.tela_atual
            self.tela_atual = "MENU"

    def continuar_partida(self):
        if self.partida_iniciada:
            self.tela_atual = self.tela_retorno if self.tela_retorno in ("MAPA", "MISSAO", "FIM") else "MAPA"

    def processar_evento(self, evento):
        if evento.type == pygame.QUIT:
            return False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                return self._esc()
            if evento.key == pygame.K_RETURN:
                self._enter()
                return True

        if evento.type == pygame.MOUSEWHEEL and self.tela_atual == "MAPA":
            self.scroll_missoes = max(0, self.scroll_missoes - evento.y)

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            self._clique(evento.pos)

        # Encaminha eventos ao minigame ativo apenas quando já iniciado e sem feedback.
        if (
            self.tela_atual == "MISSAO"
            and self.minigame_ativo
            and self.minigame_iniciado
            and self.feedback_atual is None
            and evento.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEMOTION, pygame.KEYDOWN)
        ):
            if evento.type == pygame.KEYDOWN and evento.key in (pygame.K_ESCAPE, pygame.K_RETURN):
                return True
            res = self.minigame_ativo.tratar_evento(evento)
            self._resolver_minigame(res)

        return True

    def atualizar(self, dt):
        if (
            self.tela_atual == "MISSAO"
            and self.minigame_ativo
            and self.minigame_iniciado
            and self.feedback_atual is None
        ):
            res = self.minigame_ativo.atualizar(dt)
            self._resolver_minigame(res)

    def _esc(self):
        if self.tela_atual == "MENU":
            if self.partida_iniciada:
                self.continuar_partida()
            return True
        if self.tela_atual == "COMO_JOGAR":
            self.tela_atual = "MENU"
            return True
        # Qualquer outra parte do jogo: abre menu
        self.abrir_menu()
        return True

    def _enter(self):
        if self.tela_atual == "MENU":
            if not self.partida_iniciada:
                self.iniciar_nova_partida()
            else:
                self.continuar_partida()
            return
        if self.tela_atual == "COMO_JOGAR":
            self.tela_atual = "MENU"
            return
        if self.tela_atual == "FIM":
            self.iniciar_nova_partida()
            return
        if self.tela_atual == "MISSAO":
            if self.feedback_atual is not None:
                self._avancar_pos_feedback()
            elif self.missao_ativa and self.missao_ativa.get("tipo") == "QUIZ" and self.opcao_selecionada is not None:
                self._confirmar_quiz()
            elif self.missao_ativa and self.missao_ativa.get("tipo") == "MINIGAME" and not self.minigame_iniciado:
                self.minigame_iniciado = True
                sprites.tocar_som("click")

    def _clique(self, pos):
        if self.tela_atual == "MENU":
            self._clique_menu(pos)
        elif self.tela_atual == "COMO_JOGAR":
            if pygame.Rect(350, 540, 260, 50).collidepoint(pos):
                sprites.tocar_som("click")
                self.tela_atual = "MENU"
        elif self.tela_atual == "MAPA":
            self._clique_mapa(pos)
        elif self.tela_atual == "MISSAO":
            self._clique_missao(pos)
        elif self.tela_atual == "FIM":
            self._clique_fim(pos)

    def _rects_menu(self):
        base_y = 310
        btns = []
        if not self.partida_iniciada:
            itens = [("INICIAR CAMPANHA", "iniciar"), ("COMO JOGAR", "como_jogar"), ("SAIR", "sair")]
        else:
            itens = [
                ("CONTINUAR", "continuar"),
                ("REINICIAR PARTIDA", "reiniciar"),
                ("COMO JOGAR", "como_jogar"),
                ("SAIR", "sair"),
            ]
        for i, (label, acao) in enumerate(itens):
            btns.append((pygame.Rect(330, base_y + i * 62, 300, 50), label, acao))
        return btns

    def _clique_menu(self, pos):
        for rect, _, acao in self._rects_menu():
            if rect.collidepoint(pos):
                sprites.tocar_som("click")
                if acao == "iniciar":
                    self.iniciar_nova_partida()
                elif acao == "continuar":
                    self.continuar_partida()
                elif acao == "reiniciar":
                    self.iniciar_nova_partida()
                elif acao == "como_jogar":
                    self.tela_atual = "COMO_JOGAR"
                elif acao == "sair":
                    pygame.event.post(pygame.event.Event(pygame.QUIT))
                return

    def _clique_mapa(self, pos):
        # tutorial banner button
        if self.mostrar_tutorial_mapa and self.estado["territorio_inicial"] is None and self.estado["territorio_atual"] is None:
            banner = pygame.Rect(35, 510, 555, 95)
            btn_entendi = pygame.Rect(banner.right - 155, banner.y + 28, 140, 36)
            if btn_entendi.collidepoint(pos):
                self.mostrar_tutorial_mapa = False
                sprites.tocar_som("click")
                return

        nome = sprites.obter_territorio_no_ponto(pos)
        if nome:
            if funcoes.selecionar_territorio(self.estado, nome):
                sprites.tocar_som("click")
                self.scroll_missoes = 0
            return

        t_atual = self.estado["territorio_atual"]
        if t_atual:
            missoes = funcoes.missoes_do_territorio(t_atual)
            visiveis = missoes[self.scroll_missoes : self.scroll_missoes + 5]
            for idx, m in enumerate(visiveis):
                btn_m = pygame.Rect(635, 200 + idx * 62, 285, 50)
                if btn_m.collidepoint(pos) and funcoes.missao_disponivel(self.estado, m):
                    sprites.tocar_som("click")
                    self._abrir_missao(m)
                    return
            max_scroll = max(0, len(missoes) - 5)
            if pygame.Rect(900, 165, 28, 28).collidepoint(pos):
                self.scroll_missoes = max(0, self.scroll_missoes - 1)
            if pygame.Rect(900, 540, 28, 28).collidepoint(pos):
                self.scroll_missoes = min(max_scroll, self.scroll_missoes + 1)

    def _clique_missao(self, pos):
        if self.feedback_atual is not None:
            if pygame.Rect(680, 545, 200, 45).collidepoint(pos):
                sprites.tocar_som("click")
                self._avancar_pos_feedback()
            return

        if not self.missao_ativa:
            return

        if self.missao_ativa.get("tipo") == "MINIGAME" and not self.minigame_iniciado:
            if pygame.Rect(350, 545, 260, 45).collidepoint(pos):
                sprites.tocar_som("click")
                self.minigame_iniciado = True
            return

        if self.missao_ativa.get("tipo") == "QUIZ":
            for i in range(len(self.missao_ativa.get("opcoes", []))):
                if pygame.Rect(80, 260 + i * 78, 800, 66).collidepoint(pos):
                    self.opcao_selecionada = i
                    sprites.tocar_som("click")
                    return
            if pygame.Rect(350, 545, 260, 45).collidepoint(pos) and self.opcao_selecionada is not None:
                sprites.tocar_som("click")
                self._confirmar_quiz()

    def _clique_fim(self, pos):
        if pygame.Rect(350, 500, 260, 50).collidepoint(pos):
            sprites.tocar_som("click")
            self.iniciar_nova_partida()

    def _abrir_missao(self, missao):
        self.missao_ativa = missao
        self.opcao_selecionada = None
        self.feedback_atual = None
        self.minigame_ativo = None
        self.minigame_iniciado = False
        if missao.get("tipo") == "MINIGAME":
            self.minigame_ativo = minigames.criar_minigame(missao)
            if self.minigame_ativo is None:
                funcoes.registrar_resultado_missao(self.estado, missao, False, detalhe={"erro": "minigame_indisponivel"})
                self.feedback_atual = (False, missao.get("feedback_falha", "Minigame indisponível."))
        self.tela_atual = "MISSAO"

    def _confirmar_quiz(self):
        if not self.missao_ativa or self.missao_ativa.get("tipo") != "QUIZ":
            return
        acertou = funcoes.registrar_resposta(self.estado, self.missao_ativa, self.opcao_selecionada)
        sprites.tocar_som("acerto" if acertou else "erro")
        self.feedback_atual = (acertou, self.missao_ativa.get("feedback", ""))

    def _resolver_minigame(self, resultado):
        if not resultado or not self.missao_ativa or self.feedback_atual is not None:
            return
        acertou = resultado == "acertou"
        registrado = funcoes.registrar_resultado_missao(
            self.estado, self.missao_ativa, acertou, detalhe={"minigame": self.missao_ativa.get("minigame_id")}
        )
        if not registrado:
            return
        sprites.tocar_som("acerto" if acertou else "erro")
        texto = self.missao_ativa.get("feedback_sucesso" if acertou else "feedback_falha", "")
        self.feedback_atual = (acertou, texto)

    def _avancar_pos_feedback(self):
        self.missao_ativa = None
        self.opcao_selecionada = None
        self.feedback_atual = None
        self.minigame_ativo = None
        self.minigame_iniciado = False
        self.tela_atual = "FIM" if self.estado["status"] in ("VITORIA", "DERROTA") else "MAPA"

    # -------------------- Desenho --------------------
    def desenhar(self, tela):
        sprites.desenhar_fundo_quadriculado(tela)
        mouse_pos = pygame.mouse.get_pos()

        if self.tela_atual == "MENU":
            self._desenhar_menu(tela, mouse_pos)
        elif self.tela_atual == "COMO_JOGAR":
            self._desenhar_como_jogar(tela, mouse_pos)
        elif self.tela_atual == "MAPA":
            self._desenhar_mapa(tela, mouse_pos)
        elif self.tela_atual == "MISSAO":
            self._desenhar_missao(tela, mouse_pos)
        elif self.tela_atual == "FIM":
            self._desenhar_fim(tela, mouse_pos)

        if self.tela_atual != "MENU":
            sprites.desenhar_hint_esc(tela, self.fonte_pequena, "ESC: menu")
        elif self.partida_iniciada:
            sprites.desenhar_hint_esc(tela, self.fonte_pequena, "ESC: continuar")

    def _desenhar_hud_superior(self, tela):
        hud = pygame.Rect(20, 12, 920, 78)
        sprites.desenhar_janela_pixel(tela, hud, "PAINEL DE CAMPANHA - BRASIL", config.COR_TOPO_VERDE, self.fonte_pequena)
        pts = self.estado["pontos"]
        pct = funcoes.percentual_nacional(self.estado)
        concl = len(self.estado["concluidas"])
        meta = config.META_PONTOS_VITORIA
        linha1 = f"Apoio: {pts} pts ({pct:.1f}%)  |  Meta: {int(config.META_NACIONAL_PCT*100)}% = {meta} pts"
        linha2 = f"Missões: {concl}/{config.TOTAL_MISSOES}  |  Território: {self.estado['territorio_atual'] or '—'}"
        tela.blit(self.fonte_pequena.render(linha1, True, config.COR_TEXTO), (35, 44))
        tela.blit(self.fonte_pequena.render(linha2, True, config.COR_TEXTO), (35, 62))

        barra_bg = pygame.Rect(680, 46, 240, 24)
        pygame.draw.rect(tela, config.COR_JANELA_ESCURA, barra_bg)
        pygame.draw.rect(tela, config.COR_BORDA, barra_bg, 2)
        preenchimento = max(0, min(1.0, pts / float(config.META_PONTOS_VITORIA)))
        if preenchimento > 0:
            pygame.draw.rect(tela, config.COR_TOPO_LARANJA, (683, 49, int(234 * preenchimento), 18))

    def _desenhar_menu(self, tela, mouse_pos):
        janela = pygame.Rect(140, 60, 680, 520)
        sprites.desenhar_janela_pixel(tela, janela, "MENU PRINCIPAL", config.COR_TOPO_LARANJA, self.fonte_titulo)
        tela.blit(self.sprite_jogador_grande, (config.LARGURA_TELA // 2 - 56, 108))
        titulo = self.fonte_grande.render("CORRIDA PELA PRESIDÊNCIA", True, config.COR_TEXTO)
        tela.blit(titulo, (config.LARGURA_TELA // 2 - titulo.get_width() // 2, 228))
        subt = self.fonte_pequena.render("IA no cotidiano e uso responsável", True, config.COR_BORDA)
        tela.blit(subt, (config.LARGURA_TELA // 2 - subt.get_width() // 2, 262))
        if self.partida_iniciada:
            status = f"Campanha em andamento: {self.estado['pontos']} pts | {len(self.estado['concluidas'])}/{config.TOTAL_MISSOES} missões"
            st = self.fonte_pequena.render(status, True, config.COR_TEXTO)
            tela.blit(st, (config.LARGURA_TELA // 2 - st.get_width() // 2, 286))

        for rect, label, _ in self._rects_menu():
            sprites.desenhar_botao_pixel(tela, rect, label, self.fonte_texto, mouse_pos=mouse_pos)

    def _desenhar_como_jogar(self, tela, mouse_pos):
        janela = pygame.Rect(80, 50, 800, 540)
        sprites.desenhar_janela_pixel(tela, janela, "COMO JOGAR", config.COR_TOPO_VERDE, self.fonte_titulo)
        linhas = [
            "Objetivo: conquiste apoio popular e vença a eleição tomando decisões responsáveis sobre IA.",
            f"Territórios: {', '.join(config.TERRITORIOS)}. São 25 missões no total (5 por território).",
            "Escolha um território inicial. Ao atingir 40% do apoio máximo dele, os demais são liberados.",
            "Pontuação: acerto/sucesso +20 pontos; erro/falha -10 pontos. Missões não se repetem.",
            f"Vitória: atingir 55% do apoio nacional ({config.META_PONTOS_VITORIA} de {config.PONTOS_MAX_NACIONAL} pontos).",
            "Derrota: concluir as 25 missões sem atingir a meta.",
            "Controles: mouse para selecionar/clicar, Enter para confirmar/avançar, ESC para menu.",
            "Minigames: Captcha Anti-Bot, Fato ou Fake e Moderação de Live.",
        ]
        y = 110
        for linha in linhas:
            h = 52 if len(linha) > 75 else 38
            sprites.desenhar_texto_quebrado(tela, f"• {linha}", self.fonte_texto, config.COR_TEXTO, pygame.Rect(110, y, 740, h))
            y += h + 2
        sprites.desenhar_botao_pixel(tela, pygame.Rect(350, 540, 260, 50), "VOLTAR", self.fonte_texto, mouse_pos=mouse_pos)

    def _desenhar_mapa(self, tela, mouse_pos):
        self._desenhar_hud_superior(tela)

        win_mapa = pygame.Rect(20, 100, 585, 520)
        sprites.desenhar_janela_pixel(tela, win_mapa, "MAPA DO BRASIL - TERRITÓRIOS", config.COR_TOPO_VERDE, self.fonte_pequena)
        sprites.desenhar_mapa_brasil(tela, self.estado, self.fonte_titulo, self.fonte_pequena, mouse_pos)

        # tutorial primeira vez
        if self.mostrar_tutorial_mapa and self.estado["territorio_inicial"] is None and self.estado["territorio_atual"] is None:
            banner = pygame.Rect(35, 510, 555, 95)
            pygame.draw.rect(tela, config.COR_JANELA, banner)
            pygame.draw.rect(tela, config.COR_TOPO_LARANJA, banner, 3)
            sprites.desenhar_texto_quebrado(
                tela,
                "Escolha um território para começar sua campanha. Depois de atingir 40% de apoio nele, os demais serão liberados.",
                self.fonte_pequena,
                config.COR_TEXTO,
                pygame.Rect(banner.x + 12, banner.y + 8, banner.width - 180, 78),
            )
            sprites.desenhar_botao_pixel(tela, pygame.Rect(banner.right - 155, banner.y + 28, 140, 36), "ENTENDI", self.fonte_pequena, mouse_pos=mouse_pos)

        # painel direito missões
        win_dir = pygame.Rect(620, 100, 320, 520)
        t_atual = self.estado["territorio_atual"]
        titulo_dir = f"MISSÕES: {t_atual.upper()}" if t_atual else "MISSÕES"
        sprites.desenhar_janela_pixel(tela, win_dir, titulo_dir, config.COR_TOPO_LARANJA, self.fonte_pequena)

        if t_atual:
            missoes = funcoes.missoes_do_territorio(t_atual)
            max_scroll = max(0, len(missoes) - 5)
            self.scroll_missoes = min(self.scroll_missoes, max_scroll)
            visiveis = missoes[self.scroll_missoes : self.scroll_missoes + 5]
            for idx, m in enumerate(visiveis):
                btn_m = pygame.Rect(635, 200 + idx * 62, 270, 50)
                ja_feita = m["id"] in self.estado["concluidas"]
                tipo = "MG" if m.get("tipo") == "MINIGAME" else "QZ"
                prefixo = "[OK]" if ja_feita else f"[{tipo}]"
                label = f"{prefixo} {m['titulo']}"
                sprites.desenhar_botao_pixel(tela, btn_m, label, self.fonte_pequena, ativo=not ja_feita, mouse_pos=mouse_pos)
            if max_scroll > 0:
                sprites.desenhar_botao_pixel(tela, pygame.Rect(910, 165, 24, 24), "^", self.fonte_pequena, ativo=self.scroll_missoes > 0, mouse_pos=mouse_pos)
                sprites.desenhar_botao_pixel(tela, pygame.Rect(910, 540, 24, 24), "v", self.fonte_pequena, ativo=self.scroll_missoes < max_scroll, mouse_pos=mouse_pos)
            info_t = self.fonte_pequena.render(f"Concluídas: {sum(1 for m in missoes if m['id'] in self.estado['concluidas'])}/{len(missoes)}", True, config.COR_TEXTO)
            tela.blit(info_t, (635, 175))
        else:
            sprites.desenhar_texto_quebrado(
                tela,
                "Clique em um território no mapa para iniciar sua campanha. Depois selecione uma missão aqui.",
                self.fonte_texto,
                config.COR_TEXTO,
                pygame.Rect(640, 210, 280, 120),
                centralizar=True,
            )

    def _desenhar_missao(self, tela, mouse_pos):
        self._desenhar_hud_superior(tela)
        m = self.missao_ativa
        if not m:
            return

        win_m = pygame.Rect(40, 100, 880, 510)
        titulo_barra = f"[{m['territorio'].upper()}] {m.get('tipo','QUIZ')} - {m['titulo']}"
        sprites.desenhar_janela_pixel(tela, win_m, titulo_barra, config.COR_TOPO_LARANJA, self.fonte_titulo)

        box_ctx = pygame.Rect(65, 142, 830, 72)
        pygame.draw.rect(tela, config.COR_JANELA_ESCURA, box_ctx)
        pygame.draw.rect(tela, config.COR_BORDA, box_ctx, 2)
        sprites.desenhar_texto_quebrado(tela, m.get("contexto", ""), self.fonte_pequena, config.COR_TEXTO, box_ctx.inflate(-12, -10), max_linhas=3)

        if m.get("tipo") == "MINIGAME":
            self._desenhar_minigame(tela, mouse_pos, m)
        else:
            self._desenhar_quiz(tela, mouse_pos, m)

        if self.feedback_atual is not None:
            self._desenhar_feedback(tela, mouse_pos)

    def _desenhar_quiz(self, tela, mouse_pos, m):
        correta = m.get("correta")
        mostrar_feedback = self.feedback_atual is not None
        for i, opcao in enumerate(m.get("opcoes", [])):
            btn_op = pygame.Rect(65, 230 + i * 78, 830, 66)
            sel = self.opcao_selecionada == i
            ativo = not mostrar_feedback

            cor_override = None
            if mostrar_feedback:
                if i == correta:
                    cor_override = config.COR_BOTAO_SEL  # verde para correta
                elif sel and i != correta:
                    cor_override = (240, 170, 170)  # vermelho claro para selecionada errada
                else:
                    cor_override = config.COR_BLOQUEADO

            sprites.desenhar_botao_pixel(
                tela,
                btn_op,
                f"{chr(65+i)}) {opcao}",
                self.fonte_pequena,
                ativo=ativo,
                selecionado=sel and not mostrar_feedback,
                mouse_pos=mouse_pos,
                cor_override=cor_override,
            )
        if not mostrar_feedback:
            sprites.desenhar_botao_pixel(
                tela,
                pygame.Rect(350, 545, 260, 45),
                "CONFIRMAR (ENTER)",
                self.fonte_texto,
                ativo=self.opcao_selecionada is not None,
                mouse_pos=mouse_pos,
            )

    def _desenhar_minigame(self, tela, mouse_pos, m):
        area_minigame = pygame.Rect(65, 225, 830, 310)
        if not self.minigame_iniciado and self.feedback_atual is None:
            info = INSTRUCOES_MINIGAMES.get(m.get("minigame_id"), {"titulo": m.get("titulo", "Minigame"), "linhas": []})
            painel = pygame.Rect(95, 235, 770, 290)
            pygame.draw.rect(tela, config.COR_JANELA, painel)
            pygame.draw.rect(tela, config.COR_BORDA, painel, 3)
            titulo = self.fonte_titulo.render(info.get("titulo", "Minigame"), True, config.COR_TEXTO)
            tela.blit(titulo, (painel.x + (painel.width - titulo.get_width()) // 2, painel.y + 18))
            y = painel.y + 60
            linhas = list(info.get("linhas", []))
            # adiciona detalhe do payload
            payload = m.get("payload", {})
            if "tempo" in payload:
                linhas.append(f"Tempo limite: {int(payload['tempo'])} segundos.")
            if m.get("minigame_id") == "captcha":
                linhas.append(f"Erros permitidos antes de falhar: {int(payload.get('max_erros', 3)) - 1}.")
            if m.get("minigame_id") == "fato_fake":
                linhas.append(f"Cards para analisar: {len(payload.get('cards', []))}.")
            if m.get("minigame_id") == "moderacao":
                linhas.append(f"Máximo de erros: {int(payload.get('max_erros', 3))}.")

            altura_linha = 30
            area_texto_h = (painel.bottom - 65) - y
            max_linhas = max(1, area_texto_h // altura_linha)
            for linha in linhas[:max_linhas]:
                sprites.desenhar_texto_quebrado(tela, f"• {linha}", self.fonte_pequena, config.COR_TEXTO, pygame.Rect(painel.x + 30, y, painel.width - 60, altura_linha), max_linhas=2)
                y += altura_linha
            sprites.desenhar_botao_pixel(tela, pygame.Rect(350, 545, 260, 45), "INICIAR MINIGAME", self.fonte_texto, mouse_pos=mouse_pos)
            return

        if self.minigame_ativo and self.feedback_atual is None:
            self.minigame_ativo.definir_area(area_minigame)
            self.minigame_ativo.desenhar(tela, sprites, self.fontes, mouse_pos)

    def _desenhar_feedback(self, tela, mouse_pos):
        acertou, texto_fb = self.feedback_atual
        cor_fb = config.COR_VERDE if acertou else config.COR_VERMELHO
        delta = config.PONTOS_ACERTO if acertou else config.PONTOS_ERRO
        sinal = "+" if delta > 0 else ""
        prefixo = f"ACERTOU ({sinal}{delta} pts)! " if acertou else f"RESPOSTA INCORRETA ({delta} pts). "
        box_fb = pygame.Rect(65, 530, 595, 65)
        pygame.draw.rect(tela, cor_fb, box_fb)
        pygame.draw.rect(tela, config.COR_BORDA, box_fb, 2)
        icone = sprites.obter_icone("certo" if acertou else "errado", (38, 38))
        if icone:
            tela.blit(icone, (72, 543))
            txt_rect = pygame.Rect(118, 534, 534, 58)
        else:
            txt_rect = box_fb.inflate(-10, -8)
        sprites.desenhar_texto_quebrado(tela, prefixo + texto_fb, self.fonte_pequena, (255, 255, 255), txt_rect, max_linhas=3)
        sprites.desenhar_botao_pixel(tela, pygame.Rect(680, 545, 200, 45), "CONTINUAR (ENTER)", self.fonte_pequena, mouse_pos=mouse_pos)

    def _desenhar_fim(self, tela, mouse_pos):
        venceu = self.estado["status"] == "VITORIA"
        cor_topo = config.COR_VERDE if venceu else config.COR_VERMELHO
        titulo = "VITÓRIA NA ELEIÇÃO!" if venceu else "FIM DA CAMPANHA"
        janela = pygame.Rect(150, 90, 660, 470)
        sprites.desenhar_janela_pixel(tela, janela, titulo, cor_topo, self.fonte_titulo)
        tela.blit(self.sprite_jogador_grande, (config.LARGURA_TELA // 2 - 56, 140))
        pts = self.estado["pontos"]
        pct = funcoes.percentual_nacional(self.estado)
        msg = (
            f"Parabéns! Você alcançou {pts} pontos ({pct:.1f}% de apoio nacional) e chegou à Presidência com decisões responsáveis sobre IA."
            if venceu
            else f"A campanha encerrou com {pts} pontos ({pct:.1f}% de apoio). Eram necessários {config.META_PONTOS_VITORIA} pontos ({int(config.META_NACIONAL_PCT*100)}%) em {config.TOTAL_MISSOES} missões."
        )
        sprites.desenhar_texto_quebrado(tela, msg, self.fonte_texto, config.COR_TEXTO, pygame.Rect(190, 270, 580, 120), centralizar=True)
        resumo = f"Acertos: {sum(1 for h in self.estado['historico'] if h['acertou'])} | Erros: {sum(1 for h in self.estado['historico'] if not h['acertou'])} | Missões: {len(self.estado['concluidas'])}/{config.TOTAL_MISSOES}"
        sprites.desenhar_texto_quebrado(tela, resumo, self.fonte_pequena, config.COR_BORDA, pygame.Rect(190, 395, 580, 30), centralizar=True)
        sprites.desenhar_botao_pixel(tela, pygame.Rect(350, 500, 260, 50), "JOGAR NOVAMENTE", self.fonte_texto, mouse_pos=mouse_pos)


def executar_jogo():
    pygame.init()
    try:
        pygame.mixer.init()
    except Exception:
        pass
    tela = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))
    pygame.display.set_caption(config.TITULO_JANELA)
    relogio = pygame.time.Clock()

    jogo = GerenciadorJogo()
    rodando = True
    while rodando:
        dt = relogio.tick(config.FPS) / 1000.0
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif not jogo.processar_evento(evento):
                rodando = False
        jogo.atualizar(dt)
        jogo.desenhar(tela)
        pygame.display.flip()

    pygame.quit()