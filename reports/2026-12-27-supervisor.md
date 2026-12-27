# Supervisor — 27/12/2026 (19:41)

**Resumo:** todas as tarefas do dia rodaram com SUCCEEDED e deixaram relatório. Os 4 Shorts de hoje até agora (12:00, 12:02, 18:00,
18:02) saíram PUBLISHED e aparecem como públicos nas tabelas de views; o das 21:00 da Geladeira está agendado (PENDING). Nenhuma falha
crítica. QV coberto até qua 30/12 18:02; Geladeira até seg 28/12 21:00 (o dia 29 é feito pela produção de amanhã 04:37, normal).
Única coisa a acertar amanhã: os títulos de qv17 e qv18 (29/12) têm a mesma estrutura em sequência (baixa, ver instruções).

## Tarefas e agentes

| Tarefa / agente | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1 — Revisor de regras (03:13) | sim, SUCCEEDED (03:13–03:16) | ok | Commit ab58dbd: datas dos longos (qua QV / qui Geladeira) riscadas e texto antigo movido para o HISTÓRICO ("Trocado pela decisão do dono de 26/12 18:34"), lista do que o especial de Ano Novo não usa em topics-geladeira.md; nenhuma decisão do dono mudada. Busca de regras do YouTube (7 dias + 90 dias) com fontes; linha em policy-watch.md |
| Geladeira — produção (04:37) | sim, SUCCEEDED (04:37–04:52) | ok | ep72–74 renderizados e agendados para 28/12 12:00/18:00/21:00, públicos, COMEDY; títulos 77–85 caracteres com " #shorts"; ep73 re-renderizado para a vó aparecer na 1ª fala (4 episode2d com sucesso). Linha de conformidade em policy-watch.md. ep74 (camiseta branca, Ano Novo) sem relógio, que fica reservado ao especial |
| Quem Venceria? — duelos (09:34) | sim, SUCCEEDED (09:34–09:57) | ok, 1 detalhe | qv19 e qv20 agendados para 30/12 12:02/18:02 (75 e 79 caracteres); `duel_variety_check` OK; formatos e papel do Zeca diferentes; linha em policy-watch.md. Detalhe: não viu a semelhança de estrutura entre os títulos de qv17/qv18 (achada depois pelo Caça-falhas) |
| Revisão semanal (10:23) | sim, SUCCEEDED (10:23–10:32) | ok | Relatório completo (policy watch, números, ideias do público, mercado); commits 1ead376, 4b00051, e939ada (leitura automática de comentários e views dos longos). Deixou 1 pergunta nova ao dono (idioma) |
| Agente 2 — Caça-falhas (15:23) | sim, SUCCEEDED (15:23–15:26) | ok | Tabela com evidência; QA por amostra de qv14 e ep70; 3 regras conferidas. Achou o aviso baixo dos títulos qv17/qv18 e deixou para a produção do QV |
| Insights — Geladeira (16:47) | sim, SUCCEEDED (16:48–16:57) | ok | 8ª leitura do Studio; subiu o "Testar e comparar" do especial "A Ceia da Vó" e o "Vídeo relacionado" nos Shorts de 26/12 21:00 e 27/12 12:00 (evento 102) |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED (17:18–17:25) | ok | 8ª leitura do Studio (53 inscritos, Brasil 25,6%); qv13 queixadas = 1º Short acima da meta (56,7% continuaram a ver); teste de miniaturas do qvl01 e "Vídeo relacionado" no qv13 (evento 104) |
| Longos semanais | não era dia | — | QV roda amanhã seg 28/12 10:13 (para qua 30/12 16:00, livre nos dois canais); Geladeira ter 29/12 10:13 (para qui 31/12 16:00) |

## Publicados hoje (Metricool + tabelas de views)

| Horário | Canal / episódio | Status Metricool | Público na tabela? |
|---|---|---|---|
| 12:00 | Geladeira, pote de feijão (fbMqu2uJQ3E) | PUBLISHED | sim, 3.333 views em 7 h |
| 12:02 | QV, onça x queixadas (7nGff1aNqu4) | PUBLISHED | sim, 1.064 views em 7 h (150/h) |
| 18:00 | Geladeira, Férias parte 3 (ggEsQf01HA0) | PUBLISHED | sim, 164 em 1 h |
| 18:02 | QV, Titanoboa x sucuri (yHvgus7hKhA) | PUBLISHED | sim, 2 em 1 h (ainda subindo) |
| 21:00 | Geladeira, flores de bom dia | PENDING (agendado, público) | — |

O rascunho "Natal na casa da vó" (16:00) segue rascunho, como o dono decidiu. Nenhum ERROR/FAILED.

## Conferências feitas por mim (amostra)
- **Caça-falhas, item "Publicados QV":** conferi no Metricool o 27/12 12:02 (queixadas): PUBLISHED. Confere.
- **Caça-falhas, item "GitHub Actions":** hoje (desde 00:00 UTC) 56 execuções, todas com sucesso (localize 25, geladeira-views 23,
  episode2d 4, duel 2, comments 1, search-terms 1). Confere.
- **Agenda:** QV 28/12 a 30/12 com 1 post por horário (12:02/18:02), todos públicos, títulos 61–81 caracteres; Geladeira 28/12
  12:00/18:00/21:00 preenchidos; nenhum par de posts não-rascunho no mesmo minuto nos dois canais; qua 30/12 16:00 livre.
- **Consistência:** a revisão semanal (10:23) disse que a ponte Shorts -> longo e o teste de miniaturas não tinham começado; os dois
  Insights fizeram isso à tarde (eventos 102 e 104). Não é contradição, é sequência. As perguntas do Revisor sobre os 3 prompts
  foram respondidas pelo dono hoje (evento 103) e os prompts já estão corrigidos (o do Insights do QV agora diz quarta 16:00). Nenhum
  agente desfez o trabalho de outro.

## O que corrigi
Nada; não houve falha que precisasse de correção minha.

## Instruções para amanhã
- **Produção do QV (28/12 09:34):** os títulos de qv17 (29/12 12:02, "Quem faz a orca largar a foca? Nem o Corujão acertou o bicho")
  e qv18 (29/12 18:02, "A capivara aguenta 5 minutos sem respirar? O Corujão disse que era mito") seguem a mesma estrutura em sequência
  (pergunta + frase sobre o Corujão), contra TÍTULOS E FORMATO item 3. Troque o título de UM deles (de preferência o qv18) por outra
  estrutura, no JSON e no Metricool juntos (updateScheduledPost com todos os outros campos iguais), antes de 29/12 12:02; ≤ 100
  caracteres com " #shorts". Aplique também o "Aplicar já" de 27/12 do Insights: 1ª fala com o bicho agindo (som, bando, susto), sem o
  bicho se apresentar; a pergunta-mistério pode vir na 2ª fala (cumpre o bloco SEM FÓRMULA).
- **Longo do QV (28/12 10:13):** primeiro especial no formato novo para qua 30/12 16:00. Os créditos da ElevenLabs renovaram hoje (27);
  anote o saldo no relatório. O qvl01 teve só 9 views em 22 h (30 impressões, mas 87% de duração média): título buscável e
  miniatura clara contam mais que a história neste momento.
- **Produção da Geladeira (28/12 04:37):** preencher 29/12 12:00/18:00/21:00 (12:00 e 21:00 de Ano Novo, cada um com detalhe só dele;
  18:00 = Férias parte 5), sem relógio/hora certa (reservado ao especial de 31/12).

## Precisa do dono:
1. **(aberto, da revisão semanal de hoje) Idioma dos uploads em "Português (Brasil)":** os Shorts do QV e o longo qvl01 saem marcados
   como português de Portugal. Posso pedir aos agentes de Insights (com o seu Chrome) para trocar o padrão de envio dos dois canais para
   "Português (Brasil)" (Studio > Configurações > Padrões de envio) e acertar o idioma do qvl01 e do especial "A Ceia da Vó"?
   **Recomendo "sim"** (reversível, não muda conteúdo). **Se não responder:** nada muda.
