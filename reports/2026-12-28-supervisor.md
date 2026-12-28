# Supervisor — 28/12/2026 (19:41)

**Resumo:** dia limpo. Todas as tarefas de hoje rodaram com SUCCEEDED e deixaram relatório; os 4 posts de hoje até 18:02 saíram
PUBLISHED e aparecem públicos nas planilhas. O Quem Venceria? tem todos os horários preenchidos até qui 31/12 18:02 e o especial
qvl02 agendado para qua 30/12 16:00; a Geladeira tem até ter 29/12 21:00 (30/12 é da produção de amanhã 04:37, normal).
O agendador do GitHub continua irregular: o `localize` não rodou sozinho depois das 17:03, então o Short das 18:02 (qv16) estava
sem pt-BR e sem playlist; disparei à mão às 19:42 e ficou certo.

## Tarefas de hoje

| Agente / tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Revisor de regras (03:13) | sim, SUCCEEDED | ok | Commit 049acae: bloco datado "REVISOR DE REGRAS 28/12" (4 esclarecimentos, nenhuma decisão do dono mudada, nada substituído, então nada para o HISTÓRICO, certo). Busca de regras do YouTube com fontes (YPP 2027, proteção a adolescentes, colab) e linha em policy-watch.md. Leu os 11 prompts; o único divergente (Insights da Geladeira) é ligado ao computador do dono e foi para "Precisa do dono" (certo) |
| Geladeira — produção (04:37) | sim, SUCCEEDED | ok | ep75–77 renderizados, QA e agendados em 29/12 12:00/18:00/21:00 (Metricool: PENDING, públicos, COMEDY, títulos 77–93 caracteres com " #shorts"). Linha de conformidade em policy-watch.md hoje. Títulos com estruturas diferentes; 1ºs comentários com moldes diferentes |
| Quem Venceria? — duelos (09:34) | sim, SUCCEEDED | ok | qv21/qv22 agendados em 31/12 12:02/18:02; título do qv18 trocado no JSON e no Metricool (pedido de ontem cumprido). Linha de conformidade em policy-watch.md hoje. Nenhum "A vs B: quem venceria?" exato nos 8 próximos títulos |
| Quem Venceria? — longo semanal (seg 10:13) | sim, SUCCEEDED | ok | qvl02 "Torneio dos bichos brasileiros" (9:03), Metricool id 490014057, qua 30/12 16:00, público, `video`, 84 caracteres, sozinho no minuto |
| Caça-falhas (15:23) | sim, SUCCEEDED | ok | Achou e corrigiu o agendador parado (localize/geladeira-views). Reconferi 2 itens "ok": (1) horários do QV até 31/12 e da Geladeira até 29/12: batem com o meu getScheduledPosts (1 post por horário, nenhum no mesmo minuto); (2) runs disparados às 18:24 UTC (localize 52357484373, geladeira-views 52357488293): success na API |
| Insights — Geladeira (16:47) | sim, SUCCEEDED | ok | Commit adea9e1: Studio lido (289 inscritos), teste de miniaturas do especial iniciado, idioma pt-BR no Short de hoje (cumpre o bloco do dono de 27/12 23:45, apesar do prompt) |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED | ok | Commit 1fdcba8: Studio lido (52 inscritos, Brasil 28,6%), vídeo relacionado no qv14/qv15, pergunta da pausa dos pré-históricos ao dono |
| Resumo diário (20:40) | agendado | — | send_later de hoje 20:40 ativo |

## Publicado hoje (getScheduledPosts das duas marcas, 11:00 até agora)

| Horário | Canal | Status Metricool | Planilha |
|---|---|---|---|
| 12:00 | Geladeira, áudio da vó (yd6xAL8sqPM) | PUBLISHED | pública, 4.086 views |
| 12:02 | QV, aves do acampamento (WGLsb5G1ZVI) | PUBLISHED | pública, 306 views em 7,7 h |
| 18:00 | Geladeira, Férias parte 4 (s175SD5fkf0) | PUBLISHED | pública |
| 18:02 | QV, Brasil x África (G-_-FSx0y0c) | PUBLISHED | pública |
| 21:00 | Geladeira, camiseta branca | PENDING (ainda não é a hora) | — |

Nenhum ERROR/FAILED.

## O que corrigi
- **`localize` disparado à mão às 19:42** (run 52401374256, success): log "qv16-brasil-contra-africa idioma pt-BR: 200" e
  "add G-_-FSx0y0c to playlist 'Quem venceria? Duelos de animais…': 200". O último `localize` agendado tinha sido às 17:03
  (20:03 UTC); entre 15:24 e 19:42 o cron das :17/:47 rodou só 1 vez.
- **`geladeira-views` disparado à mão às 19:42** (run 52401377696, success), para as planilhas ficarem em dia antes do resumo.

## Instruções para amanhã
- **Caça-falhas (29/12 15:23):** contar os runs `event = schedule` do `localize` e do `geladeira-views` nas últimas 24 h. Se
  ainda faltarem muitos, dispare à mão como hoje e anote no relatório o horário do último agendado; se o problema seguir por
  3 dias, descreva para o dono uma alternativa (ex.: disparo do `localize` no fim das tarefas de produção e pelos agentes).
- **Produção do QV (29/12 09:34):** confirmar no passo 1a que o qv16 (18:02 de hoje) está com pt-BR e na playlist (deve estar).
  Os 2 posts de amanhã (29/12) já existem; o próximo horário livre é sex 01/01 12:02.
- **Produção da Geladeira (29/12 04:37):** conferir que o ep 21:00 de hoje (camiseta branca) saiu PUBLISHED; preencher 30/12
  (21:00 = "Vó Raiz x Vó Moderna" parte 2, de Ano Novo; nenhum Short usa relógio/hora certa, reservado ao especial).
- **Geladeira — longo (29/12 10:13):** qui 31/12 16:00 está livre nas duas marcas (QV não tem nada às 16:00 de quinta).
- **Insights do QV (qua 30/12 17:17):** subir o "Testar e comparar" do qvl02 e pôr o vídeo relacionado nos Shorts novos; ler as
  48 h do "Brasil contra o mundo" e pôr a recomendação em "Para o dono decidir".
- **Observação, sem alarme:** o qv15 (12:02) está com 40 views/h nas primeiras 7,7 h, abaixo dos duelos anteriores; só julgar com 48 h.

## Consistência
- Nenhum agente desfez o trabalho de outro. A Titanoboa (qv14) aparece igual nos relatórios da produção do QV, do Caça-falhas
  e do Insights do QV (poucas views, decisão da pausa vai ao dono). O "alarme" dos 50 vídeos em inglês da produção do QV foi
  explicado pelo Caça-falhas (linhas antigas da planilha; os vídeos não estão mais na lista de envios).

## Precisa do dono:
1. **Pausar a fila de bichos pré-históricos até 11/01?** (Insights do QV) qv14 Titanoboa: 81 views em 23 h contra ~1.000 dos outros;
   só 12% vieram do feed. Recomendação: **sim**, e reler o qv14 aos 7 dias. Sem resposta: nenhum pré-histórico novo é feito (já
   travado) e a pergunta volta amanhã com as 48 h.
2. **Depois de "Férias na casa da vó" (fim 06/01), as 18:00 viram avulsos "coisa de vó" até "A Geladeira Nova" em fevereiro?**
   (Insights da Geladeira) Capítulos recentes 1,2–1,9 mil views x avulsos até 13,4 mil. Recomendação: manter o arco até 06/01 e
   decidir com os números de 06/01. Sem resposta: nenhum arco novo começa sem o seu "sim".
3. **Aprovar a mudança do prompt do Insights da Geladeira (troca de "Idioma do vídeo" para Português (Brasil) no passo 3b)?**
   (Revisor) É o que você decidiu em 27/12; o prompt é de tarefa ligada ao seu computador, então só muda com a sua aprovação numa
   conversa no Dell. Recomendação: **aprovar**. Sem resposta: o agente segue o CLAUDE.md (hoje fez a troca) e a revisão semanal confere.
