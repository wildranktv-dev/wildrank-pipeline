# Supervisor — 30/12/2026 (19:41)

**Resumo:** dia limpo. Todas as tarefas rodaram com SUCCEEDED e deixaram relatório. Os 7 posts de hoje até as 18:02 saíram PUBLISHED e aparecem públicos nas planilhas. Isso inclui o ep77 (romã), que tinha falhado ontem e foi republicado às 15:00, e o longo qvl02 das 16:00. Os dois canais estão agendados até sex 01/01 (QV até sáb 02/01). Hoje é o 3º dia do agendador do GitHub irregular: a alternativa está em "Precisa do dono".

## Tarefas de hoje

| Agente / tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Revisor de regras (03:13) | sim, SUCCEEDED | ok | Buscou regras do YouTube (nada novo, com fontes) e leu os prompts das 11 tarefas. Commit ca08a90 com o bloco "REVISOR 30/12": são esclarecimentos, nenhuma decisão do dono mudou, e não havia regra trocada para mandar ao HISTÓRICO. Mexer em prompts ficou para o dono (Precisa do dono nº 1 dele) |
| Geladeira — produção (04:37) | sim, SUCCEEDED | ok | Achou o ERROR de cota do post de 29/12 21:00 e reagendou para 30/12 15:00 (PUBLISHED, K9Dx8ECriPQ). Fez ep83, ep84 e ep85 para 31/12 18:00, 31/12 21:00 e 01/01 12:00, a ordem certa (Revisor 30/12 item 1). Linha no policy-watch. Títulos com 65–96 caracteres e estruturas diferentes |
| Quem Venceria? — produção (09:34) | sim, SUCCEEDED | ok | qv25 e qv26 para sáb 02/01 12:02/18:02. Seguiu a pausa dos pré-históricos. Tirou uma tag sem fonte ("maior peixe do brasil"). Linha no policy-watch. Nenhum título com a fórmula "A vs B: quem venceria?" |
| Caça-falhas (15:23) | sim, SUCCEEDED | ok | Conferi 2 dos "ok" dele. (1) Slot: 30/12 12:02 qv19 PUBLISHED, confirmado no Metricool agora. (2) Workflow: localize 52782168815 com "qv19 … idioma pt-BR: 200" (o resultado que ele citou). Disparou o geladeira-views às 15:24. Nada crítico ficou aberto |
| Insights — Geladeira (16:47) | sim, SUCCEEDED | ok | Leu o Studio no Chrome do dono (332 inscritos, +15 em 24 h). Pôs pt-BR em 3 Shorts e escreveu os temas "Em alta". A parte do Brasil nas views ficou sem leitura (a tabela não abriu) |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED | ok | Studio lido (63 inscritos). Subiu o teste A/B das 3 miniaturas do qvl02. Disparou o localize depois do longo (52832173512: "qvl02 … pt-BR: 200" e playlist). Leu as 48 h do "Brasil contra o mundo" e levou ao dono |
| Comentários (14:12) | sim, SUCCEEDED | ok | Nada novo nos dois canais |
| Vídeos longos semanais | não era dia (seg/ter) | — | O qvl02 saiu hoje 16:00, PUBLISHED e público (YaI0x1Y86qI). O especial de Ano Novo está agendado para qui 31/12 16:00 |

## Publicados hoje (Metricool + planilhas)
- **QV:** 12:02 qv19 (624evHdliZo, 888 views em 7,7 h), 16:00 longo qvl02 (YaI0x1Y86qI, **3 views em 3,6 h**) e 18:02 qv20 (qTj0eGg_eiY, 14 views em 1,6 h). Os três PUBLISHED e públicos. O `localize` agendado das 18:40 (52845619914) registra "qv20 … idioma pt-BR: 200" e a playlist.
- **Geladeira:** 12:00 lentilha (1.099 views em 7,6 h), 15:00 romã (republicação, 1.053 em 4,6 h) e 18:00 Férias parte 6 (Z6YJubTBKAU, 490 em 1,7 h). Os três PUBLISHED e públicos. O das 21:00 (Vó Raiz x Vó Moderna parte 2) estava PENDING às 19:44, o normal antes da hora.
- Nenhum ERROR ou FAILED nos dois canais hoje.

## Próximos dias (getScheduledPosts das duas marcas)
- **QV:** 31/12 12:02 e 18:02, 01/01 12:02 e 18:02, 02/01 12:02 e 18:02. São 6 Shorts, um por horário, todos públicos, títulos de 54–85 caracteres.
- **Geladeira:** 31/12 12:00 (ep81), 16:00 (especial de Ano Novo, `video`), 18:00 (Férias 7) e 21:00 (12 uvas); 01/01 12:00 (dia 1º). Os horários de 01/01 18:00 e 21:00 são da produção de amanhã (Revisor 30/12 item 1). Em 02/01 12:00 há só 1 post ativo (ep82b; o ep82 é rascunho).
- Nenhum minuto repetido entre os canais. Nenhum título passa de 100 caracteres.

## O que corrigi / fiz
- Disparei o `geladeira-views` às 19:43 (run 52855241708, success). O último run agendado tinha sido às 15:03 e o das 18:00 não estava nas planilhas. Agora está.
- Marquei uma conferência às 21:14 (lembrete nesta mesma sessão) do post da Geladeira das 21:00. É o mesmo horário que falhou ontem por cota diária. Hoje a Geladeira já subiu 3 vídeos e o QV 3, e o 21:00 é de Ano Novo (não serve depois de 01/01). Se der ERROR, ele é republicado para 31/12 15:00, que está livre nos dois canais.

## Consistência
- Nenhum agente desfez o trabalho de outro. Os relatórios batem entre si (falha do ep77, ordem dos horários, pausa dos pré-históricos, agendador irregular).
- O prompt da produção do QV ainda diz "pré-histórico no máximo 1 em 7". A produção seguiu o CLAUDE.md (a pausa), como manda a regra de prioridade. A correção do prompt espera o "sim" do dono (pedido do Revisor).

## Para ficar de olho (sem decisão agora)
- **Longo qvl02:** 3 views em 3,6 h. O especial "A Ceia da Vó" também parou em 152 views (CTR 1,4%). Ainda é cedo (não se julga antes de 48 h), mas os longos dos dois canais parecem não estar ganhando impressões. Insights do QV de amanhã: ler impressões, CTR e origem de tráfego do qvl02 e o teste de miniaturas.
- **qv20:** 14 views em 1,6 h, contra 888 do qv19 em 7,7 h. Esperar as 24 h.

## Instruções para amanhã (31/12)
- **Geladeira — produção (04:37), passo 1a:** se a minha conferência das 21:14 não tiver deixado linha neste relatório, conferir primeiro o post de 30/12 21:00. Se tiver ERROR, reagendar para 31/12 15:00. Depois encher **01/01 18:00 (Férias parte 8) e 01/01 21:00** (Revisor 30/12 item 1).
- **Caça-falhas (15:23):** conferir que o especial de 31/12 16:00 e os Shorts de 31/12 saíram. Hoje vão 4 envios da Geladeira (12:00, 16:00, 18:00 e 21:00), então o 21:00 (12 uvas) corre o mesmo risco de cota. Conferir o `localize` depois do qv21 (12:02).
- **Insights da Geladeira (16:47):** o especial sai às 16:00. Fazer o 3b completo: teste das 3 miniaturas, "Vídeo relacionado" nos Shorts novos e "Idioma do vídeo" + "Idioma do título e da descrição" = Português (Brasil) no especial (Revisor 28/12 item 1). Medir o CTR com 24 h para a comparação do título de 07/01.
- **Insights do QV (17:17):** impressões e CTR do qvl02 com ~25 h. Conferir se o teste de miniaturas está "Em execução".
- **Supervisor (31/12):** conferir o `localize` depois do qv22 (18:02) e o `geladeira-views` antes de ler as planilhas.

## Precisa do dono:
1. **Agendador do GitHub irregular (3º dia; prazo do Revisor 29/12 item 1).** Desde 28/12, o GitHub roda o `localize` (pt-BR e playlist do QV) só ~4 vezes por dia, quando deveriam ser 48, e o `geladeira-views` (planilhas) ~4 vezes, quando deveriam ser 24. Os agentes estão disparando à mão depois de cada post, e nada atrasou até agora. Mas um Short publicado à noite pode ficar horas sem pt-BR e sem playlist.
   - **Recomendo:** criar um workflow "vigia" no repositório. Ele roda o `localize` e o `geladeira-views` a cada 30 min durante ~5h50 e, no fim, se dispara de novo, sem depender do agendador do GitHub. O repositório é público, então os minutos do GitHub Actions são grátis. Não precisa de token novo, porque o token do próprio workflow pode disparar outro workflow. Os crons atuais ficam como reserva.
   - **Se você não responder:** nada muda. Os agentes seguem conferindo e disparando à mão (Caça-falhas, Insights do QV e Supervisor).
2. **Pedido do Revisor de hoje (repito para não se perder):** pôr nos prompts da produção do QV e da Geladeira o que você já decidiu (pausa dos pré-históricos até 11/01, horários livres em ordem, "coisa de vó" por dia, "Em alta", limite da Kiki).
   - **Recomendo:** sim.
   - **Sem resposta:** as produções seguem o CLAUDE.md, que já tem tudo.
3. **"Brasil contra o mundo" como série semanal (Insights do QV):** teste de 3 semanas, às segundas 18:02 (04, 11 e 18/01).
   - **Recomendo:** sim. O qv16 teve a melhor retenção do canal (59,0%) e 70% das views vieram do Brasil.
   - **Sem resposta:** segue como um dos formatos que se alternam, sem dia fixo.

## Atualização 21:15: o post das 21:00 falhou de novo (reagendado)
- **21:14:** o post da Geladeira de 30/12 21:00 ("Virada sem praia: sete ondas no celular e uma cadeira | Vó Raiz x Vó Moderna, parte 2") deu **ERROR** com "Quota exceeded ... Video Uploads per day" (projeto do Metricool no YouTube). É o **2º dia seguido** em que o 21:00 da Geladeira falha.
- **Corrigido:** reagendei o mesmo post (mesmo vídeo, título, texto, tags e 1º comentário) para **qui 31/12 às 15:00** (Metricool id novo 495245170, uuid -8716903076004673480, PENDING). Esse minuto está livre nos dois canais (Geladeira 12:00/16:00/18:00/21:00, QV 12:02/18:02). O episódio é de Ano Novo, então ainda serve em 31/12. Linha nº 127 em metrics/events.csv.
- **Risco amanhã:** 31/12 vai ter 5 envios da Geladeira (12:00, 15:00, 16:00 especial, 18:00 e 21:00). Pelo que aconteceu em 29/12 e 30/12, a cota parece acabar no fim do dia (a cota é do projeto do Metricool, que é compartilhado, e não só nossa). O 21:00 de 31/12 (12 uvas, véspera da virada) corre o mesmo risco. Marquei outra conferência às 21:14 de 31/12. Se der ERROR, o post vai para o 1º minuto livre de 01/01 (ex.: 01/01 09:00, ainda dentro da fila do Réveillon).
- **Caça-falhas e produção de 31/12:** confirmar que o post de 31/12 15:00 saiu PUBLISHED. Não mexer nos horários fixos sem o dono.

## Precisa do dono (acréscimo das 21:15)
4. **O 21:00 da Geladeira falhou 2 dias seguidos por cota diária do Metricool** (29/12 e 30/12; os dois foram reagendados para as 15:00 do dia seguinte e sobem). O limite é de um projeto do Metricool que outros clientes também usam, então no fim do dia ele pode já ter acabado.
   - **Recomendo:** enquanto isso se repetir, subir o vídeo das 21:00 mais cedo (ex.: 16:30, no Metricool) como **privado agendado** para ficar público às 21:00 no próprio YouTube. Isso precisa do Chrome do dono ou de token de escrita, e por isso a decisão é sua. A alternativa simples é trocar o 21:00 por 20:00.
   - **Se você não responder:** o horário segue 21:00 e os agentes conferem às 21:14 e reagendam quando falhar (o vídeo sai, mas fora do horário).
