# Supervisor — 25/12/2026 (19:41)

**Resumo:** todas as tarefas do dia rodaram com SUCCEEDED e todos os posts de hoje até agora saíram (PUBLISHED e públicos). Nada
crítico quebrado. **Um problema novo para o dono decidir hoje:** o 1º longo do Quem Venceria? (qvl01, "Os 5 animais que fazem a
onça-pintada fugir", agendado para **amanhã 26/12 16:00**) foi feito antes da regra de 18:16 ("vídeo longo = episódio especial
novo") e **repete falas e histórias de Shorts** (detalhes no item 1 de "Precisa do dono"). Ninguém tinha conferido isso.

## Tarefas de hoje

| Tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1 — Revisor de regras (03:13) | sim, SUCCEEDED (03:13–03:17) | ok | Busca de regras do YouTube com fontes (nada novo de dez.; 3 itens antigos de risco baixo em policy-watch.md); conferiu os 13 prompts; bloco "REVISOR DE REGRAS 25/12/2026" no CLAUDE.md (commit f8f8455), só esclarecimentos, nenhuma decisão do dono mudada; trava no `longvideo.yml` contra pagar voz duas vezes. Linha de hoje em policy-watch.md |
| Geladeira — produção (04:37) | sim, SUCCEEDED (04:37–04:55) | ok | ep66–68 agendados para 26/12 12:00/18:00/21:00 (públicos, COMEDY); QA com 1 re-render cada (reuse_audio); variety_check OK; "detalhes" nos 3; linha de conformidade em policy-watch.md |
| Quem Venceria? — duelos (09:34) | sim, SUCCEEDED (09:34–10:09) | ok | qv15/qv16 agendados para 28/12 12:02/18:02; durações corrigidas para 54,9/54,5 s sem pagar voz; bug do `end_at` no duel.yml corrigido; linha de conformidade em policy-watch.md |
| Geladeira — vídeo longo semanal (sex 10:13) | sim, SUCCEEDED | parcial (superado pelo dono) | Fez "Natal na casa da vó" (coletânea com cenas-ponte) para dom 27/12; às 18:16 o dono proibiu trechos de Shorts em longo e o post virou RASCUNHO (uuid 591704065165052451, conferido: draft = true). No lugar, o especial novo "A Ceia da Vó" (8:38, 16:9) foi feito e agendado para sáb 26/12 19:30 (id 486080624, público) |
| Agente 2 — Caça-falhas (15:23) | sim, SUCCEEDED (15:23–15:27) | ok, 1 detalhe velho | Corrigiu o título de 103 caracteres do 26/12 18:00: **conferi**, o post 485846189 está com 99 caracteres. Os 3 `duel` com falha: **conferi** na API, são só esses 3 (12:59 UTC) e o re-render 51789414835 deu sucesso; nenhuma outra falha nas 46 execuções desde 12:00 UTC. Detalhe: repetiu que o qvl01 tem 7:57, mas desde 10:32 ele tem 8:04 (commit 5b0851d) |
| Insights — Geladeira (16:47) | sim, SUCCEEDED | ok | Studio lido no Chrome do dono (192 inscritos, 60,5% "continuaram a ver"); recomendações "Aplicar já" novas (1ª fala = posse gritada); pediu permissão para o teste de miniaturas |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED | ok | 6ª leitura do Studio (43 inscritos, Brasil 17,8%); qv07 fechou 48 h como o melhor; mesmo pedido de permissão. **Já resolvido:** o prompt dele foi atualizado hoje às 18:30 com o passo 3b (teste de miniaturas e "Vídeo relacionado") e os horários 12:02/18:02 |
| Revisão semanal | não é dia (domingo 27/12) | — | — |
| QV — longo semanal (qui) | não é dia (rodou 24/12) | — | qvl01 agendado 26/12 16:00 (id 485542113, público, 93 caracteres) |

## Publicados hoje (Metricool, 11:00 até agora)

| Horário | Canal | Status | Na planilha de views |
|---|---|---|---|
| 12:00 | Geladeira, pavê (Wy7TYhxLVr0) | PUBLISHED | público, 1.210 views em 7,2 h |
| 12:02 | QV, kodiak x tigre (tjm4vrR1enw) | PUBLISHED | público desde 12:09, 955 views em 7,1 h (134/h) |
| 16:00 | Geladeira, longo da Ceia (coletânea) | PUBLISHED, depois **excluído pelo dono** (18:29) | — |
| 18:00 | Geladeira, Férias parte 1 (gghJP9sRgqk) | PUBLISHED | público, 228 views em 1,2 h |
| 18:02 | QV, tamanduá x onça (52P4wTpN0Ac) | PUBLISHED | público desde 18:04, **só 2 views em 1,2 h** (ver abaixo) |
| 21:00 | Geladeira, nomes da família | PENDING (ainda não é a hora) | — |

Nenhum ERROR/FAILED; nada para republicar. Os 2 canais nunca no mesmo minuto.

**Atenção (não é falha ainda):** o qv10 (tamanduá x onça, 18:02) tinha 2 views com 1,2 h, contra 228 do kodiak com 3,1 h. Pode ser só
atraso da contagem; o Caça-falhas de amanhã confere se ele passou de ~300 em 24 h e, se não, olha no Studio se o vídeo está com
alguma restrição.

## Agenda dos próximos dias (conferida)
- **QV:** 26/12 12:02, 18:02 + longo 16:00; 27/12 12:02, 18:02; 28/12 12:02 (qv15), 18:02 (qv16 Brasil x África). Coberto até 28/12.
- **Geladeira:** 26/12 12:00, 18:00, 21:00 + especial 19:30; 27/12: Shorts saem na produção de amanhã 04:37 (normal); 27/12 16:00
  fica sem longo (o rascunho continua rascunho).

## Consistência entre agentes
- Nenhum agente desfez o trabalho de outro.
- Os relatórios da manhã (longo da Geladeira, Caça-falhas) falam da coletânea e do longo de domingo que o dono depois cancelou: é
  normal (foram escritos antes das 18:16).
- `metrics/events.csv` tem **dois eventos com o número 89** (QV longo e Geladeira longo, ambos de 25/12). Não mexi (o arquivo só
  recebe linhas novas). Instrução abaixo para o Revisor.
- O pedido "dar permissão de Studio ao Insights" veio dos dois agentes; o do QV já foi atendido no prompt; o da Geladeira continua
  aberto porque a tarefa é ligada ao computador do dono (só muda com aprovação no Dell).

## O que eu corrigi
Nada precisou de correção (os posts saíram, as correções do Caça-falhas estão certas). Não mexi no qvl01: é decisão do dono.

## Instruções para amanhã
- **Caça-falhas (26/12):** (1) conferir que o qv10 (52P4wTpN0Ac) ganhou views normais; se tiver menos de 300 em 24 h, ver no Studio
  (ou na API) se está com restrição/processamento e avisar; (2) conferir que o longo do QV das 16:00 e o especial da Geladeira das
  19:30 saíram PUBLISHED e públicos (se o dono mandar segurar o qvl01, conferir que ele está como rascunho); (3) antes de repetir uma
  pendência de dias anteriores, conferir se ela ainda vale (o "qvl01 com 7:57" estava resolvido desde as 10:32).
- **Revisor de regras (26/12):** anotar no CLAUDE.md (bloco dele) que o limite de 100 caracteres do título conta o " #shorts"
  (pedido do Caça-falhas) e que `events.csv` tem o nº 89 repetido: o próximo evento é o **93**, sem renumerar os antigos.
- **QV — produção (26/12):** se o dono decidir manter o qvl01, nenhum Short novo repete fala do longo; se decidir refazer, o
  próximo longo segue o bloco de 25/12 (história nova, nenhuma fala de Short). Nos próximos Shorts, não reaproveitar falas de outro
  episódio (o qv13 de 27/12 tem a mesma frase "TEC-TEC-TEC! Aqui ninguém anda sozinho!" do longo).
- **Insights da Geladeira (sáb/dom):** se o dono aprovar no Dell, subir o teste das 3 miniaturas do especial "A Ceia da Vó" depois
  de 26/12 19:30.

## Precisa do dono:
1. **O longo do Quem Venceria? de amanhã (26/12 16:00) repete falas e histórias de Shorts. Sai assim ou segura?** O qvl01 não usa
   trechos de vídeo (é todo desenhado de novo), mas foi escrito antes da sua regra de hoje às 18:16 e conta 2 histórias que os Shorts
   já contam: o Nº 4 é o tamanduá (o mesmo do Short de hoje 18:02, com falas quase iguais: "Chega mais... Eu dou um ABRAÇO.") e o
   Nº 2 é o bando de queixadas (o mesmo do Short de 27/12 12:02, com a fala idêntica "TEC-TEC-TEC! Aqui ninguém anda sozinho!").
   É uma lista (5 a 1), não uma história com investigação e reviravoltas.
   **Recomendo:** segurar (virar rascunho, como foi feito com o "Natal na casa da vó") e a tarefa de quinta 31/12 fazer um especial
   novo do QV para sáb 02/01 16:00 (já está no prompt dela). Opção (b): deixar sair amanhã, porque não tem trechos de Shorts e só 2
   dos 5 casos se repetem. **Se não responder:** ele sai amanhã às 16:00 como está.
2. **No Dell: deixar o agente de Insights da Geladeira subir o teste das 3 miniaturas e pôr o longo como "Vídeo relacionado" dos
   Shorts novos, no dia em que um longo sair** (como já foi feito no prompt do Insights do QV). Recomendo sim. Sem isso, o especial
   "A Ceia da Vó" de amanhã sai só com a miniatura A e sem a ponte dos Shorts.
3. **27/12 16:00 da Geladeira fica sem longo?** (pergunta do relatório do especial). Recomendo sim, e o próximo especial novo no
   domingo 03/01 16:00. Sem resposta, nada sai em 27/12 16:00 e o rascunho continua rascunho.

Itens antigos já resolvidos (não precisam de resposta): qvl01 com 7:57 (passou para 8:04 sem pagar voz), lembrete das 10:00 do
longo do QV (já rodou; a trava do workflow evitou pagar voz), horários 12:02/18:02 no prompt do Insights do QV (corrigido hoje).
