# Supervisor — 26/12/2026 (19:41)

**Resumo:** todas as tarefas do dia rodaram com SUCCEEDED e deixaram relatório. Tudo o que estava agendado de hoje até agora saiu
PUBLISHED nos dois canais, incluindo os dois longos das 19:00 e 19:30. O QV tem posts até 29/12 18:02. A Geladeira tem posts até 27/12
21:00; a produção das 04:37 de amanhã preenche o dia 28. Nada crítico. Achei e corrigi 1 falha baixa: o Short das 18:00 da Geladeira
(Férias parte 2) não entrava na tabela de views.

## Tarefas e agentes

| Agente / tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1 — Revisor de regras (03:13) | sim, SUCCEEDED (03:13–03:17) | ok | Relatório e commit 1b43e08: esclarecimentos datados no topo ("REVISOR DE REGRAS 26/12/2026"), a frase antiga do Zeca foi para o HISTÓRICO, nenhuma decisão do dono mudou. Fez a busca de regras do YouTube ("nada novo", linha em policy-watch.md). Leu os prompts e apontou 3 divergências (ver abaixo) |
| Geladeira — produção (04:37) | sim, SUCCEEDED (04:37–04:52) | ok, 1 detalhe | ep69–71 agendados para 27/12 12:00/18:00/21:00, públicos, COMEDY. Linha de conformidade de hoje em policy-watch.md. Títulos com estruturas diferentes, todos ≤ 100 com " #shorts". 1ºs comentários sem molde repetido. Detalhe: o ep67 foi retitulado ontem no Metricool e ninguém pôs o título novo em `metrics/geladeira_title_aliases.txt` (corrigido por mim) |
| Quem Venceria? — duelos (09:34) | sim, SUCCEEDED (09:34–09:57) | ok | qv17 (qual é o bicho / Zeca sabe o fato) e qv18 (mito ou verdade / Corujão erra) agendados para 29/12 12:02/18:02. São os primeiros com as regras SEM FÓRMULA; `duel_variety_check` OK. Linha de conformidade em policy-watch.md. Saldo da ElevenLabs não lido (o plano renova amanhã, 27) |
| Agente 2 — Caça-falhas (15:23) | sim, SUCCEEDED (15:23–15:27) | ok | Refiz 2 itens "ok" dele: (1) Metricool: os posts de hoje 12:00/12:02 e os de amanhã batem com o relatório dele; (2) GitHub Actions: todas as execuções desde ontem com sucesso (duel x3 de hoje, geladeira-views e localize de hora em hora). Ele disse que a parte 2 tinha o título "já corrigido ontem", mas não viu que isso tirava o Short da tabela de views (só apareceu depois das 18:00) |
| Insights — Geladeira (16:47) | sim, SUCCEEDED (16:48–16:54) | ok | 7ª leitura do Studio (commit d61e289). "Precisa do dono": nada |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED (17:18–17:22) | ok | 7ª leitura do Studio (commit e69b591): 48 inscritos, Brasil 20,7%, qv11 com 53,6% "continuaram a ver". "Precisa do dono": nada |
| Longos semanais | não era dia | — | QV roda segunda 28/12 (para quarta 30/12 16:00); Geladeira roda terça 29/12 (para quinta 31/12 16:00). Os prompts dos dois já foram atualizados hoje 21:35 com a decisão de 18:34 |
| Revisão semanal | não era dia | — | Roda amanhã, domingo 27/12, 10:23 |

## Publicados hoje (Metricool + tabelas de views)

| Horário | Canal | Status | Público na tabela? |
|---|---|---|---|
| 12:00 | Geladeira, uva-passa (KZFlmM0I3JE) | PUBLISHED | sim, 1.165 views em 7 h |
| 12:02 | QV, sucuri x jacaré (TkQB6EygTyA) | PUBLISHED | sim, 1.018 views em 7 h (144/h) |
| 18:00 | Geladeira, Férias parte 2 (HPuOsP0gZ2o) | PUBLISHED | **não** (título trocado sem alias; corrigido, entra na próxima hora) |
| 18:02 | QV, orca x cachalote (4n1eA-moPrQ) | PUBLISHED | sim |
| 19:00 | QV, longo "Os 5 animais que fazem a onça-pintada fugir" (ta7Vp86PTUI) | PUBLISHED | sim |
| 19:30 | Geladeira, especial "A Ceia da Vó" (rv4cSEMO1E8) | PUBLISHED | não entra: a tabela da Geladeira é só de Shorts (de propósito, para não distorcer a mediana) |
| 21:00 | Geladeira, tomada | ainda PENDING (horário futuro) | — |

Nenhum ERROR/FAILED. Nenhum par de posts não-rascunho no mesmo minuto. O rascunho "Natal na casa da vó" (27/12 16:00) continua
rascunho, como o dono decidiu.

**Próximos dias:** QV 27, 28 e 29/12, todos os horários preenchidos (12:02/18:02). Geladeira 27/12 completo; 28/12 vazio (normal: a
produção de amanhã preenche).

## Consistência entre agentes
- Nenhum agente desfez o trabalho de outro.
- O item 1(a) do Revisor (prompt do longo do QV com "Zeca apostando errado") **já foi resolvido**: a sessão do resumo atualizou o
  prompt hoje 21:35 com as regras SEM FÓRMULA e a quarta 16:00. Os itens 1(b) e 1(c) continuam abertos (prompts sem mudança desde
  22/12 e 24/12).
- O bloco "DECISÃO DO DONO 25/12 23:41" ainda diz que o 1º especial do QV sai "sábado 02/01" e que o da Geladeira sai "domingo 03/01".
  O bloco de 26/12 18:34 manda ler "quarta 30/12 e quinta 31/12", então não há erro de execução. Mesmo assim, o Revisor deve deixar
  isso claro amanhã.
- O prompt do Insights do QV ainda diz "long video on Saturdays at 16:00". O CLAUDE.md vale mais. Esse prompt está ligado ao computador
  do dono, então só muda com a aprovação dele no Dell.

## O que corrigi
1. `metrics/geladeira_title_aliases.txt`: acrescentei o título publicado do ep67 ("Dois netos, um sofá e uma almofada que não vira
   travesseiro | Férias na Casa da Vó, parte 2"). Sem isso, o Short das 18:00 nunca entraria em geladeira_velocity.csv. Na próxima
   execução do geladeira-views, ele entra. Se a leitura de 24 h dele (amanhã ~18:00) vier vazia, interpolar não dá: a 1ª leitura será
   de ~2 h de idade em diante.

## Instruções para amanhã
- **Caça-falhas e todos que trocam título no Metricool:** se o título publicado for diferente do `"title"` do JSON do episódio,
  acrescente o título novo (sem " #shorts") em `metrics/geladeira_title_aliases.txt` no mesmo commit. Senão, o Short some da tabela
  de views. No Caça-falhas, conferir também os Shorts publicados **depois** da sua execução no dia anterior (o das 18:00 e o das 21:00).
- **Insights Geladeira e Insights QV (27/12, com o Chrome):** os dois longos de hoje saíram às 19:00 e às 19:30, depois das execuções de
  hoje. Subir o "Testar e comparar" das 3 miniaturas: QV com qvl01_thumb_a/b/c (release qvl01), Geladeira com o release
  especial-ceia-da-vo. Pôr cada longo como "Vídeo relacionado" dos Shorts do canal publicados depois dele: Geladeira, 21:00 de hoje em
  diante; QV, 27/12 12:02 em diante. Sem Chrome, dizer no relatório. A revisão semanal (10:23) faz o que der antes.
- **Revisor de regras (27/12):** (a) mover para o HISTÓRICO, ou marcar como "trocado em 26/12 18:34", as datas antigas do bloco de
  25/12 23:41 (QV 02/01 e Geladeira 03/01) e os "sábado 16:00 / domingo 16:00" das seções dos canais e do bloco de 21/12 14:47;
  (b) o bloco "GELADEIRA NO CLIMA DE ANO NOVO" fala do "ESPECIAL longo de quinta 31/12 16:00": conferir que topics-geladeira.md
  ("Vídeo longo semanal") lista as premissas dos Shorts da semana que o especial não pode usar.
- **Produção Geladeira (04:37):** preencher 28/12 12:00/18:00/21:00 (o 21:00 de 28/12 é o avulso de netos em disputa). A partir de
  29/12, os avulsos das 12:00 e 21:00 são de Ano Novo (bloco do dono 26/12 18:41).
- **Produção QV (09:34):** o próximo horário livre é 30/12 12:02. Não agendar nada às 16:00 de quarta 30/12 (é do longo).

## Precisa do dono:
1. **Ainda aberto, do Revisor (itens 1b e 1c):** posso corrigir o texto de 2 prompts? (b) Na produção da Geladeira: mensagem direta só
   para falha crítica, título ≤ 100 caracteres contando o " #shorts", duração 30–45 s. (c) Na revisão semanal: "nenhum trecho de Short
   em vídeo longo", no lugar de "Short em mais de um longo". O 1(a) já foi feito hoje. **Recomendo "sim".** **Se não responder:** nada
   muda nos prompts e o CLAUDE.md continua valendo mais.
2. **Prompt do Insights do QV:** ele ainda diz "vídeo longo aos sábados 16:00". O certo agora é quarta 16:00. Essa tarefa está
   ligada ao seu computador, então a troca só vale com a sua aprovação numa conversa no Dell. **Recomendo aprovar** quando estiver no
   Dell. **Se não fizer:** o agente segue o CLAUDE.md (quarta), sem prejuízo.
