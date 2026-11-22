# Configurações centrais do jogo (tela, cores e caminhos de arquivos).

# LARGURA_TELA = 800
# ALTURA_TELA = 600
# FPS = 60

# TITULO_JOGO = "Projeto Final - Pygame"

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (212,212,212)


from pathlib import Path

# Caminhos base do projeto
RAIZ_PROJETO = Path(__file__).resolve().parent.parent
CAMINHO_JOGADOR = RAIZ_PROJETO / "assets" / "imagens" / "jogador.png"
CAMINHO_RECORDE = RAIZ_PROJETO / "data" / "recorde.txt"
CAMINHO_RANKING = RAIZ_PROJETO / "data" / "ranking.txt"

# Configurações da janela
LARGURA_TELA = 960
ALTURA_TELA = 640
FPS = 60
TITULO_JANELA = "Campanha Presidencial - IA Responsável"

# Regras do jogo
PONTOS_ACERTO = 20
PONTOS_ERRO = -10
TOTAL_MISSOES = 25
PONTOS_MAX_NACIONAL = TOTAL_MISSOES * PONTOS_ACERTO  # 500
META_NACIONAL_PCT = 0.55
META_PONTOS_VITORIA = int(PONTOS_MAX_NACIONAL * META_NACIONAL_PCT)  # 275
LIMIAR_DESBLOQUEIO_PCT = 0.40

# Paleta de cores (estilo pixel retrô)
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
