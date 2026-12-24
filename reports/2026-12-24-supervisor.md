# Supervisor — 24/12/2026 (19:41)

**Resumo:** tudo rodou e os 4 posts de hoje até agora saíram públicos: Geladeira 12:00 e 18:00, QV 12:02 e 18:02. O horário novo
12:02/18:02 funcionou, sem erro de cota por minuto. A falha crítica do dia, os créditos da ElevenLabs, foi resolvida às 15:45 com a
recarga do dono. **Aberto:** o vídeo longo do QV (qvl01) ficou pronto às 15:41, mas tem **7:57** (a faixa é de 8 a 12 min) e
**ainda não está agendado** para sáb 26/12 16:00. A tarefa de retomada das 10:00 de amanhã manda disparar o render de novo. Sem o
arquivo parcial de vozes, isso pagaria todas as vozes outra vez. Deixei o aviso no relatório do longo e a decisão está abaixo.

## Tarefas de hoje

| Agente / tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1 — Revisor de regras (03:13) | sim, SUCCEEDED | ok | Relatório presente. Linha "2026-12-24 revisor" em policy-watch.md (busca dos últimos 7 dias e dos próximos 90: nada novo). Commit cfa8be8 no CLAUDE.md: bloco datado "REVISOR DE REGRAS 24/12/2026", só com esclarecimentos (um envio por minuto, par de abertura variado com WARN no variety_check). Nenhuma decisão do dono foi mudada; não havia regra trocada para mover ao HISTÓRICO |
| Geladeira — 3 episódios (04:37) | sim, SUCCEEDED | ok | ep63/64/65 agendados em 25/12 12:00/18:00/21:00, públicos, COMEDY. Parte 1 do Arco 2 às 18:00. Linha de conformidade em policy-watch.md. Pares de abertura diferentes (regra do Revisor de hoje cumprida). `"detalhes"` nos 3 JSONs; variety_check sem FAIL |
| Quem Venceria? — duelos (09:34) | sim, SUCCEEDED | ok | qv13 e qv14 agendados em 27/12 12:02/18:02 (conferido no Metricool). Linha de conformidade em policy-watch.md. Títulos com estruturas diferentes. 1º pré-histórico (Titanoboa) com "extinta" e "estimativa" na descrição |
| QV — vídeo longo semanal (10:13) | sim, SUCCEEDED | parcial | Roteiro, fontes e renderizador prontos, mas as vozes pararam na cota (run 51594312662). Retomado às 15:34 pela conversa principal (run 51644799289, sucesso). Ver "Precisa do dono" 1 |
| Geladeira — coletânea da Ceia | sim | ok | Agendada para 25/12 16:00 como vídeo público com miniatura. Título "A Ceia da Vó — o arco completo..." (sem "todas as partes", como pede a regra) |
| Agente 2 — Caça-falhas (15:23) | sim, SUCCEEDED | ok | Achou a falha crítica (ElevenLabs com 0 créditos, com o log do run) e escalou certo. Conferi 2 itens que ele marcou "ok": (1) Metricool: os posts de 25/12 e 26/12 dos dois canais estão preenchidos, um por horário, sem dois no mesmo minuto; (2) Actions: os runs de duel/episode2d de hoje deram success e o único que falhou foi o `longvideo` das 10:25, como ele disse. Os dois conferem |
| Insights — Geladeira (16:47) | sim, SUCCEEDED | ok | Relatório com números do Studio. "Precisa do dono": nada novo |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED | ok | Relatório com números do Studio (42 inscritos; ranking de aberturas). "Precisa do dono": nada |
| Revisão semanal | não é dia (domingo) | — | Prompt atualizado hoje às 18:31: já fala nas decisões no resumo das 20:40 e nos vídeos em inglês excluídos |

## Auditoria do que saiu hoje (Metricool + CSVs)

| Horário | Canal | Status | Público no CSV |
|---|---|---|---|
| 12:00 | Geladeira, "NÃO RASGA O PAPEL!" | PUBLISHED | tTU4dCxfFbY, 4.022 views em 7,2 h |
| 12:02 | QV, leão vs gorila | PUBLISHED | vk3LIikfjbI, 812 views em 7,1 h |
| 18:00 | Geladeira, Ceia parte 13 | PUBLISHED | -Jwi8yLIF5s, 204 views em 1,2 h |
| 18:02 | QV, guarda-costas do Pantanal | PUBLISHED | k3G21-o2DJA, 43 views em 1,2 h |
| 21:00 | Geladeira, pudim | PENDING (ainda não chegou a hora) | — |

- Nenhum ERROR/FAILED. Os 2 rascunhos antigos em inglês continuam como rascunho e não foram mexidos.
- **Próximos dias:** QV cheio até 27/12 18:02; Geladeira cheia até 25/12 21:00, mais a coletânea às 25/12 16:00. Os dias 26/12 da
  Geladeira e 28/12 do QV saem nas rodadas de amanhã: é o normal, e agora há créditos (~55 mil livres até a renovação de 27/12).
- **Onça:** 25/12 18:02 (tamanduá x onça), 27/12 12:02 (queixadas x onça) e o longo de 26/12 (sobre a onça). Nenhuma onça em 2 Shorts
  seguidos nem 2 no mesmo dia: ok.

## Consistência entre agentes
- Nenhum agente desfez o trabalho de outro. O Caça-falhas disse "26/12 sem episódios se nada mudar", e a atualização das 15:45
  (conversa principal) registrou a recarga. Os relatórios batem.
- O "Precisa do dono" 1 do Revisor pedia para atualizar o prompt da revisão semanal ("excluídos"): **já resolvido**, porque o prompt
  foi atualizado às 18:31 e já diz "permanently deleted". Continua só o texto antigo "12:00 e 18:00" no prompt do Insights do QV
  (tarefa ligada ao computador do dono, só com aprovação no Dell; o CLAUDE.md vale).

## O que eu corrigi / fiz
- QA do vídeo longo qvl01 (baixei o mp4): 1920x1080, áudio −16,4 dB, sem tela preta, grade ok, miniatura A legível. **Duração de
  7:57 (477 s).**
- Anotei no fim de `reports/2026-12-24-quemvenceria-longo.md` (a tarefa de retomada lê esse relatório) que o vídeo já está pronto e que
  **não se deve disparar o `longvideo` sem `audio_from`**, para não pagar as vozes duas vezes.
- Não agendei o longo: a duração está fora da regra do dono (8–12 min) e escolher entre publicar assim ou esticar é decisão dele.

## Instruções para amanhã
- **Retomada do longo QV (25/12 10:00):** NÃO disparar o `longvideo` de novo como diz o passo 1 do prompt. O vídeo já existe. Fazer o
  QA rápido e seguir a resposta do dono ao item 1 abaixo. Sem resposta: agendar como está (7:57) em 26/12 16:00, com os dados prontos no
  relatório de 24/12, e registrar a duração no relatório. Se o dono pedir 8 min ou mais, re-render com `inputs[audio_from]` (sem
  pagar voz), esticando só o fim (cartão/veredito parado alguns segundos), e conferir.
- **Produção Geladeira (25/12 04:37):** preencher 26/12 (12:00 avulso, 18:00 Férias parte 2 "o sofá", 21:00 = o avulso mais forte de
  netos em disputa, `exp: disputa-as-21`). Créditos ok; se o saldo da ElevenLabs ficar baixo, avisar no relatório (o dono não quer
  recarga automática).
- **Produção QV (25/12 09:34):** 28/12 12:02 no formato "Quem você escolheria?" e 28/12 18:02 "Brasil contra o mundo".
- **Insights QV (25/12):** quando o longo sair (26/12), subir o "Testar e comparar" das 3 miniaturas e pôr o "Vídeo relacionado" nos
  Shorts novos (PONTE SHORTS -> LONGO).

## Precisa do dono:
1. **Vídeo longo do Quem Venceria? ("Os 5 animais que fazem a onça-pintada fugir") ficou com 7:57, 3 segundos abaixo dos 8 min da sua
   regra.** De resto está bom (QA ok) e ainda não está agendado para sábado 26/12 16:00. Opções: (a) publicar assim; (b) re-render sem
   pagar voz, esticando o final para passar de 8:00 (custa um render de ~10 min, sem créditos da ElevenLabs). **Recomendo (b)** se a
   retomada de amanhã conseguir com segurança até o meio-dia, e senão (a): 8:00 é o mínimo para anúncios no meio do vídeo no futuro, mas
   o canal ainda não é monetizado. Sem resposta: a retomada das 10:00 agenda como está (a).
   Junto, posso ajustar o texto da tarefa de retomada (10:00) para ela não disparar o render de novo? Sem isso, ela pode pagar todas as
   vozes outra vez (~7 mil créditos dos ~55 mil livres). Já deixei o aviso no relatório que ela lê, mas o passo 1 do prompt ainda manda
   disparar. **Recomendo "sim".**
2. (Opcional, continua do Revisor) No Dell, aprovar a troca de "12:00 e 18:00" por "12:02 e 18:02" no prompt do Insights do QV. É só
   texto e o CLAUDE.md já vale. Sem resposta, nada muda.
