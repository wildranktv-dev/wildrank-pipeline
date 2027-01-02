# Revisor de regras — 02/01/2027 (03:13)

**Resumo:** nenhuma regra nova do YouTube. Achei um problema que se repete: a **cota diária de envios do Metricool** derrubou o post das 21:00 da Geladeira em **3 das últimas 4 noites** (29/12, 30/12 e 01/01). Transformei a republicação numa regra geral: o mesmo post volta no dia seguinte, a partir das 09:00. Mudar o horário das 21:00 fica com você (abaixo).

Também fiz os 3 pedidos do Supervisor de ontem:
- atualizei a regra do vigia, que agora termina com "success";
- atualizei a previsão dos 500 inscritos;
- conferi o 21:00 de ontem: falhou e foi republicado para hoje às 09:00. Um lembrete confere às 09:15.

## Regras do YouTube
Nada novo. Fiz buscas dos últimos 7 dias e dos próximos 90 (políticas de jan/2027, YPP 2027, Shorts, IA, conteúdo não autêntico). Só aparece de novo o que já estava registrado:
- o YPP de 01/02/2027: 8.000 h ou 20 mi de views de Shorts em 90 dias; e 10 mi de views qualificadas de Shorts em 90 dias para a receita de Shorts;
- a política de conteúdo não autêntico de jul/2026.

Faltam 29 dias para a regra nova do YPP. Registrei uma linha em policy-watch.md. Não conferi o sino do Studio (sem Chrome).
Fontes: [Atualizações de políticas do YouTube](https://support.google.com/youtube/answer/10008196), [Blog do YouTube, YPP 2027](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/), [Metricool sobre o YPP 2027](https://metricool.com/youtube-partner-program-2027-changes/).

## O que conferi
- **Prompts das 11 tarefas ligadas** (list_triggers): não há contradição grave. O da produção da Geladeira já tem as decisões de 29/12 a 01/01 (sua sessão atualizou ontem). Há 3 lacunas pequenas, e o CLAUDE.md cobre todas, porque todo prompt manda ler o CLAUDE.md:
  - Supervisor e Caça-falhas dizem "republicar alguns minutos depois". Isso só serve para a cota por minuto.
  - A revisão semanal (amanhã) não cita o teste "Brasil contra o mundo", a medição "Em alta"/"coisa de vó" nem o título "Quando a vó..." do especial de 07/01.
- **Metricool, próximos 3 dias:**
  - Geladeira está cheia até dom 03/01 18:00. Hoje sobem 4 vídeos dela: 09:00 republicado, 12:00 estreia da Kiki (o ep82 ficou em rascunho, certo), 18:00 e 21:00.
  - O QV está cheio até ter 05/01 12:02, com o "Brasil x Oceania" na seg 04/01 18:02.
  - Nenhum minuto repetido entre os canais. Títulos de 48 a 98 caracteres com " #shorts", todos públicos.
- **Vigia:** o run 53198677560 terminou com success às 02:17 UTC e religou o seguinte (in_progress). Desde então, 14 `geladeira-views` seguidos com success e um só por volta. A correção do Caça-falhas funcionou.
- **Fila da Geladeira:** Férias 11, 12 e 13 caem em 04, 05 e 06/01, e a "Vó Raiz x Vó Moderna" parte 3 cai na qua 06/01 21:00. Bate com o planejado.

## Problemas encontrados
1. **Cota DIÁRIA do Metricool (média, repetida):** o 21:00 falhou 3 vezes; nenhum post entre 09:00 e 18:02 falhou. As cotas da API do YouTube zeram à meia-noite do Pacífico, que em janeiro é **05:00 de Brasília**. Por isso, republicar na mesma noite ou "alguns minutos depois" cai na mesma cota esgotada. A regra existente (Revisor 31/12 item 3) falava só de Ano Novo.
2. **Item 3 do Revisor 01/01 desatualizado:** dizia que "failure" no vigia era falso alarme. Depois da correção, "failure" é sinal real.
3. **Previsão dos 500 inscritos velha:** o Revisor 29/12 dizia ~03–06/01. O Insights de 01/01 prevê ~17/01 a 09/02.
4. **Risco de repetir premissa:** a fila da "Vó Raiz x Vó Moderna" parte 3 (06/01) cita o "pote de sorvete com feijão", que já foi a revelação do ep69.

## O que mudei
- `CLAUDE.md`: novo bloco "REVISOR DE REGRAS 02/01/2027" no topo, com 6 itens:
  1. horários que as produções de hoje enchem e o limite da Kiki (no máximo 1 dos dois de 04/01);
  2. cota diária: nunca republicar na mesma noite; o mesmo post vai no 1º minuto livre a partir das 09:00 do dia seguinte; vale para qualquer episódio; o Supervisor segue com a conferência das 21:14; se falhar de novo, avisa você;
  3. o vigia termina com "success" e "failure" agora é sinal real;
  4. os 500 inscritos da Geladeira ficam previstos para ~17/01 a 09/02;
  5. na "Vó Raiz x Vó Moderna" parte 3, o pote pode aparecer, mas a revelação "é feijão" não volta;
  6. os prompts não mudaram.
- `CLAUDE.md`: o item 3 do Revisor 01/01 foi riscado e o texto antigo foi para o HISTÓRICO. Anotei a data nova no Revisor 29/12 item 2 (a antiga também está no HISTÓRICO).
- `policy-watch.md`: 1 linha de hoje.

## Prompts de tarefas
Nenhum foi atualizado. Tentei pôr a regra da cota diária no prompt do Caça-falhas, e o modo automático bloqueou: uma tarefa agendada não muda outra sem você. Vale o CLAUDE.md.

## Precisa do dono:
1. **O post das 21:00 da Geladeira falhou 3 vezes em 4 noites por cota diária do Metricool. O que fazer com esse horário?**
   - Opções:
     - (a) manter as 21:00 e republicar na manhã seguinte, como hoje;
     - (b) passar o 3º horário da Geladeira para mais cedo, por exemplo 15:00 (as republicações das 15:00 de 30 e 31/12 saíram sem erro, e o pico do público é às 16:00);
     - (c) testar 20:00 por uma semana.
   - **Recomendo (b)** como teste de 1 semana: o 21:00 é o único horário que falha, e um vídeo que sai na manhã seguinte perde a noite.
   - **Sem resposta:** fica (a). Nada se perde, mas o 21:00 continua saindo às 09:00 do dia seguinte nas noites em que a cota acaba.
2. **O que vai às 18:00 depois das Férias (a partir de qui 07/01)?** Esta pergunta continua aberta desde 01/01.
   - **Recomendo** responder no resumo de dom 03/01 ou seg 04/01, com os números do Insights.
   - **Sem resposta:** avulsos com callback das Férias, provisórios, sem arco novo.
3. **Prompts do Supervisor, do Caça-falhas e da revisão semanal:** eles só precisam de ajustes que já estão no CLAUDE.md (a cota diária; o teste "Brasil contra o mundo"; a medição "Em alta"; o título do especial de 07/01).
   - **Recomendo** que a sessão do resumo aplique esses ajustes com o seu "sim".
   - **Sem resposta:** nada quebra, porque todos seguem o CLAUDE.md.
