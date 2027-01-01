# Revisor de regras — 01/01/2027 (03:13)

## Regras do YouTube
Nada novo. Busquei mudanças dos últimos 7 dias e anúncios para os próximos 90 (YPP, conteúdo não autêntico, IA, Shorts): só reaparecem o YPP de 01/02/2027 e a política de conteúdo não autêntico de jul/2026, já registrados. Linha datada em policy-watch.md. Sino do Studio não conferido (sem Chrome).

## O que conferi
- **Metricool (01 a 04/01):** Geladeira cheia até sáb 02/01 18:00 (02/01 12:00 = ep82b ativo, ep82 em rascunho, certo). QV cheio até dom 03/01 18:02. Todos públicos, títulos de 54 a 98 caracteres com " #shorts", nenhum par no mesmo minuto. Hoje sobem só 5 vídeos (Geladeira 12:00, 18:00, 21:00; QV 12:02, 18:02).
- **31/12 21:00** (12 uvas): PUBLISHED (Supervisor 21:14). Sem republicação pendente.
- **Vigia:** a cadeia continuou (31/12 18:19 -> 23:39 -> 01/01 04:59, este em andamento); `localize` e `geladeira-views` rodando a cada ~30 min.
- **Prompts das tarefas ligadas:** o da produção do QV já tem as decisões de 29 a 31/12. O da produção da Geladeira e o da revisão semanal ainda não (ver abaixo). Os de Insights, Caça-falhas, Supervisor, longos e Comentários batem com o CLAUDE.md.

## Problemas encontrados
1. **Buraco de calendário no fim das Férias (06/01):** enchendo "os próximos 3 livres em ordem", a produção de ter 05/01 já chega ao qui 07/01 18:00, antes dos números de 06/01 que você pediu para decidir o uso das 18:00. Sem regra, a produção ficaria sem saber o que pôr.
2. **Vigia marcado como "failure" toda vez:** é a última volta do laço do script (`if [ ... -lt 12 ]` devolve 1 com `bash -e`), não falha de verdade; a cadeia segue. Na troca de um run para outro, dois `geladeira-views` rodam juntos e um falha no git (04:59 de hoje; o seguinte deu certo). Risco: um agente achar que o vigia quebrou e disparar à mão.
3. **"Brasil contra o mundo", "cada um com 48 h":** a revisão semanal roda no domingo, 6 dias depois do episódio de segunda; faltava dizer de onde sai o número de 48 h.
4. **Prompt da produção da Geladeira sem as decisões de 31/12 15:18 (item 2):** tentei atualizar e o modo automático bloqueou a mudança de tarefa agendada (igual ao Supervisor ontem). O prompt da revisão semanal também não cita o teste "Brasil contra o mundo", a medição "Em alta"/"coisa de vó" nem o título "Quando a vó..." do especial de 07/01. Nada quebra: os dois prompts mandam ler o CLAUDE.md, que vale mais.

## O que mudei
- `CLAUDE.md`: bloco novo "REVISOR DE REGRAS 01/01/2027" no topo (só esclarecimentos; nenhuma regra substituída, então nada foi para o HISTÓRICO):
  (1) horários que a produção de hoje enche: Geladeira sáb 02/01 21:00 ("coisa de vó"), dom 03/01 12:00 e 18:00 (Férias parte 10), nenhum com a Kiki; QV seg 04/01 12:02 e 18:02 ("Brasil contra o mundo");
  (2) fim das Férias: o Insights da Geladeira leva a pergunta a você já no dom 03/01; a última parte é a 13 (ter 06/01 18:00); se não houver resposta até a produção de 05/01, o 07/01 18:00 recebe um avulso com callback das Férias, provisório, sem abrir arco novo;
  (3) vigia com "failure" é falso alarme; a conferência continua a mesma; o Caça-falhas pode corrigir o `vigia.yml`;
  (4) a leitura de 48 h do "Brasil contra o mundo" sai da coluna de 48 h de metrics/hootzip_velocity.csv;
  (5) os dois prompts desatualizados e o bloqueio.
- `policy-watch.md`: linha do dia.

## Prompts atualizados
Nenhum. A atualização do prompt da produção da Geladeira foi bloqueada pelo modo automático (motivo dado: proteção contra uma tarefa mudar outra sem supervisão). Não tentei por outro caminho. Não tentei a revisão semanal pelo mesmo motivo.

## Precisa do dono:
1. **O que vai às 18:00 depois das Férias (a partir de qui 07/01)?** Você decidiu em 29/12 que isso volta a você com os números, mas a produção de ter 05/01 já enche o 07/01 18:00. **Recomendo:** responder no resumo de 03 ou 04/01 (o Insights traz os números no domingo). Opções: (a) avulsos "coisa de vó" com callback às 18:00 até "A Geladeira Nova" em fevereiro; (b) um arco curto novo (ex.: com a Kiki); (c) manter 18:00 como capítulo e estender as Férias. **Sem resposta:** o 07/01 18:00 e os seguintes recebem avulsos com callback das Férias, provisórios, sem arco novo, até você decidir.
2. **Atualizar os prompts da produção da Geladeira e da revisão semanal com as suas decisões de 29 a 31/12** (já aprovadas; o modo automático não deixa uma tarefa agendada mudar outra). **Recomendo:** a sessão do resumo das 20:40 aplicar quando você disser "sim". **Sem resposta:** nada quebra, as duas seguem o CLAUDE.md, que já tem tudo.
