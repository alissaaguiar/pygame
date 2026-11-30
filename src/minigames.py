"""Minigames simples usados nas missões da campanha.

Interface comum:
- iniciar(payload)
- tratar_evento(evento) -> "acertou" | "errou" | None
- atualizar(dt) -> "acertou" | "errou" | None
- desenhar(tela, sprites_mod, fontes, mouse_pos)
"""

import math
import random

import pygame

from src import config


class BaseMinigame:
    id = "base"
    nome = "Minigame"
    instrucoes = "Complete o desafio."

    def __init__(self, payload):
        self.payload = payload or {}
        self.tempo_total = float(self.payload.get("tempo", 15))
        self.tempo_restante = self.tempo_total
        self.concluido = False
        self.resultado = None  # True/False
        self.area = pygame.Rect(80, 230, 800, 300)  # área útil abaixo do contexto

    def iniciar(self):
        return self

    def definir_area(self, rect):
        self.area = rect
        return self

    def _finalizar(self, acertou):
        if self.concluido:
            return "acertou" if self.resultado else "errou"
        self.concluido = True
        self.resultado = bool(acertou)
        return "acertou" if self.resultado else "errou"

    def tratar_evento(self, evento):
        return None

    def atualizar(self, dt):
        if self.concluido:
            return None
        self.tempo_restante -= dt
        if self.tempo_restante <= 0:
            self.tempo_restante = 0
            return self._finalizar(False)
        return None

    def desenhar_barra_tempo(self, tela, sprites_mod, fonte, rect):
        pygame.draw.rect(tela, config.COR_JANELA_ESCURA, rect)
        pygame.draw.rect(tela, config.COR_BORDA, rect, 2)
        frac = 0 if self.tempo_total <= 0 else max(0.0, min(1.0, self.tempo_restante / self.tempo_total))
        fill = pygame.Rect(rect.x + 3, rect.y + 3, int((rect.width - 6) * frac), rect.height - 6)
        if fill.width > 0:
            cor = config.COR_VERDE if frac > 0.35 else config.COR_VERMELHO
            pygame.draw.rect(tela, cor, fill)
        txt = fonte.render(f"Tempo: {self.tempo_restante:04.1f}s", True, (255, 255, 255))
        # desenha dentro da barra, à direita
        tx = rect.right - txt.get_width() - 6
        ty = rect.y + (rect.height - txt.get_height()) // 2
        tela.blit(txt, (tx, ty))


class CaptchaMinigame(BaseMinigame):
    id = "captcha"
    nome = "Captcha Anti-Bot"
    instrucoes = "Clique nos cartões suspeitos de IA/bot antes que o tempo acabe. Evite clicar em cartões legítimos."

    def __init__(self, payload):
        super().__init__(payload)
        itens = list(self.payload.get("itens", []))
        rng = random.Random(self.payload.get("seed"))
        rng.shuffle(itens)
        self.itens = itens[:9]
        self.selecionados = set()
        self.erros = 0
        self.max_erros = int(self.payload.get("max_erros", 3))
        self.alvos = {i for i, it in enumerate(self.itens) if it.get("suspeito")}
        self.instrucao = self.payload.get("instrucao", "Clique nos itens suspeitos.")

    def tratar_evento(self, evento):
        if self.concluido:
            return None
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            grid = self._grid_rects()
            for i, rect in grid:
                if rect.collidepoint(evento.pos):
                    if i in self.selecionados:
                        return None
                    self.selecionados.add(i)
                    if i not in self.alvos:
                        self.erros += 1
                        if self.erros >= self.max_erros:
                            return self._finalizar(False)
                    if self.alvos.issubset(self.selecionados):
                        return self._finalizar(True)
                    return None
        return None

    def _grid_rects(self):
        area = self.area
        cols, rows = 3, 3
        gap_x, gap_y = 12, 10
        cell_w = (area.width - gap_x * (cols - 1)) // cols
        top = area.y + 64
        disponivel_h = area.height - 64 - 24
        cell_h = (disponivel_h - gap_y * (rows - 1)) // rows
        rects = []
        for idx in range(len(self.itens)):
            r = idx // cols
            c = idx % cols
            rects.append((idx, pygame.Rect(area.x + c * (cell_w + gap_x), top + r * (cell_h + gap_y), cell_w, cell_h)))
        return rects

    def desenhar(self, tela, sprites_mod, fontes, mouse_pos):
        fonte, fonte_p, _ = fontes
        area = self.area
        sprites_mod.desenhar_texto_quebrado(tela, self.instrucao, fonte_p, config.COR_TEXTO, pygame.Rect(area.x, area.y, area.width, 22), centralizar=True)
        self.desenhar_barra_tempo(tela, sprites_mod, fonte_p, pygame.Rect(area.x, area.y + 24, area.width, 14))
        info = fonte_p.render(f"Erros: {self.erros}/{self.max_erros}  |  Alvos: {len(self.alvos & self.selecionados)}/{len(self.alvos)}", True, config.COR_TEXTO)
        tela.blit(info, (area.x, area.y + 42))

        for i, rect in self._grid_rects():
            item = self.itens[i]
            selecionado = i in self.selecionados
            hover = rect.collidepoint(mouse_pos) and not self.concluido
            cor = config.COR_BOTAO_SEL if selecionado else (config.COR_BOTAO_HOVER if hover else config.COR_BOTAO)
            pygame.draw.rect(tela, cor, rect)
            pygame.draw.rect(tela, config.COR_BORDA, rect, 3)
            interno = rect.inflate(-10, -10)

            icon_key = item.get("tipo", "pessoa_real")
            icon = sprites_mod.obter_icone(icon_key, (42, 42))
            if icon:
                tela.blit(icon, (rect.x + 10, rect.y + 10))
                txt_rect = pygame.Rect(rect.x + 58, rect.y + 8, rect.width - 66, rect.height - 16)
            else:
                txt_rect = interno
            sprites_mod.desenhar_texto_quebrado(tela, item.get("rotulo", ""), fonte_p, config.COR_TEXTO, txt_rect)

            if selecionado:
                marca = "X" if i not in self.alvos else "OK"
                mcor = config.COR_VERMELHO if marca == "X" else config.COR_VERDE
                mtxt = fonte.render(marca, True, mcor)
                tela.blit(mtxt, (rect.right - mtxt.get_width() - 8, rect.bottom - mtxt.get_height() - 4))


class FatoFakeMinigame(BaseMinigame):
    id = "fato_fake"
    nome = "Fato ou Fake"
    instrucoes = "Analise cada card e decida se o conteúdo é confiável ou suspeito."

    def __init__(self, payload):
        super().__init__(payload)
        self.cards = list(self.payload.get("cards", []))
        self.indice = 0
        self.erros = 0
        self.acertos = 0
        self.max_erros = int(self.payload.get("max_erros", 2))
        self.feedback_card = None  # (correto, texto)
        self.feedback_timer = 0.0

    def _card_atual(self):
        if self.indice < len(self.cards):
            return self.cards[self.indice]
        return None

    def _botoes(self):
        y = self.area.bottom - 54
        w = 180
        gap = 30
        total = w * 2 + gap
        x0 = self.area.x + (self.area.width - total) // 2
        return pygame.Rect(x0, y, w, 48), pygame.Rect(x0 + w + gap, y, w, 48)

    def _responder(self, eh_confiavel):
        if self.concluido or self.feedback_card is not None:
            return None
        card = self._card_atual()
        if not card:
            return self._finalizar(False)
        esperado = bool(card.get("confiavel"))
        correto = bool(eh_confiavel) == esperado
        if correto:
            self.acertos += 1
        else:
            self.erros += 1
        self.feedback_card = (correto, card.get("explicacao", ""))
        self.feedback_timer = 1.1
        if self.erros > self.max_erros:
            # falha será aplicada após breve feedback
            pass
        return None

    def tratar_evento(self, evento):
        if self.concluido or self.feedback_card is not None:
            return None
        btn_conf, btn_susp = self._botoes()
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if btn_conf.collidepoint(evento.pos):
                return self._responder(True)
            if btn_susp.collidepoint(evento.pos):
                return self._responder(False)
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_a, pygame.K_LEFT):
                return self._responder(True)
            if evento.key in (pygame.K_b, pygame.K_RIGHT, pygame.K_s):
                return self._responder(False)
        return None

    def atualizar(self, dt):
        res = super().atualizar(dt)
        if res:
            return res
        if self.concluido:
            return None
        if self.feedback_card is not None:
            self.feedback_timer -= dt
            if self.feedback_timer <= 0:
                self.feedback_card = None
                if self.erros > self.max_erros:
                    return self._finalizar(False)
                self.indice += 1
                if self.indice >= len(self.cards):
                    return self._finalizar(True)
        return None

    def desenhar(self, tela, sprites_mod, fontes, mouse_pos):
        _, fonte_p, _ = fontes
        area = self.area
        sprites_mod.desenhar_texto_quebrado(
            tela,
            "Analise o conteúdo: é CONFIÁVEL ou SUSPEITO? (A/← confiável, B/→ suspeito)",
            fonte_p,
            config.COR_TEXTO,
            pygame.Rect(area.x, area.y, area.width, 22),
            centralizar=True,
        )
        self.desenhar_barra_tempo(tela, sprites_mod, fonte_p, pygame.Rect(area.x, area.y + 22, area.width, 14))
        status = fonte_p.render(
            f"Card: {min(self.indice + 1, len(self.cards))}/{len(self.cards)} | Acertos: {self.acertos} | Erros: {self.erros}/{self.max_erros + 1}",
            True,
            config.COR_TEXTO,
        )
        tela.blit(status, (area.x, area.y + 40))

        card_rect = pygame.Rect(area.x + 30, area.y + 68, area.width - 60, area.height - 132)
        pygame.draw.rect(tela, config.COR_JANELA, card_rect)
        pygame.draw.rect(tela, config.COR_BORDA, card_rect, 3)
        card = self._card_atual()
        if card:
            cab = card.get("tipo", "Conteúdo")
            cab_s = fonte_p.render(str(cab).upper(), True, config.COR_BORDA)
            tela.blit(cab_s, (card_rect.x + 14, card_rect.y + 12))
            sprites_mod.desenhar_texto_quebrado(
                tela,
                card.get("texto", ""),
                fonte_p,
                config.COR_TEXTO,
                pygame.Rect(card_rect.x + 14, card_rect.y + 40, card_rect.width - 28, card_rect.height - 54),
                max_linhas=6,
            )

        if self.feedback_card is not None:
            correto, explicacao = self.feedback_card
            cor = config.COR_VERDE if correto else config.COR_VERMELHO
            fb = pygame.Rect(card_rect.x + 12, card_rect.bottom - 52, card_rect.width - 24, 40)
            pygame.draw.rect(tela, cor, fb)
            pygame.draw.rect(tela, config.COR_BORDA, fb, 2)
            prefixo = "Correto! " if correto else "Atenção! "
            sprites_mod.desenhar_texto_quebrado(tela, prefixo + explicacao, fonte_p, (255, 255, 255), fb.inflate(-8, -6), max_linhas=2)

        btn_conf, btn_susp = self._botoes()
        sprites_mod.desenhar_botao_pixel(tela, btn_conf, "CONFIÁVEL (A)", fonte_p, mouse_pos=mouse_pos, ativo=self.feedback_card is None)
        sprites_mod.desenhar_botao_pixel(tela, btn_susp, "SUSPEITO (B)", fonte_p, mouse_pos=mouse_pos, ativo=self.feedback_card is None)


class ModeracaoMinigame(BaseMinigame):
    id = "moderacao"
    nome = "Moderação de Live"
    instrucoes = "Aprove perguntas reais e bloqueie spam/desinformação. Use os botões ou teclas A/B."

    def __init__(self, payload):
        super().__init__(payload)
        self.mensagens = list(self.payload.get("mensagens", []))
        self.max_erros = int(self.payload.get("max_erros", 3))
        self.indice = 0
        self.erros = 0
        self.acertos = 0
        self.msg_tempo = float(self.payload.get("tempo_por_mensagem", 3.8))
        self.msg_restante = self.msg_tempo

    def _mensagem_atual(self):
        if self.indice < len(self.mensagens):
            return self.mensagens[self.indice]
        return None

    def _avancar(self):
        self.indice += 1
        self.msg_restante = self.msg_tempo
        if self.indice >= len(self.mensagens):
            return self._finalizar(self.erros < self.max_erros and self.acertos > 0)
        return None

    def _aplicar_decisao(self, bloquear):
        if self.concluido:
            return None
        msg = self._mensagem_atual()
        if not msg:
            return self._finalizar(False)
        fake = bool(msg.get("fake"))
        correto = bloquear == fake
        if correto:
            self.acertos += 1
        else:
            self.erros += 1
            if self.erros >= self.max_erros:
                return self._finalizar(False)
        return self._avancar()

    def _botoes(self):
        y = self.area.bottom - 54
        w = 170
        gap = 30
        total = w * 2 + gap
        x0 = self.area.x + (self.area.width - total) // 2
        return pygame.Rect(x0, y, w, 48), pygame.Rect(x0 + w + gap, y, w, 48)

    def tratar_evento(self, evento):
        if self.concluido:
            return None
        btn_a, btn_b = self._botoes()
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if btn_a.collidepoint(evento.pos):
                return self._aplicar_decisao(False)  # aprovar
            if btn_b.collidepoint(evento.pos):
                return self._aplicar_decisao(True)  # bloquear
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_a, pygame.K_LEFT):
                return self._aplicar_decisao(False)
            if evento.key in (pygame.K_b, pygame.K_RIGHT):
                return self._aplicar_decisao(True)
        return None

    def atualizar(self, dt):
        res = super().atualizar(dt)
        if res:
            return res
        if self.concluido:
            return None
        self.msg_restante -= dt
        if self.msg_restante <= 0:
            # deixar passar conta como erro se era fake; se era real, também penaliza omissão leve? conta erro.
            msg = self._mensagem_atual()
            if msg:
                self.erros += 1
                if self.erros >= self.max_erros:
                    return self._finalizar(False)
                return self._avancar()
        return None

    def desenhar(self, tela, sprites_mod, fontes, mouse_pos):
        fonte, fonte_p, _ = fontes
        area = self.area
        sprites_mod.desenhar_texto_quebrado(
            tela,
            "Aprove perguntas reais (A/←) e bloqueie spam/desinformação (B/→).",
            fonte_p,
            config.COR_TEXTO,
            pygame.Rect(area.x, area.y, area.width, 22),
            centralizar=True,
        )
        self.desenhar_barra_tempo(tela, sprites_mod, fonte_p, pygame.Rect(area.x, area.y + 22, area.width, 14))
        status = fonte_p.render(f"Mensagem: {min(self.indice+1, len(self.mensagens))}/{len(self.mensagens)} | Erros: {self.erros}/{self.max_erros}", True, config.COR_TEXTO)
        tela.blit(status, (area.x, area.y + 40))

        chat = pygame.Rect(area.x + 20, area.y + 62, area.width - 40, area.height - 122)
        pygame.draw.rect(tela, (245, 248, 252), chat)
        pygame.draw.rect(tela, config.COR_BORDA, chat, 3)
        y = chat.y + 10
        inicio = max(0, self.indice - 2)
        for i in range(inicio, self.indice):
            m = self.mensagens[i]
            bubble = pygame.Rect(chat.x + 16, y, chat.width - 32, 30)
            pygame.draw.rect(tela, (225, 232, 240), bubble)
            pygame.draw.rect(tela, config.COR_BORDA, bubble, 1)
            sprites_mod.desenhar_texto_quebrado(tela, m.get("texto", ""), fonte_p, config.COR_TEXTO, bubble.inflate(-10, -4), max_linhas=1)
            y += 34

        atual = self._mensagem_atual()
        if atual:
            bubble_h = max(58, chat.bottom - y - 22)
            bubble = pygame.Rect(chat.x + 16, y + 6, chat.width - 32, bubble_h)
            pygame.draw.rect(tela, config.COR_JANELA, bubble)
            pygame.draw.rect(tela, config.COR_TOPO_LARANJA, bubble, 3)
            sprites_mod.desenhar_texto_quebrado(tela, atual.get("texto", ""), fonte_p, config.COR_TEXTO, bubble.inflate(-12, -14), max_linhas=3)
            msg_bar = pygame.Rect(chat.x + 16, chat.bottom - 14, chat.width - 32, 8)
            pygame.draw.rect(tela, config.COR_JANELA_ESCURA, msg_bar)
            frac = max(0.0, min(1.0, self.msg_restante / self.msg_tempo))
            pygame.draw.rect(tela, config.COR_TOPO_VERDE, (msg_bar.x, msg_bar.y, int(msg_bar.width * frac), msg_bar.height))

        btn_a, btn_b = self._botoes()
        sprites_mod.desenhar_botao_pixel(tela, btn_a, "APROVAR (A)", fonte_p, mouse_pos=mouse_pos)
        sprites_mod.desenhar_botao_pixel(tela, btn_b, "BLOQUEAR (B)", fonte_p, mouse_pos=mouse_pos)


def criar_minigame(missao):
    minigame_id = (missao or {}).get("minigame_id")
    payload = (missao or {}).get("payload", {})
    classes = {
        "captcha": CaptchaMinigame,
        "fato_fake": FatoFakeMinigame,
        "moderacao": ModeracaoMinigame,
    }
    cls = classes.get(minigame_id)
    if not cls:
        return None
    return cls(payload).iniciar()