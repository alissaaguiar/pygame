def salvar_recorde(caminho_arquivo, pontuacao):
    """Salva a pontuação recorde em arquivo texto."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))


def carregar_recorde(caminho_arquivo):
    """Carrega o recorde salvo; retorna 0 se não existir valor válido."""
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if conteudo == "":
                return 0

            return int(conteudo)

    except FileNotFoundError:
        return 0
    
DISTRIBUICAO_TERRITORIOS = {
    "Norte": {"qtd": 4, "pos": (150, 230), "cor": (76, 175, 160)},
    "Nordeste":{"qtd": 6, "pos": (450, 230), "cor": (135, 175, 160)},
    "Sul":   {"qtd": 4, "pos": (290, 480), "cor": (235, 130, 65)},
    "Suldeste": {"qtd": 6, "pos": (400, 350), "cor": (225, 180, 75)},
    "Centro-Oeste": {"qtd": 5, "pos": (200, 350), "cor": (120, 150, 220)},
}

MISSOES = [
    # ==================== NORTE (4 missões) ====================
    {
        "id": "N1",
        "territorio": "Norte",
        "tipo": "REDE SOCIAL",
        "titulo": "Vídeo viral na Amazônia",
        "contexto": "Um vídeo mostra você supostamente prometendo fechar reservas ambientais. O áudio tem pausas robóticas e a boca dessincroniza.",
        "opcoes": [
            "Publicar nota técnica apontando sinais de deepfake e mostrar a gravação original.",
            "Criar outro vídeo falso do adversário para equilibrar a disputa nas redes.",
            "Ignorar o assunto e apagar comentários que perguntam sobre o vídeo."
        ],
        "correta": 0,
        "feedback": "Transparência e provas verificáveis combatem a desinformação sem escalar o uso antiético de IA."
    },
    {
        "id": "N2",
        "territorio": "Norte",
        "tipo": "PROPOSTA DE GOVERNO",
        "titulo": "Monitoramento por drones e IA",
        "contexto": "Sua equipe propõe usar IA para detectar desmatamento ilegal, mas o sistema pode gerar falsos positivos em áreas indígenas.",
        "opcoes": [
            "Aplicar multas automáticas pela IA sem revisão humana para ganhar agilidade.",
            "Exigir auditoria independente e validação por agentes locais antes de qualquer sanção.",
            "Usar o sistema apenas em áreas sem moradores para evitar erros."
        ],
        "correta": 1,
        "feedback": "Sistemas de decisão pública precisam de supervisão humana e auditoria contra vieses."
    },
    {
        "id": "N3",
        "territorio": "Norte",
        "tipo": "ANÁLISE DE CONTEÚDO",
        "titulo": "Imagem suspeita de enchente",
        "contexto": "Uma foto de uma ponte destruída circula no WhatsApp. Ao ampliar, as placas têm letras ilegíveis e pessoas têm mãos deformadas.",
        "opcoes": [
            "Compartilhar urgentemente cobrando o atual governo antes que outros façam.",
            "Alertar que a imagem apresenta artefatos típicos de geração sintética e checar a Defesa Civil.",
            "Pedir que eleitores enviem dinheiro via Pix para a reconstrução imediata."
        ],
        "correta": 1,
        "feedback": "Checar fontes oficiais e identificar falhas visuais evita pânico causado por imagens sintéticas."
    },
    {
        "id": "N4",
        "territorio": "Norte",
        "tipo": "DEBATE ELEITORAL",
        "titulo": "Conectividade e soberania de dados",
        "contexto": "No debate regional, perguntam como expandir o acesso à IA nas escolas públicas do Norte.",
        "opcoes": [
            "Distribuir ferramentas gratuitas em troca dos dados pessoais dos alunos para empresas.",
            "Investir em infraestrutura, formação docente e proteção de dados de crianças e adolescentes.",
            "Substituir professores de áreas remotas integralmente por chatbots."
        ],
        "correta": 1,
        "feedback": "Inclusão digital responsável exige proteção de dados (LGPD) e apoio aos educadores."
    },
    
    # ==================== NORDESTE (4 missões) ====================
        {
            "id": "ND1",
            "territorio": "Nordeste",
            "tipo": "REDE SOCIAL",
            "titulo": "Vídeo viral na Amazônia",
            "contexto": "Um vídeo mostra você supostamente prometendo fechar reservas ambientais. O áudio tem pausas robóticas e a boca dessincroniza.",
            "opcoes": [
                "Publicar nota técnica apontando sinais de deepfake e mostrar a gravação original.",
                "Criar outro vídeo falso do adversário para equilibrar a disputa nas redes.",
                "Ignorar o assunto e apagar comentários que perguntam sobre o vídeo."
            ],
            "correta": 0,
            "feedback": "Transparência e provas verificáveis combatem a desinformação sem escalar o uso antiético de IA."
        },
        
    # ==================== SUL (5 missões) ====================
    {
        "id": "S1",
        "territorio": "Sul",
        "tipo": "PROPOSTA DE GOVERNO",
        "titulo": "IA na triagem do SUS",
        "contexto": "Hospitais querem usar algoritmos para priorizar filas de atendimento. Estudos mostram que o modelo subestima dor em grupos minoritários.",
        "opcoes": [
            "Implementar o sistema imediatamente porque reduz o tempo médio de espera.",
            "Auditar a base de dados, corrigir vieses históricos e manter decisão final com médicos.",
            "Manter o algoritmo em segredo comercial para evitar críticas da oposição."
        ],
        "correta": 1,
        "feedback": "Algoritmos na saúde exigem mitigação de viés, transparência e decisão clínica humana."
    },
    {
        "id": "S2",
        "territorio": "Sul",
        "tipo": "REDE SOCIAL",
        "titulo": "Impulsionamento com robôs",
        "contexto": "Um marqueteiro oferece 10 mil contas automatizadas para simular apoio popular às suas propostas no Sul.",
        "opcoes": [
            "Aceitar apenas na semana da eleição para não deixar rastros.",
            "Recusar a oferta e identificar claramente qualquer conteúdo gerado por IA na campanha.",
            "Usar os robôs apenas para responder dúvidas técnicas sobre o plano de governo."
        ],
        "correta": 1,
        "feedback": "O uso de redes de bots manipula o debate democrático e viola regras eleitorais."
    },
    {
        "id": "S3",
        "territorio": "Sul",
        "tipo": "ANÁLISE DE CONTEÚDO",
        "titulo": "Áudio vazado de reunião",
        "contexto": "Surge um áudio de 12 segundos com sua voz criticando cooperativas agrícolas. O tom é monótono e sem ruído ambiente.",
        "opcoes": [
            "Submeter o arquivo à perícia técnica e explicar o contexto aos representantes do setor.",
            "Acusar a imprensa local de conspiração sem apresentar evidências.",
            "Gravar um pedido de desculpas assumindo o áudio para encerrar o assunto."
        ],
        "correta": 0,
        "feedback": "Clonagem de voz é comum em campanhas; verificação pericial e diálogo direto preservam a credibilidade."
    },
    {
        "id": "S4",
        "territorio": "Sul",
        "tipo": "DEBATE ELEITORAL",
        "titulo": "Automação na indústria",
        "contexto": "Trabalhadores temem demissões em massa com a adoção de robótica e IA nas fábricas.",
        "opcoes": [
            "Proibir qualquer uso de inteligência artificial no setor industrial brasileiro.",
            "Criar programas de requalificação profissional e incentivos à transição justa.",
            "Afirmar que a tecnologia não afeta empregos e dispensar políticas públicas."
        ],
        "correta": 1,
        "feedback": "Políticas de requalificação equilibram inovação tecnológica com proteção social."
    },
    {
        "id": "S5",
        "territorio": "Sul",
        "tipo": "PROPOSTA DE GOVERNO",
        "titulo": "Reconhecimento facial na segurança",
        "contexto": "Prefeituras pedem verba federal para câmeras de reconhecimento facial em tempo real nas ruas.",
        "opcoes": [
            "Liberar sem restrições para qualquer abordagem policial imediata.",
            "Estabelecer regras rígidas de privacidade, transparência e proibição de prisão apenas por alerta do algoritmo.",
            "Vender as imagens coletadas para seguradoras financiarem o projeto."
        ],
        "correta": 1,
        "feedback": "O reconhecimento facial tem altas taxas de erro e exige salvaguardas legais contra abordagens injustas."
    },

    # ==================== SULDESTE (5 missões) ====================
    {
        "id": "SD1",
        "territorio": "Suldeste",
        "tipo": "REDE SOCIAL",
        "titulo": "Santinho digital com IA",
        "contexto": "Sua equipe criou imagens artísticas com IA mostrando você inaugurando obras que ainda não existem.",
        "opcoes": [
            "Publicar como se fossem fotos reais para mostrar capacidade de realização.",
            "Rotular explicitamente como 'Imagem ilustrativa gerada por IA' e detalhar o projeto.",
            "Remover os metadados do arquivo para ninguém descobrir que foi feito por IA."
        ],
        "correta": 1,
        "feedback": "A rotulagem clara de conteúdos sintéticos é um princípio básico de integridade eleitoral."
    },
    {
        "id": "SD2",
        "territorio": "Suldeste",
        "tipo": "ANÁLISE DE CONTEÚDO",
        "titulo": "Notícia sobre fim de benefício",
        "contexto": "Um site desconhecido publica um texto perfeito gramaticalmente afirmando que programas sociais serão cortados, sem citar fontes ou autor.",
        "opcoes": [
            "Desmentir com links oficiais e explicar como identificar notícias fabricadas em massa.",
            "Reescrever a notícia usando outra IA para culpar o partido adversário.",
            "Compartilhar o link perguntando 'Será verdade?' para gerar engajamento."
        ],
        "correta": 0,
        "feedback": "Textos plausíveis sem fontes verificáveis são típicos de desinformação automatizada."
    },
    {
        "id": "SD3",
        "territorio": "Suldeste",
        "tipo": "PROPOSTA DE GOVERNO",
        "titulo": "Crédito e análise algorítmica",
        "contexto": "Bancos públicos querem usar IA para aprovar microcrédito, mas cidadãos reprovados não recebem explicação.",
        "opcoes": [
            "Garantir o direito à explicação e revisão humana para decisões automatizadas que afetem direitos.",
            "Manter os critérios opacos para evitar que as pessoas tentem burlar o sistema.",
            "Usar postagens em redes sociais dos cidadãos como critério principal de crédito."
        ],
        "correta": 0,
        "feedback": "A explicabilidade algorítmica é um direito previsto na LGPD para decisões automatizadas."
    },
    {
        "id": "SD4",
        "territorio": "Suldeste",
        "tipo": "DEBATE ELEITORAL",
        "titulo": "Direitos autorais e artistas",
        "contexto": "Músicos e ilustradores questionam o treinamento de modelos de IA usando obras brasileiras sem autorização.",
        "opcoes": [
            "Defender transparência sobre bases de treinamento, consentimento e remuneração justa aos criadores.",
            "Declarar que tudo que está na internet pertence livremente às empresas de tecnologia.",
            "Banir softwares de edição digital no país."
        ],
        "correta": 0,
        "feedback": "Governança responsável de IA busca equilíbrio entre inovação e direitos autorais."
    },
    {
        "id": "SD5",
        "territorio": "Suldeste",
        "tipo": "REDE SOCIAL",
        "titulo": "Microdirecionamento político",
        "contexto": "Consultores sugerem usar dados vazados de eleitores para enviar mensagens personalizadas explorando medos específicos.",
        "opcoes": [
            "Aprovar a estratégia, pois aumenta a taxa de conversão de votos.",
            "Proibir o uso de dados pessoais obtidos sem consentimento e respeitar a LGPD.",
            "Usar os dados apenas para eleitores indecisos."
        ],
        "correta": 1,
        "feedback": "O tratamento irregular de dados pessoais viola a privacidade e a legislação eleitoral."
    },

    # ==================== CENTRO-OESTE (6 missões) ====================
    {
        "id": "CO1",
        "territorio": "Centro-Oeste",
        "tipo": "PROPOSTA DE GOVERNO",
        "titulo": "IA na previsão de safras",
        "contexto": "Pequenos produtores reclamam que plataformas de IA agrícola favorecem apenas grandes propriedades e prendem dados dos agricultores.",
        "opcoes": [
            "Apoiar modelos abertos e garantir que o produtor seja dono dos dados gerados em sua terra.",
            "Obrigar pequenos produtores a contratar plataformas privadas estrangeiras.",
            "Suspender pesquisas públicas sobre tecnologia no campo."
        ],
        "correta": 0,
        "feedback": "Soberania de dados e soluções acessíveis democratizam os benefícios da IA no campo."
    },
    {
        "id": "CO2",
        "territorio": "Centro-Oeste",
        "tipo": "ANÁLISE DE CONTEÚDO",
        "titulo": "Pesquisa eleitoral fabricada",
        "contexto": "Circula um gráfico atribuído a um instituto famoso com números impossíveis que somam 134% e fonte tipográfica distorcida.",
        "opcoes": [
            "Publicar o gráfico comemorando a liderança falsa.",
            "Apontar as inconsistências matemáticas e indicar o registro oficial no TSE.",
            "Alterar os números no editor de imagem para favorecer sua candidatura."
        ],
        "correta": 1,
        "feedback": "Conferir dados brutos e registros oficiais desmonta gráficos manipulados."
    },
    {
        "id": "CO3",
        "territorio": "Centro-Oeste",
        "tipo": "DEBATE ELEITORAL",
        "titulo": "Consumo de água e energia",
        "contexto": "Comunidades locais questionam a instalação de grandes data centers de IA em região com escassez hídrica.",
        "opcoes": [
            "Exigir licenciamento ambiental rigoroso, eficiência energética e reuso de água.",
            "Isentar data centers de regras ambientais para atrair investimentos rápidos.",
            "Negar que servidores de IA consumam energia ou água."
        ],
        "correta": 0,
        "feedback": "Sustentabilidade ambiental é parte essencial da governança de infraestrutura de IA."
    },
    {
        "id": "CO4",
        "territorio": "Centro-Oeste",
        "tipo": "REDE SOCIAL",
        "titulo": "Chatbot oficial da campanha",
        "contexto": "Sua equipe lançou um chatbot para responder dúvidas sobre seu plano de governo, mas ele começou a inventar propostas inexistentes.",
        "opcoes": [
            "Deixar no ar porque respostas criativas atraem curiosos.",
            "Restringir o bot aos documentos oficiais, avisar que é uma IA e incluir revisão humana.",
            "Culpar os usuários por fazerem perguntas difíceis ao sistema."
        ],
        "correta": 1,
        "feedback": "Mitigar 'alucinações' com bases verificadas e transparência evita compromissos falsos."
    },
    {
        "id": "CO5",
        "territorio": "Centro-Oeste",
        "tipo": "PROPOSTA DE GOVERNO",
        "titulo": "Compras públicas de algoritmos",
        "contexto": "Ministérios querem contratar softwares de IA para análise de benefícios sociais.",
        "opcoes": [
            "Exigir avaliação de impacto algorítmico, código auditável e transparência nos editais.",
            "Contratar o sistema mais barato sem avaliar critérios de discriminação.",
            "Permitir que o fornecedor altere as regras do benefício sem avisar o governo."
        ],
        "correta": 0,
        "feedback": "Avaliações de impacto algorítmico previnem exclusões injustas em políticas públicas."
    },
    {
        "id": "CO6",
        "territorio": "Centro-Oeste",
        "tipo": "DEBATE ELEITORAL",
        "titulo": "Marco regulatório da IA",
        "contexto": "Na pergunta final do debate, pedem sua visão geral sobre regulação de Inteligência Artificial no Brasil.",
        "opcoes": [
            "Regulação baseada em risco: incentivar inovação segura e proteger direitos fundamentais.",
            "Deixar o setor sem nenhuma lei ou fiscalização por 20 anos.",
            "Centralizar todo desenvolvimento de IA exclusivamente em um órgão estatal."
        ],
        "correta": 0,
        "feedback": "A abordagem baseada em risco protege o cidadão sem travar o desenvolvimento científico."
    },
]