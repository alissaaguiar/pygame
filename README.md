# Corrida pela Presidência

Jogo educativo desenvolvido em **Python + Pygame** para a disciplina de Introdução a Algoritmos/Programação. O projeto aborda **Inteligência Artificial no cotidiano e uso responsável**, com foco em campanhas políticas, desinformação, privacidade, vieses e tomada de decisão cidadã.

## Integrantes

- Arthur Gabriel Rezende Rocha
- Alissa Aguiar Fernandes
- Gabriel Henrique Lourenço Pires
- Brian Marcondes Braga

## Descrição do jogo

O jogador assume o papel de uma pessoa candidata à Presidência do Brasil. Para conquistar apoio popular, precisa concluir 25 missões distribuídas por cinco territórios fictícios de campanha: **Norte, Nordeste, Centro-Oeste, Suldeste e Sul**.

As missões podem ser:
- **Quiz de múltipla escolha:** situações sobre deepfakes, privacidade, transparência, vieses e uso ético de IA.
- **Minigames simples:** desafios rápidos de verificação e moderação.

A IA é representada por situações simuladas dentro do jogo. Não há conexão com internet, APIs externas ou modelos reais de IA.

## Objetivo

Alcançar **pelo menos 55% da pontuação máxima nacional** (275 de 500 pontos) antes de concluir as 25 missões, tomando decisões responsáveis sobre o uso de IA.

## Regras

- **Territórios canônicos:** Norte, Nordeste, Centro-Oeste, Suldeste e Sul.
- **Total de missões:** 25 missões, sendo **5 por território**.
- **Sem repetição:** missões concluídas não podem ser refeitas na mesma partida.
- **Território inicial:** o jogador escolhe um território para começar.
- **Desbloqueio:** os demais territórios são liberados ao atingir **40% do apoio máximo possível do território inicial**.
- **Pontuação:**
  - Acerto/sucesso: **+20 pontos**
  - Erro/falha: **-10 pontos**
- **Vitória:** atingir **55% da pontuação máxima nacional** = **275 pontos** (máximo 500).
- **Derrota:** concluir as 25 missões sem atingir 275 pontos.

## Controles

- **Mouse:** selecionar território, missão, alternativa, botões e interagir com minigames.
- **Enter:** confirmar resposta, avançar feedback, iniciar minigame quando aplicável.
- **Esc:** abrir menu em qualquer parte do jogo.
- **Minigame Moderação de Live:** também aceita `A`/seta esquerda para aprovar e `B`/seta direita para bloquear.

## Menu e fluxo

- Menu inicial: **Iniciar campanha**, **Como jogar**, **Sair**.
- Durante uma partida: **Continuar**, **Reiniciar partida**, **Como jogar**, **Sair**.
- No canto inferior direito, o jogo exibe o atalho `ESC: menu`.
- Ao iniciar uma campanha, o jogo orienta a escolher um território no mapa.
- Antes de cada minigame, há uma tela de instruções com botão **Iniciar minigame**.

## Minigames implementados

Subconjunto simples escolhido para a entrega:

1. **Captcha Anti-Bot**  
   Grade 3x3 com tempo limite. O jogador deve clicar nos cartões com sinais suspeitos de IA/bot.

2. **Fato ou Fake**  
   O jogador analisa cards de conteúdo e decide se são confiáveis ou suspeitos antes do tempo acabar.

3. **Moderação de Live**  
   Durante uma live simulada, o jogador aprova perguntas reais e bloqueia spam/desinformação. Muitos erros causam falha.

## Como executar

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Executar o jogo

```bash
python main.py
```

No Windows, caso use o ambiente virtual do projeto:

```powershell
.\venv\Scripts\python.exe main.py
```

## Como executar os testes

```bash
python -m pytest
```

Ou, com o ambiente virtual do projeto:

```powershell
.\venv\Scripts\python.exe -m pytest
```

## Estrutura do projeto

- `main.py`: ponto de entrada.
- `src/config.py`: configurações, regras, cores e caminhos.
- `src/dados.py`: catálogo de missões (quiz e minigames).
- `src/funcoes.py`: regras de estado, pontuação, desbloqueio e fim de jogo.
- `src/minigames.py`: implementação dos minigames simples.
- `src/sprites.py`: carregamento de assets, fontes e helpers de UI.
- `src/jogo.py`: loop principal, telas, eventos e renderização.
- `assets/`: imagens, sons e fontes.
- `data/`: recorde e ranking local.
- `tests/`: testes automatizados.
- `docs/`: documentação da proposta.

## Créditos e licenças

Registre abaixo a origem/licença de qualquer recurso externo usado. Antes da entrega, confirme que todos os assets possuem uso permitido.

- **Fontes Pixeloid** (`assets/fontes/PixeloidSans*.otf`): verificar licença/origem original e registrar aqui.
- **Sons** (`assets/sons/*.wav`, `*.mp3`): verificar autoria/licença (ex.: freesound/autor) e registrar aqui.
- **Imagens/sprites** (`assets/imagens/*.png`, `*.bmp`): verificar autoria/licença e registrar aqui.
- **Material de inspiração**: `ideia jogo.pdf` foi usado como referência de conteúdo/minigames durante desenvolvimento e **deve ser removido na entrega**, conforme orientação do grupo.

## Observações

- O jogo foi feito para rodar localmente, sem serviços externos.
- As situações de IA são educativas e simuladas.
- O código separa dados, regras, UI e minigames para facilitar manutenção e testes.