# Configurações centrais do jogo (tela, cores, regras e caminhos).

from pathlib import Path

# Caminhos base do projeto
RAIZ_PROJETO = Path(__file__).resolve().parent.parent
DIR_IMAGENS = RAIZ_PROJETO / "assets" / "imagens"
DIR_SONS = RAIZ_PROJETO / "assets" / "sons"
DIR_FONTES = RAIZ_PROJETO / "assets" / "fontes"

CAMINHO_JOGADOR = DIR_IMAGENS / "jogador.png"
CAMINHO_RECORDE = RAIZ_PROJETO / "data" / "recorde.txt"
CAMINHO_RANKING = RAIZ_PROJETO / "data" / "ranking.txt"

CAMINHO_FONTE_REGULAR = DIR_FONTES / "PixeloidSans.otf"
CAMINHO_FONTE_BOLD = DIR_FONTES / "PixeloidSans-Bold.otf"
CAMINHO_FONTE_MONO = DIR_FONTES / "PixeloidMono.otf"

CAMINHO_SOM_CLICK = DIR_SONS / "click.wav"
CAMINHO_SOM_ACERTO = DIR_SONS / "546084__stavsounds__correct.wav"
CAMINHO_SOM_ERRO = DIR_SONS / "fahhh_derrota.mp3"

CAMINHO_IMG_CERTO = DIR_IMAGENS / "certo.png"
CAMINHO_IMG_ERRADO = DIR_IMAGENS / "errado.png"
CAMINHO_IMG_LUPA = DIR_IMAGENS / "lupa.png"

# Configurações da janela
LARGURA_TELA = 960
ALTURA_TELA = 640
FPS = 60
TITULO_JANELA = "Corrida pela Presidência - IA Responsável"

# Regras do jogo
PONTOS_ACERTO = 20
PONTOS_ERRO = -10
META_NACIONAL_PCT = 0.55
LIMIAR_DESBLOQUEIO_PCT = 0.40

# Territórios canônicos (5 territórios, 5 missões cada = 25)
TERRITORIOS = ["Norte", "Nordeste", "Centro-Oeste", "Suldeste", "Sul"]

# Polígonos estilizados do mapa do Brasil (coordenadas no espaço da tela 960x640).
# São formas simplificadas para gameplay, não cartografia precisa.
MAPA_BRASIL_RECT = (60, 140, 520, 430)
MAPA_BRASIL_CONTORNO = [
    (120, 165), (170, 150), (230, 145), (290, 155), (360, 150), (430, 160),
    (500, 185), (540, 225), (555, 270), (540, 315), (510, 345), (470, 365),
    (450, 395), (420, 430), (385, 470), (345, 520), (310, 545), (270, 545),
    (235, 520), (220, 485), (210, 445), (195, 410), (165, 380), (130, 345),
    (100, 305), (85, 260), (95, 215), (105, 185),
]

DISTRIBUICAO_TERRITORIOS = {
    "Norte": {
        "qtd": 5,
        "cor": (76, 175, 160),
        "label_pos": (250, 235),
        "poligono": [
            (120, 165), (170, 150), (230, 145), (290, 155), (360, 150), (430, 160),
            (420, 210), (390, 245), (350, 275), (300, 290), (250, 295), (210, 285),
            (170, 260), (130, 235), (105, 205),
        ],
    },
    "Nordeste": {
        "qtd": 5,
        "cor": (220, 170, 80),
        "label_pos": (455, 255),
        "poligono": [
            (430, 160), (500, 185), (540, 225), (555, 270), (540, 315), (500, 340),
            (450, 345), (410, 330), (390, 300), (370, 270), (390, 245), (420, 210),
        ],
    },
    "Centro-Oeste": {
        "qtd": 5,
        "cor": (120, 150, 220),
        "label_pos": (300, 350),
        "poligono": [
            (210, 285), (250, 295), (300, 290), (350, 275), (370, 270), (390, 300),
            (410, 330), (400, 360), (360, 390), (320, 405), (275, 395), (235, 370),
            (210, 335),
        ],
    },
    "Suldeste": {
        "qtd": 5,
        "cor": (150, 190, 95),
        "label_pos": (430, 385),
        "poligono": [
            (410, 330), (450, 345), (500, 340), (470, 365), (450, 395), (420, 430),
            (380, 445), (340, 430), (320, 405), (360, 390), (400, 360),
        ],
    },
    "Sul": {
        "qtd": 5,
        "cor": (235, 130, 65),
        "label_pos": (315, 485),
        "poligono": [
            (320, 405), (340, 430), (380, 445), (385, 470), (345, 520), (310, 545),
            (270, 545), (235, 520), (220, 485), (210, 445), (235, 415), (275, 395),
        ],
    },
}

TOTAL_MISSOES = sum(info["qtd"] for info in DISTRIBUICAO_TERRITORIOS.values())  # 25
PONTOS_MAX_NACIONAL = TOTAL_MISSOES * PONTOS_ACERTO  # 500
META_PONTOS_VITORIA = int(PONTOS_MAX_NACIONAL * META_NACIONAL_PCT)  # 275

# Minigames
MINIGAMES_SIMPLES = {"captcha", "fato_fake", "moderacao"}

# Paleta de cores (estilo pixel retrô)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (212, 212, 212)
COR_FUNDO_GRADE = (232, 240, 250)
COR_LINHA_GRADE = (206, 220, 238)
COR_JANELA = (247, 233, 212)
COR_JANELA_ESCURA = (232, 214, 188)
COR_BORDA = (58, 42, 34)
COR_TEXTO = (45, 34, 28)
COR_TOPO_VERDE = (94, 185, 173)
COR_TOPO_LARANJA = (238, 132, 52)
COR_BOTAO = (252, 243, 228)
COR_BOTAO_HOVER = (255, 224, 150)
COR_BOTAO_SEL = (152, 222, 168)
COR_BLOQUEADO = (195, 188, 180)
COR_VERDE = (76, 175, 105)
COR_VERMELHO = (214, 75, 75)
COR_AMARELO = (235, 200, 80)
