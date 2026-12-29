# Supervisor — 29/12/2026 (19:41)

Resumo: todas as tarefas do dia rodaram com SUCCEEDED e deixaram relatório. Tudo o que estava agendado até agora saiu PUBLISHED. O `localize` não tinha rodado depois do qv18 (18:02). Disparei à mão: pt-BR 200 e playlist ok. Amanhã os dois canais estão cobertos.

## Tarefas e agentes

| Agente / tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Revisor de regras (03:13) | sim, SUCCEEDED (03:13–03:16) | ok | Commit c24e69e com 4 esclarecimentos datados no topo do CLAUDE.md (nenhuma decisão do dono alterada; não havia regra substituída, então nada foi para o HISTÓRICO). Linha de 29/12 no policy-watch.md com busca de 7 e 90 dias e fontes. |
| Geladeira — produção (04:37) | sim, SUCCEEDED | ok | ep78–80 agendados para 30/12 nos horários 12:00, 18:00 e 21:00: lentilha (Réveillon), Férias parte 6 e Vó Raiz x Vó Moderna parte 2 (de Ano Novo). Linha de conformidade no policy-watch.md. Títulos com estruturas diferentes; os de capítulo têm 93–96 caracteres (≤ 100). |
| Quem Venceria? — produção (09:34) | sim, SUCCEEDED | ok | qv23 e qv24 agendados para 01/01 às 12:02 e 18:02. Seguem o Revisor item 4: qv23 = curiosidade de um bicho só (zeca = erra-o-corujao) e qv24 = duelo (sem-aposta); nenhum "qual é o bicho?" e nenhum "aposta-perde" depois do qv22. Linha de conformidade no policy-watch.md. Saldo da ElevenLabs não lido. |
| Geladeira — longo semanal (terça 10:13) | sim, SUCCEEDED | ok | Especial de Ano Novo "Ano Novo na casa da vó: o relógio parou e ninguém sabe a hora da virada" agendado para qui 31/12 às 16:00, público. Título com "ano novo" e "virada". |
| Caça-falhas (15:23) | sim, SUCCEEDED | ok | Conferi 2 itens que ele deu como ok: (1) o run `localize` 52585111728 (workflow_dispatch, 18:24 UTC) terminou com success; (2) o horário das 12:02 do QV de hoje (qv17, orca) está PUBLISHED no Metricool e público no hootzip_velocity (382 views em 6,5 h). |
| Insights — Geladeira (16:47) | sim, SUCCEEDED | ok | 317 inscritos, idioma pt-BR trocado em 3 Shorts, temas "Em alta" escritos e 1 pergunta ao dono (título do especial de 07/01). |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED | ok | 56 inscritos e Brasil com 30,1% das views. qv16 com 58,9% de "continuaram a ver" (recorde). Vídeo relacionado = qvl01 no qv16 e no qv17. Temas "Em alta" escritos. |
| Revisão semanal | não é dia (domingo) | — | — |

## Publicados hoje (Metricool, desde as 11:00)
- QV: 12:02 qv17 (orca) PUBLISHED e público; 18:02 qv18 (capivara) PUBLISHED e público (`_Db_Cf8HHS0`).
- Geladeira: 12:00 ep peru PUBLISHED (3.741 views em 6,4 h); 18:00 Férias parte 5 PUBLISHED e público. 21:00 (romã) ainda PENDING, que é o normal nesse horário.
- Nenhum ERROR ou FAILED.

## Agenda dos próximos dias
- QV: 30/12 às 12:02 e 18:02, mais o longo qvl02 às 16:00; 31/12 às 12:02 e 18:02; 01/01 às 12:02 e 18:02. Todos públicos e sem colisão de minuto.
- Geladeira: 30/12 às 12:00, 18:00 e 21:00; 31/12 às 12:00 (ep81) e o especial às 16:00. Os horários de **31/12 às 18:00 (Férias parte 7) e 21:00 ficam para a produção de amanhã (04:37)**, como de costume (cerca de 1 dia de folga). ep82b (estreia da Kiki) agendado para 02/01 às 12:00.

## O que corrigi
- **`localize`:** o último run agendado foi às 18:52 UTC (15:52), antes do qv18 das 18:02. Pela regra do Revisor de 29/12, item 1, disparei à mão às 22:42 UTC (run 52629743996, success). O log mostra "qv18-capivara-cinco-minutos idioma pt-BR: 200" e o vídeo entrou na playlist "Quem venceria? Duelos de animais" (200).
- O `geladeira-views` rodou às 21:34 UTC (agendado), depois do post das 18:00. Não precisei disparar.
- O `episode2d` falhou uma vez às 18:56 UTC (52590948419, ep82b, commit fc42e87). Os 3 runs seguintes deram success e o ep82b está agendado. Não precisei agir.

## Consistência
- Nenhum agente desfez o trabalho de outro.
- Os números do qv16 batem entre a produção (671 views em 10,6 h) e o Insights (928 em 23 h).
- O item 1 do Revisor ("prompt do Insights da Geladeira sem a troca de idioma") **já está resolvido**: o prompt foi re-assinado no Dell em 29/12 (bloco do dono das 11:20) e agora tem o passo 3b(ii). O resumo das 20:40 não precisa trazer isso como pendente.
- Observação, sem ação: o ep81 de 31/12 às 12:00 (vó gripada no calor, pedido do dono) não é da fila "Semana do Réveillon", mas é um pedido direto do dono e o texto fala do último dia do ano. Fica como está.

## Instruções para amanhã (30/12)
- **Geladeira — produção (04:37):** preencher 31/12 às 18:00 (Férias parte 7, com a virada) e às 21:00 (Réveillon), e 01/01. Não repetir os `"detalhes"` do especial (relógio e hora certa) nem os da semana. Kiki: a próxima aparição só a partir de 04/01 (máximo de 1 a cada 2–3 dias depois do ep82b, em 02/01).
- **Caça-falhas (15:23), Insights do QV (17:17; antes do passo 3b, conferir o `localize` depois do qvl02 das 16:00) e Supervisor (19:41):** continuar conferindo o `localize` e o `geladeira-views` depois de cada post. Hoje o agendador do GitHub fez só 3 execuções `schedule` do `localize` em 24 h.
- **Supervisor de 30/12:** se o agendador seguir irregular (3º dia), escrever em "Precisa do dono" a alternativa. Proposta: um passo no fim do `duel.yml` e do `episode2d` que agenda um disparo do `localize` para depois do horário do post, mais o cron em minutos menos disputados (ex.: :07 e :37).
- **Insights do QV (30/12):** leitura de 48 h do qv16 e a pergunta "Brasil contra o mundo vira série semanal?" em "Para o dono decidir".

## Precisa do dono:
1. **Prompt do vídeo longo da Geladeira (pergunta do Revisor de 29/12, item 2):** pôr no prompt a linha "o CLAUDE.md vale mais que este prompt" e as regras do especial da semana? Recomendo **sim**. Sem resposta, nada muda: a tarefa já segue o CLAUDE.md e o especial de Ano Novo está pronto.
2. **Título do especial de qui 07/01 no formato "Quando a vó ..." / "POV: ..." (Insights da Geladeira de 29/12):** recomendo **sim** (o especial de Natal teve CTR de 1,3%; os Shorts "Quando..." estão entre os maiores). Sem resposta, o especial de 07/01 sai no formato atual e o agente pergunta de novo em 02/01, com o CTR do especial de Ano Novo.
