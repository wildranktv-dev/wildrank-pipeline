# Revisor de regras — 27/12/2026 (03:13)

## Regras do YouTube
**Nada novo** nos últimos 7 dias e nada novo anunciado para os próximos 90. Só reaparecem itens já registrados em policy-watch.md:
o YPP de 01/02/2027 (8.000 h ou 20 mi de views de Shorts para entrar; piso de 10 mi de views de Shorts em 90 dias para continuar
recebendo dos Shorts; teste de "canal ativo": 1.000 h/ano, ou 1 mi de views de Shorts/90 d, ou 2 longos ou 5 Shorts a cada 90 dias)
e a política de conteúdo não autêntico (jul/2026). Nossos dois canais passam no teste de canal ativo com folga (Shorts todo dia).
Linha anotada em policy-watch.md. Sino do Studio não conferido (sessão sem Chrome).

## O que conferi
- CLAUDE.md inteiro, policy-watch.md, os relatórios de 26/12 (Supervisor, Caça-falhas, Revisor) e as filas de temas.
- Os prompts das 11 tarefas ligadas (list_triggers).
- Metricool de 27 a 30/12:
  - **QV:** 6 Shorts públicos, um por horário, de 27/12 12:02 a 29/12 18:02; títulos de 61 a 81 caracteres com " #shorts".
    30/12 ainda vazio (a produção de hoje 09:34 preenche; 16:00 de quarta é do longo).
  - **Geladeira:** 27/12 às 12:00, 18:00 e 21:00, públicos (57 a 92 caracteres). "Natal na casa da vó" (27/12 16:00) continua
    **rascunho**, como você decidiu. 28/12 vazio (a produção das 04:37 preenche).
  - Nenhum par de posts no mesmo minuto.

## Problemas encontrados
1. **Datas antigas dos longos ainda escritas no CLAUDE.md** (pedido do Supervisor): o bloco de 25/12 23:41 dizia "QV sáb 02/01" e
   "Geladeira dom 03/01"; a seção do QV e outros 3 blocos diziam "sábado/domingo 16:00". A sua decisão de 26/12 18:34 manda ler
   quarta e quinta, mas uma tarefa podia ler a data errada.
2. **topics-hootzip.md ainda dizia que o 1º especial do QV sai em 02/01.** É o arquivo que a tarefa do longo lê amanhã (seg 28/12);
   o certo é quarta 30/12 16:00.
3. **A lista do que o especial de Ano Novo (31/12) não pode usar estava incompleta** (pedido do Supervisor): faltavam a sobra da
   ceia/Peru em pedaços, o almoço do dia 1º, as Férias partes 5, 6 e 8 e a "Vó Raiz x Vó Moderna" parte 2. E o detalhe "relógio"
   aparecia ao mesmo tempo como ideia de partida do especial e como exemplo de detalhe para os Shorts: os dois iam usar a mesma coisa.
4. **Prompts ainda divergentes** (já pedidos ontem, sem resposta): produção da Geladeira (mensagem direta sempre; "25–45 s";
   título sem dizer que o " #shorts" conta) e revisão semanal ("Short em mais de um longo"). O Insights do QV ainda fala em "longo aos
   sábados" (tarefa ligada ao seu computador). O CLAUDE.md vale mais em todos os casos, então nada sai errado.

## O que mudei
- **CLAUDE.md:** bloco novo "REVISOR DE REGRAS 27/12/2026" com 2 esclarecimentos: (1) datas dos longos (QV quarta, Geladeira
  quinta; sáb 02/01 e dom 03/01 sem longo); (2) ordem das tarefas da semana do Ano Novo, a lista do que o especial não usa e o
  detalhe "relógio / hora certa" reservado ao especial.
- **CLAUDE.md:** datas antigas riscadas no bloco de 25/12 23:41, com a data nova ao lado; "sábado/domingo 16:00" marcados nos blocos
  de 21/12 14:47, 24/12 00:45, Revisor 24/12 e na seção do QV. O texto antigo foi para o HISTÓRICO no mesmo commit.
- **topics-hootzip.md:** longo do QV = quarta 30/12 16:00, feito pela tarefa de segunda 28/12; sáb 02/01 sem longo.
- **topics-geladeira.md:** lista completa do que o especial de 31/12 não usa, "relógio" reservado a ele, e a tarefa do especial
  passa a anotar os detalhes dela para as produções de 29 a 31/12.
- **policy-watch.md:** linha da checagem de hoje.

## Prompts de tarefas
**Nenhum atualizado.** As correções que faltam já estão com você desde ontem (abaixo). Não tentei de novo, porque ontem o sistema
recusou: mudar outra tarefa numa execução automática precisa do seu "sim".

## Precisa do dono:
1. **(continua aberto desde 26/12) Posso corrigir o texto de 2 prompts?** (a) Produção da Geladeira: mensagem direta só para falha
   crítica, título ≤ 100 caracteres contando o " #shorts", duração 30–45 s; (b) revisão semanal: "nenhum trecho de Short em vídeo
   longo" no lugar de "Short em mais de um longo". Nenhuma decisão sua muda. **Recomendo "sim".** A revisão semanal roda hoje 10:23
   com o texto antigo, mas lê o CLAUDE.md, que vale mais. **Se não responder:** nada muda nos prompts.
2. **(continua aberto) Prompt do Insights do QV:** ainda diz "vídeo longo aos sábados 16:00". Só muda com a sua aprovação numa
   conversa no Dell. **Recomendo aprovar** quando estiver no Dell. **Se não fizer:** o agente segue o CLAUDE.md (quarta).

Fontes: [Blog do YouTube — YPP 2027](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) ·
[Central de Ajuda — Mudanças no YPP](https://support.google.com/youtube/answer/12843009?hl=en-IN) ·
[OutlierKit — as duas cláusulas do YPP 2027 (12/08, atualizado 03/11/2026)](https://outlierkit.com/resources/youtube-partner-program-changes-2027/) ·
[Tubefilter — regras de anúncios dos Shorts (10/08/2026)](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/) ·
[TechRepublic — conteúdo de IA e baixa qualidade](https://techrepublic.com/article/news-youtube-ai-video-monetization-rules)
