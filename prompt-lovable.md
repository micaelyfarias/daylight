Crie o Daylight, um app de planner/agenda completo para mulheres (faculdade, trabalho, estágio, rotina puxada). Nome: Daylight. Slogan: "Sua vida, seus planos, seu universo." Rodapé: "Uma criação de Maria Micaely Farias de Araújo". Todo o app em português do Brasil.

O arquivo anexo miora-prototipo.html é o protótipo funcional: siga as mesmas telas, textos, funções e o mesmo visual. Ele guarda tudo em localStorage; aqui cada coisa vira tabela no banco, por usuária.

IMPORTANTE, ISOLAMENTO: este é um projeto totalmente separado. Use um banco NOVO do Lovable Cloud só para o Daylight. Não conecte nem reutilize nenhum Supabase, banco, tabela ou conector do projeto "Central DPO Externo" nem de outro projeto.

VISUAL (igual ao protótipo): rosa empoeirado #d9849b, blush #fbe6ec, malva #7a4858, prata #9d9196, tinta #4f3740. Títulos em Playfair Display itálico, interface em Jost, texto em Nunito. Fundo de bolinhas suaves, cards com fita adesiva (washi tape) e sombra deslocada, globo espelhado (disco ball), laço de fita rosa, estrelas com glitter, topo com borda ondulada (scallop). Vibe coquette / "Lucky girl", nada clean. Modo escuro em malva escuro. A usuária escolhe o tom de rosa (Rosé, Blush, Malva, Lavanda) e a estampa (bolinhas, xadrez, listras, liso).

LOGIN E CONTAS: cadastro e login com e-mail e senha, login com Google e recuperação de senha. Perfil com nome, data de nascimento, palavra do ano, tom, estampa e nome da mascote. Todas as tabelas com RLS: cada usuária só vê os próprios dados.

APP PARA CELULAR (PWA instalável): manifest com nome Daylight, ícones (globo espelhado com laço em fundo rosa), theme color #d9849b, service worker para funcionar offline e as meta tags da Apple para "Adicionar à Tela de Início" no iPhone. Navegação inferior no celular (Hoje, Agenda, Tarefas, Eu, Mais) e menu lateral agrupado no computador (meu dia, eu, vida, sonhos).

BOAS-VINDAS (5 passos depois do cadastro, botões Voltar, Pular e Continuar): "Oi! Bem-vinda ao Daylight. Vamos deixar sua agenda com a sua cara. São 5 passos rápidos. Quanto mais você contar, mais o painel trabalha por você. Dá para mudar tudo depois." Passos: nome e aniversário; palavra para 2027; hábitos (até 10, com sugestões); ciclo menstrual; 3 metas para 2027; tom e estampa.

MASCOTE: calopsita fofa (cinza, cabeça amarela, bochecha laranja, topete) usando cachecol rosa, chamada Mimi por padrão (nome editável). Fica no canto da tela com um balão de dicas que mudam conforme a rotina: água, remédio atrasado, conta vencendo, prova chegando, tarefa prioritária, fase do ciclo, humor, treino da semana, diário à noite e sono. Tocar nela mostra a próxima dica.

TELAS / FUNÇÕES (como no protótipo):
- Painel: palavra do ano, data, fase da lua, signo, dia do ciclo, top 3 tarefas, lembretes de hoje, próximos compromissos, humor rápido, copos de água, hábitos, provas, dinheiro do mês, metas e o botão "Organiza meu dia" (IA monta um plano do dia).
- Tarefas com categorias (Faculdade, Trabalho, Estágio, Casa, Eu), data (hoje, amanhã, sem data) e estrela de prioridade.
- Agenda mensal com compromissos Pessoal e Trabalho.
- Lembretes: remédios com horário diário (marcar "tomei") e contas a pagar (mensais ou únicas, com status de vencimento).
- Foco: cronômetro pomodoro 25/50 min e pausas 5/15, com minutos por dia.
- Autocuidado: água, sono, skincare da manhã e da noite.
- Treinos: tipo, minutos, intensidade, anotação, meta semanal e gráfico de 7 dias.
- Humor e diário: 5 humores, 3 coisas boas do dia, texto livre e mosaico de 28 dias.
- Hábitos: grade de 7 dias e sequência de dias seguidos.
- Ciclo: dia e fase, previsão da próxima menstruação, janela fértil e ovulação no calendário, sintomas e aviso de que não é método contraceptivo.
- Signo: signo calculado pelo aniversário, horóscopo do dia (amor, estudos/trabalho, bem-estar, dinheiro), lua de hoje, número e cor da sorte, compatibilidade e um botão para um horóscopo personalizado por IA, sempre marcado como entretenimento.
- Estudos: matérias com cor, provas e entregas com contagem regressiva, grade semanal de aulas.
- Finanças: entradas, gastos por categoria, limite do mês e caixinhas de sonho.
- Compras: listas de mercado, farmácia e beleza, casa e desejos.
- Livros e séries: quero, em andamento, terminei, com nota em estrelas.
- Metas 2027 por área da vida, com progresso.
- Vision Board: upload de fotos (Storage) e colagem automática estilo polaroid, junto com a palavra e as metas.
- Wallpapers: coleções geradas em canvas por estilo, que a usuária escolhe (Coquette, Disco e brilho, Clean girl, Dark feminine, Cottagecore, Astral, Café e livros, Verão), mais a coleção do mês (Natal, Carnaval, Festa junina, Outubro rosa etc.). Modelos Centro, Padrão, Editorial, Calendário do mês e Colagem, em 3 formatos: tela de bloqueio 1080x2340 (topo livre para o relógio), stories 1080x1920 e post 1080x1350. Inclua também os modelos personalizados (Lucky Girl, Laço e palavra, Signo, Lua, Frase, Metas, Vision Board), o botão "Gerar novos" e o download.
- Cronograma de estudos com 3 modos: ENEM (matérias com peso e assuntos que mais caem), Concurso (a usuária escreve o concurso e a IA monta matérias, pesos e assuntos com base em editais e provas anteriores, com aviso para conferir o edital oficial) e Faculdade (curso/período e disciplinas). Usa horas por dia, horário de início, dias da semana e data da prova com contagem regressiva. Blocos de 50 minutos, cada um com o próximo assunto, marcar como feito e progresso da semana.
- Cronograma capilar: tipo de cabelo, dias de lavagem e ciclo de 4 semanas de hidratação, nutrição e reconstrução, com a etapa de cada dia e explicação.
- Senha do app: PIN de 4 números pedido ao abrir o app e depois de 2 minutos fora dele, além do login.
- Termos de uso e Política de privacidade em linguagem simples (veja o protótipo), com aceite no cadastro e links no rodapé e em Ajustes. Ajuste o texto para esta versão com servidor: os dados ficam no banco com RLS, não são vendidos nem compartilhados, e a criadora não lê os registros das usuárias. Inclua os direitos da LGPD (ver, corrigir, exportar e excluir a conta e os dados) e os dados sensíveis (ciclo e saúde).

NOVAS FUNÇÕES (não estão no protótipo):
- Cardápio da semana que gera a lista de compras.
- Checklist de viagem e de mala.
- Datas especiais: aniversários e presentes para comprar.
- Contatos importantes (médica, faculdade, trabalho).
- Modo "semana de provas", que destaca estudos e foco no painel.
- Desafios de 21 dias.
- Retrospectiva do mês: humor, hábitos, treinos, foco e quanto economizou.
- Conquistas e adesivos desbloqueáveis.

GOOGLE AGENDA: em cada compromisso, remédio (repetição diária), conta (repetição mensal) e prova, um botão "Adicionar ao Google Agenda" com link de template do calendar.google.com (action=TEMPLATE e recur RRULE). Deixe a arquitetura pronta para depois sincronizar a agenda Google de cada usuária com OAuth.

IA: use o AI Gateway do Lovable para "Organiza meu dia" e para o horóscopo personalizado. Respostas curtas em português, sem emojis.

Se não couber tudo de uma vez, priorize nesta ordem: login + perfil + boas-vindas + visual + PWA, depois Painel, Tarefas, Agenda, Lembretes, Mascote, depois o resto.

## Novidades (dezembro de 2026) — também implementar, igual ao protótipo
- **Revisão espaçada (Estudos):** a usuária anota matéria + assunto + data; o app agenda 5 revisões (1, 3, 7, 15 e 30 dias). Botões "Revisei" (vai para a próxima) e "Esqueci" (recomeça). Ao concluir um bloco do cronograma, as revisões daquele assunto são criadas sozinhas. Notificação push no dia da revisão e link para o Google Agenda.
- **Lembrete de horário de estudo:** evento semanal recorrente no Google Agenda nos dias e horário do cronograma.
- **Treinos:** divisões (A, B, C... com modelo ABC pronto), exercícios com séries, repetições e kg; histórico; gráfico de evolução da carga por exercício; aviso com confete a cada recorde batido.
- **Cardápio da semana:** grade 7 dias × café/almoço/lanche/jantar, banco de refeições + receitas próprias com ingredientes; "Gerar lista de compras" soma ingredientes e manda para a lista Mercado separada por seção do mercado.
- **Planner de férias:** datas e contagem regressiva, metas por área, bucket list com comemoração (confete) a cada item, botão "descansei sem culpa".
- **Livros:** meta de leitura do ano, páginas lidas com barra de progresso, indicações por gênero (+ IA), busca de livro com links para Amazon, Kindle, Estante Virtual, Mercado Livre e Google Shopping (sem preço em tempo real).
- **Anticoncepcional e cuidados (Ciclo):** pílula (horário, cartela 21+7, 24+4 ou contínua, "tomei hoje", sequência, lembrete diário), DIU de cobre/hormonal e implante (validade e lembrete de troca), injeção mensal/trimestral, anel, adesivo, camisinha. Cuidados da mulher: ginecologista, preventivo, autoexame das mamas, exames de sangue, dentista, com "fiz hoje" e próxima data. Textos com aviso de que não substituem orientação médica. Dados sensíveis (LGPD).
- **Mascotes:** calopsita, gatinha, cachorrinho, oncinha e coelhinha, todos com cachecol rosa; a usuária escolhe e dá o nome.
- **Carreira:** profissão atual e dos sonhos, área detectada automaticamente, lista de plataformas com cursos gratuitos com certificado (Fundação Bradesco, MEC Aprenda Mais, ENAP, Sebrae, UNA-SUS, Microsoft Learn, Cisco, HubSpot, FGV, AVAMEC, Saberes/Senado, Senac), busca de mais cursos, plano de carreira com IA e controle "Meus cursos" com horas e certificado.
- **Contato:** e-mail de contato da criadora nos Termos e na Política (a definir).
- **Finanças completas:** compras parceladas (parcela k de N entra sozinha em cada mês, aviso "quase acabando"), assinaturas (total por mês e por ano, lembrete mensal), orçamento pela renda com % por área (moradia, mercado, transporte, lanches, lazer, beleza, saúde/estudos, guardar) comparando com o gasto real, "fazer o dinheiro render" (banco que usa + dica + simulador conta parada × poupança × CDB 100% CDI com IR), dicas financeiras e cursos gratuitos (B3 Educação, Banco Central, CVM, Tesouro Direto, Fundação Bradesco, FGV).
- **Produtos acabando** (Autocuidado): data em que abriu + duração, aviso quando faltam 7 dias, botão para pôr na lista de compras.
- **Modo semana de provas:** esconde todas as abas menos Painel, Tarefas, Agenda, Lembretes, Foco e Estudos.
- **Meu jeito de estudar:** preferências e dificuldades → métodos sugeridos (Pomodoro, Feynman, flashcards, mapas mentais, questões...), canais do YouTube por objetivo (ENEM, concurso, faculdade), cursinhos e aulas gratuitas, rotina com IA.
- **Retrospectiva do mês** (Diário): humor do mês, dias de diário, hábitos, treinos, livros, quanto sobrou, pote da gratidão e texto com IA.
- **Mais mascotes:** borboleta, ursinha, panda, raposinha, pinguim e unicórnio (11 no total).
- **Mini eu (criador de mascote):** além dos 11 mascotes, a usuária monta uma bonequinha com as características dela: cor da pele (6 tons), cabelo (liso longo, liso curto, ondulado, cacheado, crespo/black power, tranças, rabo de cavalo, coque, raspado), cor do cabelo, cor dos olhos, roupa (vestido, blusinha e saia, moletom, jaqueta jeans, blazer, academia), cor da roupa e detalhes (óculos, laço, sardas, brincos, cachecol). Prévia ao vivo e botão "Surpresa".

## Atualização de nome e personalização
- **O nome do sistema agora é Daylight** (no lugar de MIORA) em tudo: título, logo, ícone, Termos e Política. Assinatura: "Uma criação de Maria Micaely Farias de Araújo".
- **Aba Música:** artistas favoritos da usuária com links para Spotify, YouTube Music, Deezer e Apple Music; "música do dia" sorteada entre os artistas dela; playlists por momento (foco, treino, relaxar, dormir...). Conectar a conta do Spotify (Spotify Web API com OAuth) para tocar dentro do app. Atenção: o Spotify só libera o app para o público depois de aprovação deles.
- **Temas de cor:** Rosa original, Daylight (pôr do sol), Lilás sonhador, Céu azul, Floresta, Cereja e Meia-noite (escuro).
- Nos Termos: o Daylight não tem ligação oficial com nenhum artista, gravadora ou plataforma de música. Não usar fotos, letras nem logos de artistas.
- **Foco** fica dentro de Estudos, com alarme sonoro (sininho, alarme, passarinhos), vibração e notificação.

## Hora de dormir (Autocuidado)
- Card "Hora de dormir": horário de dormir, horário de acordar e "me avisar" (na hora, 15, 30 ou 60 min antes).
- Mostra quantas horas de sono isso dá, com dica (ideal 7 a 9 h).
- No horário, notificação push no celular + som + vibração: "Hora de dormir! Descansa, você merece 🌙" (ou "Daqui a X minutos é hora de dormir...").
- Mascote dá dica de desacelerar perto da hora. Botão para criar o lembrete diário no Google Agenda.

## Mascote: reage a cada ação (não dá dicas aleatórias)
- Cada ação gera uma fala própria: copo d'água (contagem/meta), humor (resposta para cada humor), hábito (dias seguidos / todos feitos), tarefa concluída (quantas faltam / prioridade), remédio tomado, conta paga, revisão feita (próxima em X dias), novo recorde no treino, pílula, diário, gratidão, cadastro de remédio/conta/hábito/compromisso, bloco de estudo, skincare, cronograma capilar, férias.
- Lembretes de horário (remédio, dormir, fim do foco) também saem na fala da mascote.
- Tocar na mascote mostra só o que importa agora, em ordem de prioridade (remédio atrasado, conta vencendo, revisões, hora de dormir, pílula...); tocar de novo passa para o próximo lembrete. Se nada estiver pendente, mostra o resumo do que a pessoa já fez hoje.
