# Caça-falhas — 27/12/2026 (15:23)

**Resumo:** nenhuma falha crítica e nenhuma média. Tudo o que estava agendado de ontem 12:00 até hoje 12:02 saiu com status
PUBLISHED, incluindo os dois longos de ontem (qvl01 19:00 e o especial "A Ceia da Vó" 19:30). As 60 execuções do GitHub Actions
das últimas 24 h deram sucesso, as métricas estão em dia e todas as tarefas rodaram com SUCCEEDED. No QA por amostra (qv14
Titanoboa, hoje 18:02, e ep70 Férias parte 3, hoje 18:00) não achei defeito que impeça a publicação. Não precisei corrigir nada.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 26/12 15:20) | ok | 60 execuções, **todas com sucesso**: localize 28, geladeira-views 24, episode2d 4, duel 2, comments 1, search-terms 1. Nenhuma falhou ou travou |
| Publicados, QV | ok | 26/12 12:02 sucuri x jacaré (TkQB6EygTyA), 18:02 orca x cachalote (4n1eA-moPrQ), longo qvl01 19:00 (ta7Vp86PTUI), 27/12 12:02 onça x queixadas (7nGff1aNqu4): todos PUBLISHED. Nenhum ERROR/FAILED |
| Publicados, Geladeira | ok | 26/12 12:00 uva-passa (KZFlmM0I3JE), 18:00 Férias parte 2 (HPuOsP0gZ2o), 21:00 tomada (2ub-nPzC-R4), especial 19:30 (rv4cSEMO1E8), 27/12 12:00 pote de feijão (fbMqu2uJQ3E): todos PUBLISHED |
| Horários futuros, QV | ok | 27/12 18:02 até 30/12 18:02: 7 Shorts, um por horário, públicos, FILM_ANIMATION, madeForKids false. Quarta 30/12 16:00 ainda vazio: é o normal, a tarefa do longo roda amanhã (segunda 28/12 10:13) |
| Horários futuros, Geladeira | ok | 27/12 18:00/21:00 e 28/12 12:00/18:00/21:00 preenchidos, públicos, COMEDY. "Natal na casa da vó" 27/12 16:00 continua **rascunho** (decisão do dono). 29/12 vazio: a produção de amanhã 04:37 preenche |
| Mesmo minuto nos dois canais | ok | Geladeira :00, QV :02; nenhum par de posts não-rascunho no mesmo minuto |
| Títulos (≤ 100 com " #shorts") | ok, 1 aviso | QV 61–81; Geladeira 57–99. Nenhum usa a fórmula "A vs B: quem venceria?". Aviso baixo abaixo (qv17/qv18) |
| 1ºs comentários | ok | Nenhum molde igual em 2 episódios seguidos nos dois canais |
| Descrições | ok | QV: "Fontes" e a linha das vozes de IA nos 11 posts; Geladeira: a linha das vozes de IA nos 11 |
| Mídia no Metricool | parcial | static.metricool.com bloqueado pelo proxy desta sessão (403, igual aos outros dias). Os arquivos dos releases conferidos estão bons (qv14 9,1 MB; ep70 13,9 MB) |
| Métricas | ok | Último commit de hootzip_velocity.csv / geladeira_velocity.csv hoje 15:10 (18:10 UTC). Todos os publicados desde ontem 12:00 aparecem como públicos. QV: sucuri 1.044 em 24 h, orca x cachalote 914 em 21 h, queixadas 539 em 3 h (178/h). Geladeira: uva-passa 1.318 em 24 h (índice 0,89), Férias parte 2 1.408 em 21 h (0,95), pote de feijão 1.915 em 3 h. Os longos estão em metrics/long_views.csv (qvl01 9 views, especial 61 views em ~15 h: já no relatório da revisão semanal) |
| QA QV (qv14 Titanoboa x sucuri, hoje 18:02) | ok, 1 detalhe | 54,4 s (dentro da faixa); áudio −15,9 dB; sem tela preta. Grade: Titanoboa, sucuri, Corujão e Zeca certos; cartões com fonte (Head et al., Nature 2009), "EXTINTA", "ESTIMATIVA", "VEREDITO: NÃO TEM" (eles nunca se encontram, como manda a regra dos pré-históricos); textos em português e inteiros. Detalhe: no close do Zeca a linha pequena "com Prof. Corujão e Zeca" da placa fica atrás da cabeça dele (o "QUEM VENCERIA?" agora aparece inteiro). Tem a piada do lanche, mas qv14 foi feito antes da regra SEM FÓRMULA e fica como está |
| QA Geladeira (ep70 Férias parte 3, hoje 18:00) | ok | 43,8 s; áudio −16,7 dB; sem tela preta. Grade: neta, neto, Ventilador e vó certos, quem fala aparece em toda fala, legendas inteiras, abertura "NA CASA DA VÓ, DE MADRUGADA" e cartão final "AMANHÃ: COMIDA!", que bate com a parte 4 de amanhã (prato que enche sozinho) |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Insights Geladeira (26/12 16:48) e QV (17:18), Supervisor (19:41), Revisor (27/12 03:13), Geladeira produção (04:37), revisão semanal (10:23), QV duelos (09:34). Resumo 20:40 agendado para hoje. Longos: QV roda amanhã 28/12, Geladeira terça 29/12. Desligados: só "Morning brief" e "Heartbeat" (pausados por inatividade, não são dos canais) |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **ACTIONS ("acao" nas falas de ação) + `variety_check`:** ok. ep72: 5 de 10 falas com "acao"; ep73: 6 de 10; ep74: 4 de 10;
   `variety_check.py` deu OK nos três. `duel_variety_check.py` deu OK em qv17, qv18, qv19 e qv20.
2. **PÚBLICO NA HISTÓRIA (no máximo 1 em 3) e "Zica":** ok. De qv17 a qv20 só o qv20 tem `"zeca": "escolhe-o-publico"` (conta como a
   fala ao público, Revisor 26/12). Nenhum JSON novo escreve "Zica". Piada de lanche: nenhuma de qv15 a qv20 (só qv13 e qv14, antigos).
3. **Ano Novo: "um nunca copia o outro" (dono 26/12 18:41, Revisor 27/12):** ok. Nenhum dos 3 episódios novos da Geladeira usa
   relógio/hora certa (reservado ao especial de 31/12). O ep74 (camiseta branca, 28/12 21:00) tem `"detalhes"` e já está anotado em
   topics-geladeira.md com "o especial de 31/12 não usa". Papel do Zeca e formato mudam de um episódio para o outro (qv17 qual-é-o-bicho/
   sabe-o-fato, qv18 mito-ou-verdade/erra-o-corujão, qv19 curiosidade/sem-aposta, qv20 qual-é-o-bicho/escolhe-o-público).

## Falhas encontradas

1. **Baixa:** os títulos de qv17 (29/12 12:02, "Quem faz a orca largar a foca? Nem o Corujão acertou o bicho") e qv18 (29/12 18:02,
   "A capivara aguenta 5 minutos sem respirar? O Corujão disse que era mito") seguem quase a mesma estrutura (pergunta + frase sobre o
   Corujão), em sequência. É uma leitura de critério da regra "nunca dois títulos seguidos com a mesma estrutura". Não mudei porque o
   título do post deve ficar igual ao do JSON do episódio, e eu não mexo nos JSON de cartoon/duels. Fica para a produção do QV de amanhã
   (09:34), que pode trocar um dos dois (no JSON e no Metricool juntos) antes de 29/12 12:02, se concordar.
2. **Baixa:** no close do Zeca, a linha pequena "com Prof. Corujão e Zeca" da placa fica escondida atrás da cabeça dele (qv14). O
   título da placa aparece inteiro. Sem ação: render já agendado, a regra manda não refazer.
3. **Baixa, conhecida:** os dois longos de ontem tiveram poucas views (qvl01 9, especial 61 em ~15 h). Não é falha técnica: os posts
   saíram públicos. A revisão semanal de hoje já tratou (ponte Shorts -> longo e "Testar e comparar" pendentes, precisam do Chrome).

## O que corrigi
Nada; não houve o que corrigir.

## Pendente / quem faz
- **Produção do QV (amanhã 09:34):** olhar o item 1 (títulos de qv17 e qv18) e trocar um deles se concordar.
- **Tarefa do longo do QV (amanhã 10:13):** quarta 30/12 16:00 está livre nos dois canais.
- **Produção da Geladeira (amanhã 04:37):** preencher 29/12 12:00/18:00/21:00 (avulsos de Ano Novo, sem relógio).
- **Chrome do dono:** a mídia no Metricool não pode ser conferida daqui (proxy). Os arquivos dos releases estão bons.

## Precisa do dono:
Nada novo.
