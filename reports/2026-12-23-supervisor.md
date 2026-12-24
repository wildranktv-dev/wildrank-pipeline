# Supervisor — 23/12/2026 (19:41)

**Resumo:** todas as tarefas do dia rodaram com SUCCEEDED e deixaram relatório. Achei uma falha **crítica** que ninguém tinha visto:
o duelo das 18:00 do Quem Venceria? (qv06, hipopótamo vs rinoceronte) **não foi publicado** — o Metricool deu ERRO no envio ao
YouTube ("Quota exceeded ... Video Uploads per minute"). Reagendei o mesmo post para hoje às **20:15** (mesmo vídeo, título,
descrição, 1º comentário e tags; só a hora mudou). O resto está em ordem: os dois canais têm posts até 24/12 (Geladeira) e 26/12 (QV).

## Tarefas e agentes

| Agente/tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1 — Revisor de regras (03:13) | sim, SUCCEEDED (03:13–03:16) | ok | Busca de regras do YouTube feita ("nada novo", bate com policy-watch.md). Leu os 12 prompts e achou 4 problemas reais (campo "detalhes", título da coletânea que prometia "todas as partes", 3 miniaturas esquecidas, 1º comentário repetido). Bloco datado no topo do CLAUDE.md (b05d6ca), nada substituído (nada a mover para o HISTÓRICO). Não tocou em decisão do dono; pediu o "sim" para os prompts e aplicou só depois do "sim" (17:47). |
| Geladeira — produção (04:37) | sim, SUCCEEDED (04:37–05:19) | ok | ep60, ep61 (Ceia parte 13, final do Arco 1) e ep62 agendados em 24/12 12:00/18:00/21:00, públicos, COMEDY. "detalhes" nos 3 JSONs, variety_check OK, QA com re-render por reuse_audio. Linha "2026-12-23 geladeira" em policy-watch.md. Títulos com 3 estruturas diferentes. |
| Quem Venceria? — produção (09:34) | sim, SUCCEEDED (09:34–09:51) | ok | qv11 e qv12 agendados em 26/12 12:00/18:00, públicos, FILM_ANIMATION, com fontes e linha das vozes de IA. Linha "2026-12-23 quemvenceria" em policy-watch.md. Título do qv11 trocado para não repetir a estrutura do qv10. |
| Agente 2 — Caça-falhas (15:23) | sim, SUCCEEDED (15:23–15:26) | ok | Conferi 2 itens "ok" dele: (1) Metricool — os horários de 24–26/12 nos dois canais estão preenchidos, um post público por horário, rascunhos antigos intocados (confere); (2) GitHub Actions — desde 23/12 00:00 UTC: duel 2, episode2d 8 ok + 2 cancelados (o travamento do apt que ele citou), geladeira-views 20, localize 22, search-terms 1, nenhuma falha (confere). A troca do 1º comentário do cap. 12 da Ceia está no Metricool. **Limite:** ele roda às 15:23, antes das 18:00, por isso não podia ver o erro do qv06. |
| Insights — Geladeira (16:47) e Quem Venceria? (17:17) | sim, SUCCEEDED | ok | Relatórios de hoje existem; o "siga as recomendações" do dono virou bloco "DECISÃO DO DONO 23/12" no topo do CLAUDE.md (fa10da5), fila "Pré-históricos" em topics-hootzip.md, "Para o dono decidir" vazio em recomendacoes.md. |
| Revisão semanal (domingo) | não é dia | — | Última em 20/12 (SUCCEEDED); próxima em 27/12. |

## Publicados hoje
- Geladeira: 12:00 (foto de Natal) e 18:00 (Ceia parte 12) PUBLICADOS; 21:00 (Vó Raiz x Vó Moderna 1) pendente, normal.
- Quem Venceria?: 12:00 (orca vs tubarão-branco) PUBLICADO, 965 views em 7 h (134/h, o melhor começo do canal novo).
  **18:00 (qv06) com ERRO no Metricool** — não aparece em metrics/hootzip_velocity.csv (snapshot das 19:19), ou seja, não subiu ao YouTube.

## O que corrigi
1. **qv06 (Metricool, brand 8409914, uuid 4423376875305911848, novo id 483305692):** reagendado de 23/12 18:00 (ERRO de cota por minuto
   da API do YouTube no projeto do Metricool) para **23/12 20:15**, com todos os outros campos iguais. A hora fica longe das 21:00 da
   Geladeira para não bater de novo na cota por minuto. O cartão final do qv06 ("AMANHÃ 12h: LEÃO vs GORILA") continua verdadeiro.
   Para desfazer: voltar a data. Resultado da republicação: ver "Atualização" no fim.
   Histórico de 20 a 23/12: é a 1ª vez que esse erro aparece (os ERROs de 20–21/12 eram só "não consegui pôr o 1º comentário" nos
   vídeos antigos em inglês). Nos dias 21 e 22/12, os dois canais publicaram no mesmo minuto (12:00/18:00/21:00) sem problema.

## Coerência entre agentes
- Nenhum agente desfez o trabalho de outro. A produção do QV (09:51) dizia que os pré-históricos ainda esperavam o dono; isso foi
  resolvido às 17:41 pelo agente de Insights com o "siga as recomendações" (não é contradição, só ordem no tempo).
- Prompt x CLAUDE.md (só registro, vale o CLAUDE.md): o prompt da tarefa "Quem Venceria? — duelos em português" ainda diz "~90
  palavras a partir de 25/12" e não cita os pré-históricos nem o bloco de 23/12. A produção lê o topo do CLAUDE.md, que manda
  (duração 45–55 s; ~100–105 palavras). Não mudei o prompt: tarefa automática não muda outra tarefa sem o "sim" do dono.
- Regra nova de 23/12 ("par terrestre estrangeiro no máximo 1 em 4"): os já agendados leão vs gorila (24/12 12:00) e kodiak vs tigre
  (25/12 12:00) dão 2 em 4 seguidos. Foram feitos antes da decisão; não vale refazer (voz paga). A produção compensa (abaixo).

## Instruções para amanhã
- **Produção Quem Venceria? (24/12 09:34):** (1) antes de tudo, conferir no Metricool que o qv06 saiu (status PUBLISHED) e no
  hootzip_velocity.csv que está público; se estiver com ERRO de novo, reagendar para o próximo horário livre (27/12 12:00) e dizer no
  relatório. (2) Os próximos 4 episódios (27–28/12) sem par terrestre estrangeiro (regra de 23/12: no máximo 1 em 4; leão vs gorila e
  kodiak vs tigre já ocupam a cota): bicho brasileiro, o mar com a orca, ou o 1º pré-histórico (Titanoboa vs sucuri de hoje), que conta
  como 1 em 7. 28/12 18:00 continua reservado para "Brasil contra o mundo".
- **Caça-falhas (24/12 15:23):** incluir na verificação o status dos posts publicados no DIA ANTERIOR às 18:00 e 21:00 (que ele não
  vê no próprio dia) — qualquer ERROR/FAILED vira falha crítica.
- **Supervisor (24/12):** conferir o status de TODOS os posts do dia às 12:00 e 18:00 dos dois canais (getScheduledPosts desde 11:00),
  não só os futuros.
- **Geladeira (24/12 04:37):** 25/12 18:00 tem que ser o capítulo 1 do Arco 2 "Férias na casa da vó" (o 1º comentário do cap. 13
  promete "amanhã às 18h começam as férias"); 25/12 16:00 é da coletânea, não ocupar.

## Precisa do dono:
1. (Decisão opcional, prevenção) Hoje o envio das 18:00 do Quem Venceria? bateu no limite "uploads por minuto" do YouTube, porque os
   dois canais sobem pelo Metricool no mesmo minuto (12:00 e 18:00). Foi a 1ª vez em 3 dias. Posso propor publicar o Quem Venceria?
   2 minutos depois (12:02 e 18:02) para nunca colidir? É mudança de horário, por isso só com o seu "sim". Sem resposta, deixamos como
   está e o Supervisor confere o status todo dia.
2. (Opcional) Autorizar a atualização do prompt da produção do Quem Venceria? para dizer "45–55 s, ~100–105 palavras" em vez de
   "~90 palavras" e citar o bloco de 23/12 (pré-históricos). Hoje vale o CLAUDE.md, então não é urgente.

## Atualização 20:19
- **qv06 PUBLICADO às 20:15** (Metricool status PUBLISHED, https://www.youtube.com/shorts/mm8z1GNUyfM). Saiu 2h15 depois do horário
  das 18:00 por causa do erro de cota; nenhum outro post foi afetado. A produção de amanhã só confere que ele aparece público no
  hootzip_velocity.csv (o 1º número dele vale como "publicado 20:15", não 18:00, na comparação de velocidade).

## Atualização 24/12 00:45 — dono: "pode fazer tudo"
- **Horários do Quem Venceria? = 12:02 e 18:02.** Bloco "DECISÃO DO DONO 24/12/2026" no topo do CLAUDE.md; a regra antiga
  (12:00 e 18:00) foi para o HISTÓRICO; "Brasil contra o mundo" = 28/12 18:02 em topics-hootzip.md. Os 6 posts de 24 a 26/12
  foram movidos no Metricool para :02, com todo o resto igual (novos ids: 483611422, 483610921, 483611438, 483611443,
  483611455, 483611462). A Geladeira continua 12:00/18:00/21:00.
- **Prompt da produção do QV atualizado:** 12:02/18:02; duração 45–55 s com ~100–105 palavras (a duração manda); pré-históricos
  (1 em 7, ciência honesta); conferir no início se os posts de ontem saíram (status PUBLISHED); 1º comentário variando.
- **Prompts do Caça-falhas e do Supervisor atualizados:** horários novos do QV; conferem o STATUS dos posts já publicados
  (ERROR/FAILED = crítico, republicar alguns minutos depois e confirmar).
- Não mexi no prompt do Insights do QV: está ligado ao computador do dono (precisa de aprovação no Dell). Ele só cita os
  horários como informação; vale o CLAUDE.md.
- metrics/events.csv: o evento nº 80 de 24/12 (escrito pela conversa principal, que aplicou a mesma decisão em paralelo) cobre isso.
- Precisa do dono: nada pendente.
