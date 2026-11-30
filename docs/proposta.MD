## Proposta Inicial do Jogo

> Versão atualizada com as decisões de implementação do grupo. O jogo mantém o tema de IA no cotidiano e uso responsável.

## 1. Nome provisório do jogo

**Nome:** Corrida pela presidência

## 2. Integrantes do grupo

- Arthur Gabriel Rezende Rocha
- Alissa Aguiar Fernandes
- Gabriel Henrique Lourenço Pires
- Brian Marcondes Braga

## 3. Tema escolhido

**Tema:** Inteligência Artificial no Cotidiano e Uso Responsável, com foco no uso da IA em campanhas políticas, na avaliação crítica de informações e na tomada de decisões cidadãs.

**Como esse tema se relaciona com o jogo?**

O jogador concorre à Presidência e enfrenta situações de campanha relacionadas à IA, como avaliar conteúdos possivelmente gerados ou manipulados, analisar propostas e escolher comunicações responsáveis. As respostas afetam o apoio popular, então o tema influencia diretamente as regras e o progresso do jogo.

## 4. Tipo de jogo

**Tipo escolhido:** Jogo educativo em pixel art com perguntas de múltipla escolha, minigames simples e progressão por territórios.

## 5. Descrição geral do jogo

O jogador assume o papel de uma pessoa candidata à Presidência do Brasil. Para conquistar apoio e avançar na campanha, responde a 25 missões sobre Inteligência Artificial e seu uso responsável. As missões aparecem como quiz de múltipla escolha ou minigames simples relacionados a verificação de conteúdo, combate a bots e moderação de desinformação.

O mapa do jogo terá cinco territórios fictícios de campanha: **Norte, Nordeste, Centro-Oeste, Suldeste e Sul**. A distribuição é de **5 missões por território** (total 25). O jogador escolhe por qual território começar e libera os demais ao conquistar apoio suficiente no território inicial. A IA será representada por situações e respostas simuladas no próprio jogo; não haverá conexão com serviços externos nem necessidade de treinar ou consultar um modelo real.

## 6. Objetivo do jogador

Conquistar apoio popular suficiente para vencer a eleição e chegar à Presidência, tomando decisões fundamentadas sobre IA, cidadania e uso responsável da tecnologia.

## 7. Regras principais

- O jogador escolhe o território inicial; os outros territórios são liberados ao alcançar pelo menos **40% do apoio máximo possível no território inicial**.
- Cada acerto/sucesso em missão acrescenta **20 pontos** de apoio; cada erro/falha reduz **10 pontos**.
- O jogo terá **25 missões** no total, distribuídas em **5 por território**; missões já concluídas não poderão ser repetidas.
- Depois de liberar outros territórios, o jogador poderá voltar a territórios anteriores para realizar missões que ainda não concluiu.
- A meta para vencer é alcançar **55% da pontuação máxima nacional possível** antes de acabar o limite de missões.

## 8. Condição de vitória

A partida é vencida quando o jogador alcança pelo menos **55% da pontuação máxima nacional possível**. Com 25 missões valendo até 20 pontos cada, o máximo é **500 pontos**; portanto, a meta é **275 pontos** de apoio.

## 9. Condição de derrota ou encerramento

A partida termina em derrota se as 25 missões forem concluídas sem alcançar 275 pontos de apoio. A partida também se encerra quando o jogador vence a eleição. A porcentagem de apoio será calculada em relação ao máximo de pontos possível.

## 10. Elementos previstos no jogo

- **Personagem ou elemento principal:** pessoa candidata controlada pelo jogador e um mapa de campanha.
- **Obstáculos ou desafios:** perguntas e situações sobre confiabilidade de informações, conteúdos gerados por IA, privacidade, vieses e decisões responsáveis.
- **Itens ou objetos de interação:** cartões de missão, alternativas de resposta e minigames.
- **Minigames implementados (subconjunto simples):**
  - **Captcha Anti-Bot:** identificar cartões suspeitos de IA/bots em grade 3x3 com tempo limite.
  - **Fato ou Fake:** classificar conteúdos como confiáveis ou suspeitos com base em sinais de verificação.
  - **Moderação de Live:** aprovar perguntas reais e bloquear spam/desinformação durante uma live simulada.
- **Pontuação, vidas, tempo ou progresso:** pontos de apoio popular, barra de progresso nacional, territórios liberados e contador de missões concluídas.

## 11. Controles previstos

- **Mouse:** selecionar território, missão, alternativa, botões e interagir com minigames.
- **Enter:** confirmar resposta/avançar feedback/iniciar minigame.
- **Esc:** abrir o menu em qualquer parte do jogo.
- **Menu:** Iniciar campanha / Continuar, Reiniciar partida (quando houver partida), Como jogar e Sair.

## 12. Principais dificuldades esperadas

- Criar perguntas e minigames claros, equilibrados e ligados ao uso responsável da IA.
- Organizar pontuação, desbloqueio dos territórios e limite de 25 missões sem inconsistências.
- Integrar minigames ao fluxo principal sem quebrar a experiência de jogo.

## 13. Escopo mínimo para a entrega final

Uma versão executável em Python e Pygame com tela inicial, mapa com cinco territórios, seleção de missões, quiz de múltipla escolha, 3 minigames simples, pontuação de apoio, liberação de territórios conforme a regra de 40%, limite total de 25 missões e finais de vitória ou derrota conforme a meta de 55%. O conteúdo é armazenado em listas e dicionários; funções separadas cuidam da exibição, regras, registro de resultado e verificação do estado da partida. O jogo funciona sem conexão à internet e sem uso de IA real.

## 14. Possíveis melhorias, caso haja tempo

- Implementar os minigames restantes do material de inspiração (Detector de Clonagem de Voz, Auditoria de Dados).
- Tela de histórico da campanha com respostas e variação do apoio popular.
- Mais animações, transições e variedade visual.

## 15. Organização inicial do código, dados e testes

A estrutura segue o template da disciplina: `main.py` inicia o jogo; `src/` reúne configuração, dados, lógica, UI e minigames; `data/` guarda recorde e ranking local; `assets/` contém recursos visuais, sonoros e fontes; `tests/` tem testes para regras principais.

As missões são representadas por listas e dicionários em arquivos locais. Imagens, fontes, sons ou trechos de código externos usados pelo grupo devem ter origem e, quando disponível, licença registradas no `README.md`.

## 16. Declaração de originalidade

**Para validação do grupo antes da entrega:** confirmar que a proposta, os textos das missões e as mecânicas foram elaborados/adaptados pelo grupo; que o template oficial foi usado como base; e que qualquer recurso externo será identificado no `README.md`. O projeto não deve reproduzir integralmente um jogo existente ou um tutorial.