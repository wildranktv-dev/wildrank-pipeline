# Caça-falhas — 02/01/2027 (15:23)

**Resumo:** nenhuma falha crítica, nada precisou de correção.
- Todos os posts de ontem 12:00 até hoje 12:02 estão **PUBLISHED** nos dois canais. Entre eles está o "Arroz queimado no dia 1º?", que falhou ontem às 21:00 por cota diária e foi republicado hoje às 09:00 (youtube.com/shorts/EpilyzjLnZk, 1.149 views em 6 h).
- Os horários estão cheios:
  - **QV até qua 06/01 18:02**;
  - **Geladeira até seg 04/01 18:00**. O seg 04/01 21:00 e a ter 05/01 inteira ficam para a produção de amanhã, como planejado.
- Um risco para esta noite (média): a Geladeira sobe **4 vídeos hoje** (09:00, 12:00, 18:00 e 21:00) e o QV sobe 2, um envio a mais que o normal. O 21:00 falhou por cota diária em 3 das últimas 4 noites. O Supervisor confere às 21:14. Se falhar, a regra é republicar amanhã a partir das 09:00 (Revisor 02/01 item 2), nunca hoje à noite.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 01/01 18:00 UTC, 100 runs) | ok | geladeira-views ×40, localize ×39, episode2d ×7, duel ×3, geladeira-write ×3, comments ×2, search-terms ×1: **todos success**. vigia: 3 success, 1 in_progress, 1 cancelled |
| vigia "cancelled" (53262342763, 06:49 UTC) | ok, sem falha | É o cron de reserva (`schedule`, a cada 6 h). Ele fica na fila do `concurrency: vigia` enquanto um vigia roda, e o GitHub cancela o da fila quando o "Religar" põe outro. O mesmo aconteceu em 53192614535 e 53105921242. A cadeia não parou: 53234779385 → 53267167103 → 53300458147 (todos success, ~5h20 cada) → 53337855397 (in_progress desde 18:16 UTC) |
| localize | ok | Último run às 18:17 UTC, success. No run das 15:22 UTC: "qv25-sucuri... idioma pt-BR: 200" e "add zJH-ofB31lo to playlist 'Quem venceria? Duelos de animais...': 200" |
| Publicados, Geladeira | ok | 01/01 12:00 dia 1º (N_2AcczUi4I, 1.115 views), 01/01 18:00 Férias 8 (COmKa3d0MII, 2.000), 02/01 09:00 arroz queimado republicado (EpilyzjLnZk, 1.149), 02/01 12:00 estreia da Kiki ep82b (-_ygjMxNbcY, 783 em 3,2 h): PUBLISHED e públicos no geladeira_velocity. O ep82 ficou em **rascunho**, como devia |
| Publicados, QV | ok | 01/01 12:02 gorila (t_YWPovEaGE), 01/01 18:02 boto x piranhas (AZgPQTEjHq4, 1.138 em 24 h), 02/01 12:02 sucuri (zJH-ofB31lo, 34 em 3,1 h): PUBLISHED e públicos no hootzip_velocity |
| ERROR/FAILED no Metricool | nenhum | 22 posts lidos (de 01/01 11:00 a 06/01 nas duas marcas): 7 PUBLISHED, 15 PENDING, 1 rascunho |
| Horários futuros, Geladeira | ok | 02/01 18:00 (Férias 9), 21:00 (trovoada); 03/01 12:00 (lista da mãe), 18:00 (Férias 10), 21:00 (carnê no congelador); 04/01 12:00 (pão velho), 18:00 (Férias 11). Um post por horário, todos públicos. Livres: 04/01 21:00 e 05/01, para a produção de amanhã (próximos 3 livres em ordem) |
| Horários futuros, QV | ok | 02/01 18:02 até 06/01 18:02, um por horário, públicos. 04/01 18:02 = "Brasil x Oceania", sem placar no título. Quarta 16:00 livre para o longo |
| Mesmo minuto nos dois canais | ok | Geladeira sempre em :00 e QV sempre em :02. Nenhum outro horário |
| Títulos (≤ 100 com " #shorts") | ok | Geladeira de 65 a 98 caracteres, QV de 48 a 79. Nenhum usa "A vs B: quem venceria?" e não há dois seguidos com a mesma estrutura |
| 1ºs comentários | ok | Nenhum com "—", "–" ou " - ". Moldes diferentes em episódios seguidos dos dois canais |
| Descrições | ok | A linha das vozes de IA está nos 22 posts. Os 12 do QV têm "Os fatos:" com a fonte entre parênteses |
| Mídia dos próximos posts | ok (pelos releases) | static.metricool.com continua bloqueado pelo proxy desta sessão (403). Nos releases, os arquivos têm tamanho real. Geladeira: ep88 11,6 MB, ep89 12,8, ep90 14,0, ep91 14,3, ep92 15,4, ep93 13,5, ep94 14,3. QV: qv26 8,7, qv27 9,0, qv28 9,2, qv29 8,6, qv30 5,2, qv31 6,4, qv32 7,2, qv33 7,0, qv34 8,1 |
| Planilhas de métricas | ok | geladeira_velocity e hootzip_velocity com commit às 18:17 UTC (6 min antes desta execução). Todos os publicados desde ontem 12:00 aparecem como públicos |
| QA Geladeira: ep88 Férias 9 (hoje 18:00) | ok | 36,3 s; áudio −16,3 dB (pico 0,0); nenhum trecho preto (blackdetect). Na grade aparecem Mãe, vó e neto, e o neto se esconde atrás da vó. As legendas estão inteiras, em português e sem [tags]. A bronca é só falada. O cartão final "AMANHÃ: QUEBROU!" liga com a parte 10 (xícara colada) |
| QA QV: qv26 mero (hoje 18:02) | ok, com 1 detalhe cosmético | 52,8 s, dentro de 45 a 55 s; áudio −15,9 dB; nenhum trecho preto. O mistério "Como um peixe faz BUM debaixo d'água?" abre e só é respondido no fim, com o loop "BUUUM!". Os cartões estão em português e têm fonte (Florida Museum, NOAA Fisheries, Florida Atlantic University). Zeca e Corujão certos. Detalhe: **a placa "QUEM VENCERIA?" sai cortada nos closes do Zeca** (pendente desde 29/12) |
| Tarefas agendadas | ok | Com SUCCEEDED nas últimas 24 h: Insights Geladeira (01/01 16:48), Insights QV (17:18), Supervisor (19:41), Revisor (02/01 03:13), QV produção (09:34) e Comentários (14:12). A produção da Geladeira de hoje também rodou: o relatório e os 3 posts estão aqui. Para hoje à noite estão ligados os Insights das 16:47 e 17:17, o Supervisor das 19:41 e o resumo das 20:40 (lembrete de um disparo). Longos semanais: QV seg 04/01, Geladeira ter 05/01. Morning brief e Heartbeat estão desligados (owner_idle, fora destes canais) |

## Regras x prática (rodízio de hoje: 3 regras diferentes das de ontem)
1. **Campo `"detalhes"` sem repetir no lote + ABERTURA COM GENTE** (Revisor 23/12 item 1, bloco de 22/12): **ok**.
   - ep92, ep93 e ep94 têm a lista de "detalhes" e nenhum detalhe se repete.
   - As duas primeiras falas são de gente: neto+vó, neta+neto e neto+vó (nenhum par igual ao do episódio anterior).
   - `variety_check.py` dá OK nos 3. Há um só aviso: "3 episódios seguidos na cozinha" (ep91 a ep93). O ep94 volta para a sala.
2. **Papel do Zeca e curiosidade** (bloco SEM FÓRMULA): **ok**. `duel_variety_check.py` dá OK em qv32, qv33 e qv34. Os papéis de qv29 a qv34 são sabe-o-fato, aposta-perde, aposta-ganha, erra-o-corujão, sem-aposta e escolhe-o-público. Só um aposta-perde em 6, nenhuma piada de lanche, e "Zica" não aparece em nenhum arquivo.
3. **Kiki com limite** (bloco da Kiki e Revisor 02/01 item 1): **ok**. "kiki" não aparece em ep92, ep93 nem ep94. A estreia (ep82b) saiu hoje às 12:00 e ninguém a usou antes.

## Falhas encontradas
| Severidade | Falha | Situação |
|---|---|---|
| média (risco) | O 21:00 da Geladeira pode falhar de novo por cota diária. Hoje são 6 envios, um a mais que o normal por causa do republicado das 09:00 | Sem ação minha. O Supervisor confere às 21:14; se falhar, republica amanhã a partir das 09:00. Mudar o horário é decisão do dono (pergunta já aberta no Revisor 02/01) |
| baixa | Placa "QUEM VENCERIA?" cortada nos closes do Zeca (visto de novo no qv26) | pendente desde 29/12, cosmético (produção do QV) |
| baixa | Geladeira: 3 episódios seguidos na cozinha (ep91–ep93; aviso do variety_check) | a produção pode pôr o 04/01 21:00 ou o 05/01 12:00 em outro lugar |
| observação | qv23 gorila com 166 views em 24 h, contra 1.138 do boto no mesmo dia | para o Insights do QV olhar o "visualizado x deslizado" (título longo, 75 caracteres antes do " #shorts"?) |

## O que corrigi
- Nada: não achei falha que precisasse de correção.

## Pendências e quem faz
- **Supervisor (19:41, e 21:14):** conferir que o 18:00 (Férias 9), o 18:02 (mero) e o 21:00 (trovoada) saíram PUBLISHED. Se o 21:00 der erro de cota diária, republicar o MESMO post amanhã a partir das 09:00, longe de 12:00/12:02 e a 2 min de outro post.
- **Produção da Geladeira (amanhã 04:37):** encher seg 04/01 21:00, ter 05/01 12:00 e ter 05/01 18:00 (Férias parte 12, "a mala"). De preferência um deles fora da cozinha.
- **Produção do QV:** ajuste cosmético da placa do estúdio (baixa). O próximo horário livre é qui 07/01 12:02.
- **Insights do QV (17:17):** olhar por que o qv23 (gorila) parou em 166 views.
- **Dono:** nada novo. A pergunta sobre o horário das 21:00 já está no relatório do Revisor de 02/01.
