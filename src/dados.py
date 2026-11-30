"""Dados estáticos das missões da campanha.

Cada missão possui tipo QUIZ ou MINIGAME.
- QUIZ: contexto, opcoes, correta, feedback
- MINIGAME: minigame_id, contexto, payload, feedback_sucesso, feedback_falha
"""

MISSOES = [
    # ==================== NORTE (5) ====================
    {
        "id": "N1",
        "territorio": "Norte",
        "tipo": "QUIZ",
        "titulo": "Áudio viral na campanha",
        "contexto": "Circula um áudio com sua voz atacando servidores públicos. O tom soa metálico e há cortes estranhos entre frases.",
        "opcoes": [
            "Apontar sinais de clonagem, pedir perícia e publicar desmentido com a gravação original.",
            "Gravar um áudio falso do adversário para equilibrar a disputa.",
            "Ignorar o conteúdo e esperar que o assunto desapareça sozinho.",
        ],
        "correta": 0,
        "feedback": "Verificação técnica e transparência ajudam a combater deepfakes sem espalhar mais desinformação.",
    },
    {
        "id": "N2",
        "territorio": "Norte",
        "tipo": "QUIZ",
        "titulo": "IA no monitoramento ambiental",
        "contexto": "Sua equipe propõe usar IA para detectar desmatamento ilegal, mas o sistema pode gerar falsos positivos em áreas tradicionais.",
        "opcoes": [
            "Aplicar punições automáticas pela IA para ganhar rapidez.",
            "Usar a IA como alerta, com auditoria independente e validação humana antes de sanções.",
            "Cancelar o monitoramento por satélite para evitar qualquer erro.",
        ],
        "correta": 1,
        "feedback": "IA em políticas públicas deve apoiar decisões, com supervisão humana, auditoria e direito de contestação.",
    },
    {
        "id": "N3",
        "territorio": "Norte",
        "tipo": "MINIGAME",
        "titulo": "Captcha Anti-Bot",
        "minigame_id": "captcha",
        "contexto": "A campanha sofreu ataque de contas automatizadas. Separe perfis reais de sinais suspeitos de bots antes que o tempo acabe.",
        "payload": {
            "tempo": 12,
            "instrucao": "Clique nos 4 cartões com sinais suspeitos de IA/bot.",
            "itens": [
                {"rotulo": "Mão com 6 dedos", "suspeito": True, "tipo": "mao_ia"},
                {"rotulo": "Pessoa em foto comum", "suspeito": False, "tipo": "pessoa_real"},
                {"rotulo": "Placa com letras embaralhadas", "suspeito": True, "tipo": "placa_ia"},
                {"rotulo": "Robô de perfil falso", "suspeito": True, "tipo": "robo_ia"},
                {"rotulo": "Placa legível real", "suspeito": False, "tipo": "placa_real"},
                {"rotulo": "Sombra inconsistente", "suspeito": True, "tipo": "sombra"},
                {"rotulo": "Eleitor verificado", "suspeito": False, "tipo": "pessoa_real"},
                {"rotulo": "Foto de comício real", "suspeito": False, "tipo": "pessoa_real"},
                {"rotulo": "Comentário humano claro", "suspeito": False, "tipo": "pessoa_real"},
            ],
        },
        "feedback_sucesso": "Bom trabalho! Identificar artefatos e padrões suspeitos ajuda a conter manipulação por bots.",
        "feedback_falha": "Alguns sinais de conteúdo automatizado passaram. Verifique artefatos visuais e comportamento suspeito com calma.",
    },
    {
        "id": "N4",
        "territorio": "Norte",
        "tipo": "QUIZ",
        "titulo": "Dados de comunidades tradicionais",
        "contexto": "Uma empresa oferece app gratuito para mapear territórios, mas pede acesso irrestrito aos dados coletados para treinar produtos comerciais.",
        "opcoes": [
            "Aceitar, porque qualquer tecnologia gratuita é prioridade.",
            "Aceitar apenas com consentimento, controle comunitário dos dados e uso limitado ao projeto.",
            "Proibir toda tecnologia digital em territórios tradicionais.",
        ],
        "correta": 1,
        "feedback": "Governança de dados deve respeitar consentimento, finalidade e controle das comunidades envolvidas.",
    },
    {
        "id": "N5",
        "territorio": "Norte",
        "tipo": "QUIZ",
        "titulo": "Desinformação climática",
        "contexto": "Um vídeo dramático sobre desastre ambiental viraliza, mas não tem fonte, data ou local verificável.",
        "opcoes": [
            "Compartilhar imediatamente para mobilizar a população.",
            "Checar fonte, data, contexto e buscar confirmação oficial antes de divulgar.",
            "Usar o vídeo na campanha mesmo sem confirmar, desde que gere engajamento.",
        ],
        "correta": 1,
        "feedback": "Antes de amplificar conteúdo impactante, verifique origem e contexto para não fortalecer desinformação.",
    },

    # ==================== NORDESTE (5) ====================
    {
        "id": "NE1",
        "territorio": "Nordeste",
        "tipo": "QUIZ",
        "titulo": "Promessa impossível por chatbot",
        "contexto": "O chatbot da campanha começou a prometer obras que não estão no seu plano de governo.",
        "opcoes": [
            "Manter o chatbot no ar, pois respostas criativas atraem votos.",
            "Restringir o chatbot a documentos oficiais, sinalizar que é IA e incluir revisão humana.",
            "Culpar os eleitores por fazerem perguntas difíceis.",
        ],
        "correta": 1,
        "feedback": "Sistemas com IA devem ter limites claros, base confiável e transparência sobre suas falhas.",
    },
    {
        "id": "NE2",
        "territorio": "Nordeste",
        "tipo": "MINIGAME",
        "titulo": "Fato ou Fake",
        "minigame_id": "fato_fake",
        "contexto": "Durante a campanha, vários conteúdos circulam nas redes. Avalie rapidamente o que parece confiável e o que tem sinais de desinformação.",
        "payload": {
            "tempo": 18,
            "max_erros": 1,
            "cards": [
                {"tipo": "Post", "texto": "Vídeo promete prova bombástica, mas não mostra fonte, data ou local verificável.", "confiavel": False, "explicacao": "Ausência de fonte e contexto é sinal de alerta."},
                {"tipo": "Notícia", "texto": "Matéria cita órgão oficial, data, link e explica como a informação foi verificada.", "confiavel": True, "explicacao": "Fontes verificáveis e contexto aumentam a confiabilidade."},
                {"tipo": "Imagem", "texto": "Foto de obra pública com mãos deformadas e texto ilegível na placa.", "confiavel": False, "explicacao": "Artefatos visuais podem indicar imagem sintética."},
                {"tipo": "Comunicado", "texto": "Proposta de governo publicada no site oficial com documento completo e dados.", "confiavel": True, "explicacao": "Canal oficial e documentação apoiam a verificação."},
            ],
        },
        "feedback_sucesso": "Boa análise! Checar fonte, contexto e sinais de manipulação ajuda a evitar desinformação.",
        "feedback_falha": "Alguns conteúdos enganosos passaram. Desconfie de ausência de fonte, pressa e artefatos estranhos.",
    },
    {
        "id": "NE3",
        "territorio": "Nordeste",
        "tipo": "QUIZ",
        "titulo": "Microdirecionamento com dados vazados",
        "contexto": "Consultores sugerem usar dados pessoais vazados para enviar mensagens políticas personalizadas explorando medos do eleitorado.",
        "opcoes": [
            "Aprovar, pois personalização aumenta a chance de voto.",
            "Recusar dados sem consentimento e seguir a LGPD e regras eleitorais.",
            "Usar os dados apenas em grupos pequenos para não chamar atenção.",
        ],
        "correta": 1,
        "feedback": "Uso de dados pessoais em campanhas exige base legal, consentimento e respeito à privacidade.",
    },
    {
        "id": "NE4",
        "territorio": "Nordeste",
        "tipo": "QUIZ",
        "titulo": "Selo de conteúdo sintético",
        "contexto": "Sua equipe quer publicar uma imagem gerada por IA para ilustrar uma proposta ainda não executada.",
        "opcoes": [
            "Publicar como se fosse foto real para parecer mais convincente.",
            "Rotular claramente como imagem gerada por IA e explicar que é ilustrativa.",
            "Remover metadados e deixar o público adivinhar.",
        ],
        "correta": 1,
        "feedback": "Rotular conteúdo sintético evita engano e fortalece a confiança na comunicação pública.",
    },
    {
        "id": "NE5",
        "territorio": "Nordeste",
        "tipo": "QUIZ",
        "titulo": "Inclusão digital nas escolas",
        "contexto": "Há proposta de levar ferramentas de IA para escolas públicas, mas sem formação docente nem política de privacidade.",
        "opcoes": [
            "Distribuir as ferramentas imediatamente e coletar dados dos alunos para melhorar o sistema.",
            "Investir em conectividade, formação docente, proteção de dados e avaliação pedagógica.",
            "Proibir qualquer uso de tecnologia digital na escola.",
        ],
        "correta": 1,
        "feedback": "Inclusão digital responsável combina acesso, formação humana e proteção de dados.",
    },

    # ==================== CENTRO-OESTE (5) ====================
    {
        "id": "CO1",
        "territorio": "Centro-Oeste",
        "tipo": "QUIZ",
        "titulo": "IA na previsão de safras",
        "contexto": "Pequenos produtores reclamam que plataformas de IA agrícola retêm dados das propriedades e cobram caro pelo acesso.",
        "opcoes": [
            "Apoiar modelos transparentes e garantir que produtores tenham controle sobre seus dados.",
            "Obrigar todos a usar uma única plataforma privada sem contrato claro.",
            "Impedir o uso de tecnologia no campo.",
        ],
        "correta": 0,
        "feedback": "Soberania de dados e transparência permitem que a IA beneficie produtores sem criar dependência abusiva.",
    },
    {
        "id": "CO2",
        "territorio": "Centro-Oeste",
        "tipo": "MINIGAME",
        "titulo": "Moderação de Live",
        "minigame_id": "moderacao",
        "contexto": "Durante uma live de campanha, mensagens reais e spam aparecem rapidamente. Aprove perguntas legítimas e bloqueie desinformação.",
        "payload": {
            "tempo": 15,
            "max_erros": 3,
            "mensagens": [
                {"texto": "Qual sua proposta para educação digital?", "fake": False},
                {"texto": "Clique aqui para ganhar Pix agora!!!", "fake": True},
                {"texto": "Como vai proteger dados dos cidadãos?", "fake": False},
            ],
        },
        "feedback_sucesso": "Você moderou a live com responsabilidade, priorizando participação real e barrando desinformação.",
        "feedback_falha": "A moderação falhou: muitos conteúdos problemáticos passaram ou perguntas reais foram bloqueadas.",
    },
    {
        "id": "CO3",
        "territorio": "Centro-Oeste",
        "tipo": "QUIZ",
        "titulo": "Reconhecimento facial em espaços públicos",
        "contexto": "Prefeituras pedem apoio para instalar câmeras com reconhecimento facial sem regras claras de uso e auditoria.",
        "opcoes": [
            "Liberar uso irrestrito para qualquer finalidade de segurança.",
            "Definir regras rígidas, transparência, auditoria e proibição de decisões automatizadas sem revisão.",
            "Vender os dados coletados para empresas financiarem o sistema.",
        ],
        "correta": 1,
        "feedback": "Tecnologias de vigilância exigem limites legais, transparência e proteção contra abusos e erros.",
    },
    {
        "id": "CO4",
        "territorio": "Centro-Oeste",
        "tipo": "QUIZ",
        "titulo": "Transparência em compras de IA",
        "contexto": "Um órgão público quer contratar um sistema de IA para triagem de benefícios sociais, mas o fornecedor não explica como o algoritmo decide.",
        "opcoes": [
            "Contratar mesmo sem explicação, desde que seja barato.",
            "Exigir avaliação de impacto, critérios auditáveis, explicabilidade e canal de recurso.",
            "Permitir que o fornecedor mude regras sem comunicação.",
        ],
        "correta": 1,
        "feedback": "Compras públicas de IA devem exigir transparência, auditoria e mecanismos de contestação.",
    },
    {
        "id": "CO5",
        "territorio": "Centro-Oeste",
        "tipo": "QUIZ",
        "titulo": "Pesquisa eleitoral manipulada",
        "contexto": "Circula um gráfico com percentuais que somam 134% e sem registro oficial.",
        "opcoes": [
            "Compartilhar o gráfico porque favorece sua campanha.",
            "Apontar inconsistências e orientar a checar fontes oficiais e registros.",
            "Criar outro gráfico falso para responder.",
        ],
        "correta": 1,
        "feedback": "Integridade eleitoral exige checar dados, fontes e registros antes de divulgar pesquisas.",
    },

    # ==================== SULDESTE (5) ====================
    {
        "id": "SE1",
        "territorio": "Suldeste",
        "tipo": "QUIZ",
        "titulo": "Deepfake no debate",
        "contexto": "Antes de um debate, surge um vídeo seu dizendo frases ofensivas. A boca está dessincronizada e a iluminação do rosto parece artificial.",
        "opcoes": [
            "Publicar evidências, acionar perícia e informar claramente que o conteúdo é suspeito.",
            "Responder com outro deepfake atacando o adversário.",
            "Ficar em silêncio até o fim da eleição.",
        ],
        "correta": 0,
        "feedback": "Resposta responsável a deepfakes combina evidência, denúncia e comunicação clara com o público.",
    },
    {
        "id": "SE2",
        "territorio": "Suldeste",
        "tipo": "MINIGAME",
        "titulo": "Captcha Anti-Bot",
        "minigame_id": "captcha",
        "contexto": "Comentários automatizados estão inundando sua publicação. Identifique os cartões suspeitos para proteger o debate.",
        "payload": {
            "tempo": 12,
            "instrucao": "Clique nos 4 cartões com sinais de conteúdo falso ou automatizado.",
            "itens": [
                {"rotulo": "Perfil sem foto e spam", "suspeito": True, "tipo": "robo_ia"},
                {"rotulo": "Moradora com dúvida real", "suspeito": False, "tipo": "pessoa_real"},
                {"rotulo": "Imagem com mãos estranhas", "suspeito": True, "tipo": "mao_ia"},
                {"rotulo": "Placa oficial legível", "suspeito": False, "tipo": "placa_real"},
                {"rotulo": "Texto repetido por bots", "suspeito": True, "tipo": "robo_ia"},
                {"rotulo": "Notícia com fonte verificada", "suspeito": False, "tipo": "pessoa_real"},
                {"rotulo": "Placa com letras impossíveis", "suspeito": True, "tipo": "placa_ia"},
                {"rotulo": "Pergunta de eleitor local", "suspeito": False, "tipo": "pessoa_real"},
                {"rotulo": "Foto jornalística checada", "suspeito": False, "tipo": "pessoa_real"},
            ],
        },
        "feedback_sucesso": "Você filtrou os sinais suspeitos! Moderar bots protege o debate democrático.",
        "feedback_falha": "Alguns sinais passaram. Bots e conteúdos sintéticos costumam repetir padrões e apresentar artefatos.",
    },
    {
        "id": "SE3",
        "territorio": "Suldeste",
        "tipo": "QUIZ",
        "titulo": "IA na triagem de currículos",
        "contexto": "Uma empresa parceira da campanha usa IA para filtrar currículos, mas o sistema reprova mais mulheres e pessoas negras.",
        "opcoes": [
            "Manter o sistema, pois ele é mais rápido.",
            "Suspender o uso, auditar viés, corrigir dados e garantir revisão humana.",
            "Esconder os resultados da auditoria para evitar críticas.",
        ],
        "correta": 1,
        "feedback": "Sistemas de IA podem reproduzir vieses históricos; auditoria e revisão humana são necessárias.",
    },
    {
        "id": "SE4",
        "territorio": "Suldeste",
        "tipo": "QUIZ",
        "titulo": "Vazamento de áudio fora de contexto",
        "contexto": "Um áudio editado por IA tira sua fala de contexto e viraliza como se fosse uma declaração recente.",
        "opcoes": [
            "Publicar o áudio completo, contexto e data original, com verificação técnica.",
            "Pedir que apoiadores ataquem quem compartilhou, sem explicar nada.",
            "Criar outro áudio manipulado para desviar o foco.",
        ],
        "correta": 0,
        "feedback": "Contextualizar e apresentar evidências reduz o impacto de manipulações e edições enganosas.",
    },
    {
        "id": "SE5",
        "territorio": "Suldeste",
        "tipo": "QUIZ",
        "titulo": "Anúncios políticos automatizados",
        "contexto": "Uma plataforma oferece otimizar anúncios políticos automaticamente, sem mostrar para quem os anúncios aparecem nem por quê.",
        "opcoes": [
            "Aceitar sem transparência, desde que aumente alcance.",
            "Exigir relatórios de segmentação, limites de uso de dados e prestação de contas.",
            "Usar contas falsas para ampliar os anúncios sem custo.",
        ],
        "correta": 1,
        "feedback": "Publicidade política com IA precisa de transparência, controle de dados e prestação de contas.",
    },

    # ==================== SUL (5) ====================
    {
        "id": "S1",
        "territorio": "Sul",
        "tipo": "QUIZ",
        "titulo": "Golpe com voz clonada",
        "contexto": "Eleitores recebem ligação com voz clonada pedindo doações urgentes via Pix para a campanha.",
        "opcoes": [
            "Ignorar, pois golpes digitais são responsabilidade apenas da vítima.",
            "Alertar o público, divulgar canais oficiais e orientar denúncia.",
            "Usar a mesma tática para arrecadar mais rápido.",
        ],
        "correta": 1,
        "feedback": "Campanhas responsáveis alertam sobre golpes, indicam canais oficiais e incentivam denúncia.",
    },
    {
        "id": "S2",
        "territorio": "Sul",
        "tipo": "MINIGAME",
        "titulo": "Fato ou Fake",
        "minigame_id": "fato_fake",
        "contexto": "Sua equipe de campanha recebeu conteúdos suspeitos. Classifique cada card antes que a desinformação se espalhe.",
        "payload": {
            "tempo": 18,
            "max_erros": 1,
            "cards": [
                {"tipo": "Áudio", "texto": "Mensagem de voz pede doação urgente por Pix, sem canal oficial e com tom de pressão.", "confiavel": False, "explicacao": "Urgência + canal não oficial é tática comum de golpe."},
                {"tipo": "Dados", "texto": "Gráfico apresenta fonte, metodologia e link para registro público verificável.", "confiavel": True, "explicacao": "Dados verificáveis devem ter fonte e metodologia."},
                {"tipo": "Publicação", "texto": "Perfil anônimo publica acusação grave sem prova e pede compartilhamento imediato.", "confiavel": False, "explicacao": "Acusação sem evidência e pressão por compartilhamento é suspeita."},
                {"tipo": "Nota", "texto": "Comunicado da campanha no canal oficial, com data e documento assinado.", "confiavel": True, "explicacao": "Canal oficial e documentação fortalecem a confiança."},
            ],
        },
        "feedback_sucesso": "Você classificou os conteúdos com cuidado. Verificar antes de compartilhar protege o debate público.",
        "feedback_falha": "Alguns conteúdos enganosos foram aceitos. Sempre confira canal, fonte e evidências.",
    },
    {
        "id": "S3",
        "territorio": "Sul",
        "tipo": "QUIZ",
        "titulo": "IA na triagem de saúde",
        "contexto": "Um sistema de IA prioriza atendimentos, mas erra mais com idosos e populações periféricas.",
        "opcoes": [
            "Implementar mesmo com erros, pois reduz filas.",
            "Auditar o sistema, corrigir vieses e manter decisão final com profissionais de saúde.",
            "Ocultar os erros para não atrasar a implantação.",
        ],
        "correta": 1,
        "feedback": "Na saúde, IA deve ser auditada e supervisionada por humanos, especialmente quando afeta grupos vulneráveis.",
    },
    {
        "id": "S4",
        "territorio": "Sul",
        "tipo": "QUIZ",
        "titulo": "Automação e trabalho",
        "contexto": "A adoção de IA em indústrias locais gera medo de desemprego. Sua campanha precisa apresentar proposta.",
        "opcoes": [
            "Ignorar o impacto social, pois tecnologia sempre substitui pessoas.",
            "Criar requalificação profissional, transição justa e incentivos à inovação responsável.",
            "Proibir toda automação no setor produtivo.",
        ],
        "correta": 1,
        "feedback": "Uso responsável de IA inclui planejar impactos no trabalho e investir em requalificação.",
    },
    {
        "id": "S5",
        "territorio": "Sul",
        "tipo": "QUIZ",
        "titulo": "Transparência algorítmica",
        "contexto": "Um sistema automatizado usado por órgão público nega benefício a cidadãos sem explicar o motivo.",
        "opcoes": [
            "Manter o sistema opaco para evitar contestações.",
            "Garantir explicação da decisão, revisão humana e canal de recurso.",
            "Substituir toda decisão por sorteio.",
        ],
        "correta": 1,
        "feedback": "Decisões automatizadas que afetam direitos devem ser explicáveis e passíveis de revisão.",
    },
]


def validar_missoes(total_esperado, territorios_esperados):
    """Valida integridade básica do catálogo de missões."""
    ids = [m["id"] for m in MISSOES]
    if len(ids) != len(set(ids)):
        raise ValueError("IDs de missão duplicados")
    if len(MISSOES) != total_esperado:
        raise ValueError(f"Esperadas {total_esperado} missões, obtidas {len(MISSOES)}")
    contagem = {t: 0 for t in territorios_esperados}
    for m in MISSOES:
        terr = m.get("territorio")
        if terr not in contagem:
            raise ValueError(f"Território inválido: {terr}")
        contagem[terr] += 1
        tipo = m.get("tipo")
        if tipo == "QUIZ":
            if not m.get("opcoes") or "correta" not in m:
                raise ValueError(f"Quiz inválido: {m.get('id')}")
        elif tipo == "MINIGAME":
            if not m.get("minigame_id") or "payload" not in m:
                raise ValueError(f"Minigame inválido: {m.get('id')}")
        else:
            raise ValueError(f"Tipo inválido: {tipo}")
    return contagem
