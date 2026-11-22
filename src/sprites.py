import pygame
            
# def pegar_sprite(local_arquivo, x, y, width, height, scale=1):
#     """Corta um único elemento de uma spritesheet BMP e remove o fundo."""
    
#     # 1. Carrega o BMP e usa .convert() (sem alpha) para otimizar a velocidade
#     sheet = pygame.image.load(local_arquivo).convert()

#     # 2. Cria uma superfície padrão para o recorte (não precisa de SRCALPHA aqui)
#     image = pygame.Surface((width, height))
    
#     # 3. Copia o pedaço da folha BMP para a nossa nova imagem
#     image.blit(sheet, (0, 0), (x, y, width, height))
    
#     # 4. CONFIGURAÇÃO DA TRANSPARÊNCIA (O segredo para o BMP)
#     # Pegamos a cor do pixel no canto superior esquerdo (0,0) do recorte, 
#     # assumindo que o fundo do seu sprite começa ali.
#     cor_do_fundo = image.get_at((0, 0))
    
#     # Dizemos ao Pygame para ignorar essa cor específica na hora de desenhar
#     image.set_colorkey(cor_do_fundo)
    
#     # 5. Aplica o redimensionamento, se houver
#     if scale != 1:
#         novo_largura = int(width * scale)
#         novo_altura = int(height * scale)
#         image = pygame.transform.scale(image, (novo_largura, novo_altura))
        
#     return image

import pygame
from src import config


def carregar_sprite_jogador(largura=96, altura=96):
    """Carrega assets/imagens/jogador.png e redimensiona preservando pixel art."""
    if config.CAMINHO_JOGADOR.exists():
        img = pygame.image.load(str(config.CAMINHO_JOGADOR)).convert_alpha()
        return pygame.transform.scale(img, (largura, altura))

    # Fallback visual caso a imagem não seja encontrada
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


def desenhar_botao_pixel(tela, rect, texto, fonte, ativo=True, selecionado=False, mouse_pos=(0, 0)):
    hover = ativo and rect.collidepoint(mouse_pos)
    if not ativo:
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


def desenhar_texto_quebrado(tela, texto, fonte, cor, rect, centralizar=False):
    palavras = texto.split(" ")
    linhas = []
    linha_atual = ""

    for palavra in palavras:
        teste = f"{linha_atual} {palavra}".strip()
        if fonte.size(teste)[0] <= rect.width - 10:
            linha_atual = teste
        else:
            if linha_atual:
                linhas.append(linha_atual)
            linha_atual = palavra
    if linha_atual:
        linhas.append(linha_atual)

    altura_linha = fonte.get_linesize()
    total_h = len(linhas) * altura_linha
    y_inicio = rect.y + (rect.height - total_h) // 2 if centralizar else rect.y + 4

    for i, linha in enumerate(linhas):
        surf = fonte.render(linha, True, cor)
        x = rect.x + (rect.width - surf.get_width()) // 2 if centralizar else rect.x + 6
        tela.blit(surf, (x, y_inicio + i * altura_linha))