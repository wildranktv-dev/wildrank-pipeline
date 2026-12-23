# Caça-falhas — 23/12/2026 (15:23)

**Resumo:** nenhuma falha crítica. Os dois canais estão cobertos: Quem Venceria? até 26/12 18:00 e Geladeira até 24/12 21:00 (25/12 fica com a rodada das 04:37 de amanhã, como de costume). Corrigi uma falha média: o 1º comentário do capítulo 12 da Ceia (hoje 18:00) repetia o molde "Na sua família..." pela 2ª vez seguida. Ficam pendentes duas falhas baixas, para a produção do Quem Venceria? e para o Revisor.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 22/12 15:20) | ok | 59 execuções: duel 2, episode2d 8, geladeira-views 23, localize 23 e search-terms 1, todas com sucesso. Houve 2 episode2d cancelados (04:52 e 05:04 BRT, ids 51280396863 e 51282414313): o runner travou no passo de apt e a própria produção cancelou e disparou de novo (relatório da Geladeira de hoje). Os renders finais do ep60–62 deram certo. Nada a refazer |
| Horários, Quem Venceria? (23 a 26/12) | ok | 12:00 e 18:00 preenchidos nos 4 dias, um post público por horário, todos FILM_ANIMATION e sem "feito para crianças". Os 2 rascunhos antigos em inglês continuam rascunho e privados, sem ocupar horário (intocados) |
| Horários, Geladeira (23 a 24/12) | ok | 12:00, 18:00 e 21:00 preenchidos nos 2 dias, públicos, COMEDY, sem duplicado. 25/12 vazio, o que é normal: a produção de 24/12 às 04:37 preenche (e a coletânea vai às 16:00) |
| Publicados hoje | ok | QV 12:00 (orca vs tubarão-branco) e Geladeira 12:00 (foto de Natal) com status PUBLISHED, sem ERROR |
| Arquivos de mídia | parcial | static.metricool.com continua bloqueado pela rede desta sessão (403 do proxy, igual a ontem). Conferi os arquivos dos releases que amostrei: ep62 tem 11,8 MB e qv06 8,0 MB, e os dois abrem no ffprobe com vídeo e áudio |
| Títulos (≤ 100 e TÍTULOS E FORMATO) | ok | QV: 55 a 79 caracteres. A fórmula exata "A vs B: quem venceria?" aparece 1 vez em 8 (qv07), e os dois "A vs B: ..." (24/12 12:00 e 25/12 12:00) não ficam seguidos (entre eles está a pergunta do qv08). Geladeira: 54 a 88 caracteres, com 6 estruturas diferentes |
| Descrições | ok | As 8 do QV têm "Os fatos", fontes e a linha das vozes de IA. As 6 da Geladeira têm a linha das vozes de IA |
| Métricas atualizadas | ok | hootzip_velocity.csv e geladeira_velocity.csv com commit às 18:23 UTC (15:23 BRT) |
| Publicados hoje nas métricas | ok | QV 12:00 (3gBApIICMT8) público, 525 views em 3,2 h (161 por hora, o melhor começo do canal novo). Geladeira 12:00 (vyxBe7Rl958) público, 855 views em 3,2 h. O qv04, que ontem marcava 0, está com 252 views em 21 h (era atraso de contagem) |
| QA, Quem Venceria? (qv06 hipopótamo vs rinoceronte, sai hoje às 18:00) | ok, com 1 detalhe | Grade e quadros inteiros: hipopótamo, rinoceronte, Corujão e Zeca certos, textos em português e inteiros, sem tela preta (blackdetect 0). 54,4 s, áudio -16,1 dB. O cartão "AMANHÃ 12h: LEÃO vs GORILA" bate com o Metricool (24/12 12:00). Detalhe: falha 2 |
| QA, Geladeira (ep62 pudim, sai em 24/12 21:00) | ok | Grade e quadros inteiros: netos, Pudim e vó certos, legendas inteiras, quem fala aparece, sem tela preta (blackdetect 0). 37,9 s, áudio -16,9 dB |
| Tarefas agendadas | ok | Com SUCCEEDED nas últimas 24 h: Revisor (03:13), Geladeira (04:37–05:19), Quem Venceria? (09:34–09:51), Insights Geladeira e QV (22/12 16:48 e 17:18) e Supervisor (22/12 19:41). A revisão semanal rodou em 20/12 e volta em 27/12. Estão ligadas a coletânea da Ceia (24/12 10:20), os longos semanais (qui e sex) e o resumo das 20:40 (hoje às 20:40). "Áudio em português", o lembrete de exclusão e o Setup Rank seguem desligados por decisão do dono |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **ACTIONS ("acao" nas falas de ação), Geladeira ep60–62:** ok. Ameaçar, apontar, ir até, esconder, abraçar e pular estão marcados (por exemplo "Deixa comigo. Descolo a fita..." tem `ir_ate` e "Esconde a colher!" tem `esconder`). O `"detalhes"` está nos 3 JSONs, sem repetição, e o variety_check deu OK nos 3 (o ep61 tem 1 aviso de propósito: a vó fecha o arco).
2. **1º comentário sem a mesma frase-modelo em 2 seguidos (Revisor 23/12, item 3):** no QV, ok (o qv07 e o qv09 repetem "Se X e Y se encontrassem...", mas não ficam seguidos). Na Geladeira, **falhou em 23/12**: 12:00 "Na sua família, quem...", 18:00 "Na ceia da sua família..." e 21:00 "Na sua família tem...". Ver falha 1 (corrigida). Os de 24/12 já usam 3 moldes diferentes.
3. **Tamanho dos duelos (Revisor 22/12, item 3):** parcial. Os duelos até 24/12 têm 103 a 117 palavras (ok, o teto é ~115). Os de 25/12 em diante: qv09 89 e qv10 94 palavras (ok), mas qv11 108 e qv12 106 (26/12), com o qv12 em 56,2 s. Ver falha 3.

## Falhas encontradas

1. **Média, corrigida: o 1º comentário do capítulo 12 da Ceia (23/12 18:00, ainda não publicado) repetia o molde "Na sua família..."** do episódio das 12:00, e o das 21:00 repete de novo. A produção viu isso hoje, mas não mexeu nos posts de 23/12.
2. **Baixa, pendente: no close do Zeca, a placa "QUEM VENCERIA? / com Prof. Corujão e Zeca" sai cortada** ("JEM VENCERIA?", "Corujão e Z") no qv06 (fala "Corujão, meu lanche tá no HIPOPÓTAMO!"). É o zoom da câmera sobre a placa ao fundo. Dá para entender, mas é texto cortado na borda. Provavelmente acontece em todo close do Zeca.
3. **Baixa, pendente: o qv11 e o qv12 (26/12) passam do texto da regra**, que pede "45–55 s e até ~90 palavras" a partir de 25/12. Eles têm 108 e 106 palavras, e o qv12 tem 56,2 s. A produção explicou que com ~90 palavras o duelo fica com 42–43 s, abaixo do mínimo, então a meta de duração e a de palavras brigam entre si. A regra do Revisor manda não refazer voz por causa disso.

## O que corrigi
- **Metricool, Geladeira, post de 23/12 18:00** (capítulo 12 da Ceia, uuid 6725548332214600079, novo id 482918803): troquei só o 1º comentário, de "Na ceia da sua família tem peru, frango ou os dois? 🍗" para "Peru, frango ou os dois: o que não pode faltar na ceia aí? 🍗". O título, a descrição, a mídia, o horário, a privacidade e as tags ficaram iguais. Para desfazer, basta voltar ao texto antigo.

## Pendente e com quem
- **Produção Quem Venceria? (24/12 09:34):** (a) ver em `powers_common.py`/`duel2d.py` se o close do Zeca pode enquadrar a placa inteira ou tirar o texto dela do quadro (falha 2), só nos próximos renders; (b) duelos novos dentro de 45–55 s (o qv12 deu 56,2 s).
- **Revisor de regras (24/12 03:13):** deixar claro no item 3 do bloco de 22/12 que, a partir de 25/12, quem manda é a duração (45–55 s) e que "~90 palavras" é só uma estimativa, porque com as vozes de hoje ~105 palavras dão 50–53 s (falha 3).
- **Produção Geladeira (24/12 04:37):** o 1º comentário do capítulo 13 (24/12 18:00) promete "Amanhã às 18h começam as férias na casa da vó", então o capítulo 1 do Arco 2 tem que estar em 25/12 às 18:00. Os 1ºs comentários também precisam de moldes diferentes entre episódios seguidos.
- **Dono:** nada novo. Segue em aberto o pedido do Revisor de hoje (autorizar a correção do prompt da coletânea da Ceia, que ainda manda o título "(todas as partes)"). As notas no CLAUDE.md e em topics-geladeira.md já orientam a tarefa a não usar esse título.

## Depois do "pode seguir" do dono (23/12, na conversa)
- `CLAUDE.md`: no bloco "REVISOR DE REGRAS 22/12/2026", item 3, a regra agora diz que nos duelos quem manda é a DURAÇÃO (45–55 s a partir de 25/12) e que o número de palavras é só estimativa (~100–105 palavras dão 50–53 s). A frase antiga foi para o HISTÓRICO. Isso resolve a falha 3.
- **Prompts corrigidos com o "sim" do dono (23/12, 17:47):** (1) "Geladeira — coletânea A Ceia da Vó (25/12)": ep54b/ep57b, parte 10 de fora com cena-ponte nova, título "A Ceia da Vó — o arco completo" (sem "todas as partes") e 3 miniaturas `_thumb_a/b/c` para o "Testar e comparar"; (2) "Quem Venceria? — vídeo longo semanal" e (3) "Geladeira — vídeo longo semanal": 3 miniaturas em vez de uma, `_thumb_a` como capa, teste no Studio com Chrome ou pelo agente de Insights no dia. O resto dos prompts ficou igual. Os pedidos do Revisor de 23/12 (itens 1 e 2 de "Precisa do dono") estão resolvidos.
