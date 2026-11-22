import pygame
from src import config, funcoes, sprites
from src.dados import DISTRIBUICAO_TERRITORIOS


class GerenciadorJogo:
    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("consolas", 20, bold=True)
        self.fonte_grande = pygame.font.SysFont("consolas", 28, bold=True)
        self.fonte_texto = pygame.font.SysFont("consolas", 16)
        self.fonte_pequena = pygame.font.SysFont("consolas", 14)

        # Carrega o sprite do jogador em dois tamanhos
        self.sprite_jogador_grande = sprites.carregar_sprite_jogador(112, 112)
        self.sprite_jogador_mapa = sprites.carregar_sprite_jogador(76, 76)

        self.tela_atual = "INICIO"
        self.estado = funcoes.criar_estado_inicial()
        self.missao_ativa = None
        self.opcao_selecionada = None
        self.feedback_atual = None

    def reiniciar(self):
        self.estado = funcoes.criar_estado_inicial()
        self.missao_ativa = None
        self.opcao_selecionada = None
        self.feedback_atual = None
        self.tela_atual = "MAPA"

    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                if self.tela_atual == "MISSAO":
                    self.missao_ativa = None
                    self.feedback_atual = None
                    self.opcao_selecionada = None
                    self.tela_atual = "MAPA"
                elif self.tela_atual in ("MAPA", "FIM"):
                    self.tela_atual = "INICIO"
                else:
                    return False
            elif evento.key == pygame.K_RETURN:
                self._acao_enter()

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            self._acao_clique(evento.pos)

        return True

    def _acao_enter(self):
        if self.tela_atual in ("INICIO", "FIM"):
            self.reiniciar()
        elif self.tela_atual == "MISSAO":
            if self.feedback_atual is not None:
                self._avancar_pos_feedback()
            elif self.opcao_selecionada is not None:
                self._confirmar_resposta()

    def _acao_clique(self, pos):
        if self.tela_atual == "INICIO":
            if pygame.Rect(350, 455, 260, 56).collidepoint(pos):
                self.reiniciar()

        elif self.tela_atual == "MAPA":
            for nome, info in DISTRIBUICAO_TERRITORIOS.items():
                cx, cy = info["pos"]
                if pygame.Rect(cx - 75, cy - 45, 150, 90).collidepoint(pos):
                    funcoes.selecionar_territorio(self.estado, nome)
                    return

            t_atual = self.estado["territorio_atual"]
            if t_atual:
                for idx, m in enumerate(funcoes.missoes_do_territorio(t_atual)):
                    btn_m = pygame.Rect(635, 180 + idx * 65, 285, 52)
                    if btn_m.collidepoint(pos) and m["id"] not in self.estado["concluidas"]:
                        self.missao_ativa = m
                        self.opcao_selecionada = None
                        self.feedback_atual = None
                        self.tela_atual = "MISSAO"
                        return

        elif self.tela_atual == "MISSAO":
            if self.feedback_atual is not None:
                if pygame.Rect(680, 522, 200, 52).collidepoint(pos):
                    self._avancar_pos_feedback()
                return

            for i in range(3):
                if pygame.Rect(80, 265 + i * 82, 800, 68).collidepoint(pos):
                    self.opcao_selecionada = i
                    return

            if pygame.Rect(350, 535, 260, 50).collidepoint(pos) and self.opcao_selecionada is not None:
                self._confirmar_resposta()

        elif self.tela_atual == "FIM":
            if pygame.Rect(350, 480, 260, 55).collidepoint(pos):
                self.reiniciar()

    def _confirmar_resposta(self):
        acertou = funcoes.registrar_resposta(self.estado, self.missao_ativa, self.opcao_selecionada)
        self.feedback_atual = (acertou, self.missao_ativa["feedback"])

    def _avancar_pos_feedback(self):
        self.missao_ativa = None
        self.opcao_selecionada = None
        self.feedback_atual = None
        self.tela_atual = "FIM" if self.estado["status"] in ("VITORIA", "DERROTA") else "MAPA"

    def desenhar(self, tela):
        sprites.desenhar_fundo_quadriculado(tela)
        mouse_pos = pygame.mouse.get_pos()

        if self.tela_atual == "INICIO":
            self._desenhar_inicio(tela, mouse_pos)
        elif self.tela_atual == "MAPA":
            self._desenhar_mapa(tela, mouse_pos)
        elif self.tela_atual == "MISSAO":
            self._desenhar_missao(tela, mouse_pos)
        elif self.tela_atual == "FIM":
            self._desenhar_fim(tela, mouse_pos)

    def _desenhar_hud_superior(self, tela):
        hud = pygame.Rect(20, 15, 920, 75)
        sprites.desenhar_janela_pixel(tela, hud, "PAINEL DE CAMPANHA - BRASIL", config.COR_TOPO_VERDE, self.fonte_pequena)

        pts = self.estado["pontos"]
        pct = funcoes.percentual_nacional(self.estado)
        concl = len(self.estado["concluidas"])
        txt_info = f"Apoio: {pts} pts ({pct:.1f}% / Meta: 55% = 220 pts)   |   Missões: {concl}/20"
        tela.blit(self.fonte_texto.render(txt_info, True, config.COR_TEXTO), (35, 52))

        barra_bg = pygame.Rect(680, 50, 240, 22)
        pygame.draw.rect(tela, config.COR_JANELA_ESCURA, barra_bg)
        pygame.draw.rect(tela, config.COR_BORDA, barra_bg, 2)
        preenchimento = max(0, min(1.0, pts / float(config.META_PONTOS_VITORIA)))
        if preenchimento > 0:
            pygame.draw.rect(tela, config.COR_TOPO_LARANJA, (683, 53, int(234 * preenchimento), 16))

    def _desenhar_inicio(self, tela, mouse_pos):
        janela = pygame.Rect(140, 80, 680, 480)
        sprites.desenhar_janela_pixel(tela, janela, "ELEIÇÕES & IA RESPONSÁVEL", config.COR_TOPO_LARANJA, self.fonte_titulo)

        # Sprite do jogador centralizado
        tela.blit(self.sprite_jogador_grande, (config.LARGURA_TELA // 2 - 56, 130))

        titulo = self.fonte_grande.render("CANDIDATO(A) DIGITAL", True, config.COR_TEXTO)
        tela.blit(titulo, (config.LARGURA_TELA // 2 - titulo.get_width() // 2, 255))

        recorde = funcoes.ler_recorde()
        sub = self.fonte_pequena.render(f"Recorde atual: {recorde} pontos", True, config.COR_BORDA)
        tela.blit(sub, (config.LARGURA_TELA // 2 - sub.get_width() // 2, 290))

        desc = (
            "Enfrente 20 desafios de campanha sobre deepfakes, vieses, privacidade e ética na IA. "
            "Escolha seu território inicial, conquiste 40% de apoio local para liberar o país "
            "e alcance 55% (220 pontos) para vencer!"
        )
        sprites.desenhar_texto_quebrado(tela, desc, self.fonte_texto, config.COR_TEXTO, pygame.Rect(180, 325, 600, 110), centralizar=True)

        sprites.desenhar_botao_pixel(tela, pygame.Rect(350, 455, 260, 56), "INICIAR CAMPANHA (ENTER)", self.fonte_texto, mouse_pos=mouse_pos)

    def _desenhar_mapa(self, tela, mouse_pos):
        self._desenhar_hud_superior(tela)

        win_mapa = pygame.Rect(20, 105, 585, 510)
        sprites.desenhar_janela_pixel(tela, win_mapa, "MAPA ELEITORAL (CLIQUE NO TERRITÓRIO)", config.COR_TOPO_VERDE, self.fonte_pequena)

        for nome, info in DISTRIBUICAO_TERRITORIOS.items():
            cx, cy = info["pos"]
            rect_t = pygame.Rect(cx - 75, cy - 45, 150, 90)
            liberado = nome in self.estado["territorios_liberados"]
            selecionado = nome == self.estado["territorio_atual"]
            pct_t = funcoes.percentual_territorio(self.estado, nome)
            feitas = sum(1 for m in funcoes.missoes_do_territorio(nome) if m["id"] in self.estado["concluidas"])

            cor_topo = info["cor"] if liberado else config.COR_BLOQUEADO
            sprites.desenhar_janela_pixel(tela, rect_t, nome.upper(), cor_topo, self.fonte_pequena)

            if selecionado:
                pygame.draw.rect(tela, config.COR_TOPO_LARANJA, rect_t.inflate(6, 6), 3)

            status_txt = f"Missões: {feitas}/{info['qtd']}" if liberado else "BLOQUEADO"
            apoio_txt = f"Apoio: {pct_t:.0f}%" if liberado else "(Req: 40% inic.)"
            tela.blit(self.fonte_pequena.render(status_txt, True, config.COR_TEXTO), (rect_t.x + 12, rect_t.y + 38))
            tela.blit(self.fonte_pequena.render(apoio_txt, True, config.COR_TEXTO), (rect_t.x + 12, rect_t.y + 60))

        # Sprite do candidato no canto do mapa
        tela.blit(self.sprite_jogador_mapa, (36, 518))
        dica = "Escolha qualquer território para começar!" if self.estado["territorio_inicial"] is None else f"Inicial: {self.estado['territorio_inicial']} (40% libera o resto)"
        tela.blit(self.fonte_pequena.render(dica, True, config.COR_TEXTO), (120, 565))

        win_dir = pygame.Rect(620, 105, 320, 510)
        t_atual = self.estado["territorio_atual"]
        titulo_dir = f"MISSÕES: {t_atual.upper()}" if t_atual else "SELECIONE UM LOCAL"
        sprites.desenhar_janela_pixel(tela, win_dir, titulo_dir, config.COR_TOPO_LARANJA, self.fonte_pequena)

        if t_atual:
            for idx, m in enumerate(funcoes.missoes_do_territorio(t_atual)):
                btn_m = pygame.Rect(635, 180 + idx * 65, 285, 52)
                ja_feita = m["id"] in self.estado["concluidas"]
                label = f"[OK] {m['titulo']}" if ja_feita else f"{m['id']}: {m['titulo']}"
                sprites.desenhar_botao_pixel(tela, btn_m, label, self.fonte_pequena, ativo=not ja_feita, mouse_pos=mouse_pos)
        else:
            sprites.desenhar_texto_quebrado(
                tela,
                "Clique em Norte, Sul, Leste ou Oeste no mapa ao lado para iniciar sua campanha.",
                self.fonte_texto,
                config.COR_TEXTO,
                pygame.Rect(640, 200, 280, 120),
                centralizar=True,
            )

    def _desenhar_missao(self, tela, mouse_pos):
        self._desenhar_hud_superior(tela)
        m = self.missao_ativa

        win_m = pygame.Rect(50, 105, 860, 495)
        titulo_barra = f"[{m['territorio'].upper()}] {m['tipo']} - {m['titulo']}"
        sprites.desenhar_janela_pixel(tela, win_m, titulo_barra, config.COR_TOPO_LARANJA, self.fonte_titulo)

        box_ctx = pygame.Rect(80, 150, 800, 95)
        pygame.draw.rect(tela, config.COR_JANELA_ESCURA, box_ctx)
        pygame.draw.rect(tela, config.COR_BORDA, box_ctx, 2)
        sprites.desenhar_texto_quebrado(tela, m["contexto"], self.fonte_texto, config.COR_TEXTO, box_ctx)

        for i, opcao in enumerate(m["opcoes"]):
            btn_op = pygame.Rect(80, 265 + i * 82, 800, 68)
            sel = self.opcao_selecionada == i
            ativo = self.feedback_atual is None
            sprites.desenhar_botao_pixel(tela, btn_op, f"{chr(65+i)}) {opcao}", self.fonte_pequena, ativo=ativo, selecionado=sel, mouse_pos=mouse_pos)

        if self.feedback_atual is not None:
            acertou, texto_fb = self.feedback_atual
            cor_fb = config.COR_VERDE if acertou else config.COR_VERMELHO
            prefixo = "ACERTOU (+20 pts)! " if acertou else "RESPOSTA ARRISCADA (-10 pts): "
            box_fb = pygame.Rect(80, 512, 580, 72)
            pygame.draw.rect(tela, cor_fb, box_fb)
            pygame.draw.rect(tela, config.COR_BORDA, box_fb, 2)
            sprites.desenhar_texto_quebrado(tela, prefixo + texto_fb, self.fonte_pequena, (255, 255, 255), box_fb)

            sprites.desenhar_botao_pixel(tela, pygame.Rect(680, 522, 200, 52), "CONTINUAR (ENTER)", self.fonte_pequena, mouse_pos=mouse_pos)
        else:
            sprites.desenhar_botao_pixel(
                tela,
                pygame.Rect(350, 535, 260, 50),
                "CONFIRMAR (ENTER)",
                self.fonte_texto,
                ativo=self.opcao_selecionada is not None,
                mouse_pos=mouse_pos,
            )

    def _desenhar_fim(self, tela, mouse_pos):
        venceu = self.estado["status"] == "VITORIA"
        cor_topo = config.COR_VERDE if venceu else config.COR_VERMELHO
        titulo = "VITÓRIA NA ELEIÇÃO!" if venceu else "FIM DA CAMPANHA"

        janela = pygame.Rect(160, 100, 640, 460)
        sprites.desenhar_janela_pixel(tela, janela, titulo, cor_topo, self.fonte_titulo)

        tela.blit(self.sprite_jogador_grande, (config.LARGURA_TELA // 2 - 56, 145))

        pts = self.estado["pontos"]
        pct = funcoes.percentual_nacional(self.estado)
        msg = (
            f"Parabéns! Você alcançou {pts} pontos ({pct:.1f}% de apoio nacional) e chegou à Presidência defendendo o uso ético e responsável da IA!"
            if venceu
            else f"A campanha encerrou com {pts} pontos ({pct:.1f}% de apoio). Eram necessários 220 pontos (55%) dentro das 20 missões."
        )
        sprites.desenhar_texto_quebrado(tela, msg, self.fonte_texto, config.COR_TEXTO, pygame.Rect(200, 275, 560, 130), centralizar=True)
        sprites.desenhar_botao_pixel(tela, pygame.Rect(350, 480, 260, 55), "JOGAR NOVAMENTE", self.fonte_texto, mouse_pos=mouse_pos)


def executar_jogo():
    pygame.init()
    tela = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))
    pygame.display.set_caption(config.TITULO_JANELA)
    relogio = pygame.time.Clock()

    jogo = GerenciadorJogo()
    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif not jogo.processar_evento(evento):
                rodando = False

        jogo.desenhar(tela)
        pygame.display.flip()
        relogio.tick(config.FPS)

    pygame.quit()