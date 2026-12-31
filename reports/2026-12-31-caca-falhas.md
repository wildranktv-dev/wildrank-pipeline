# Caça-falhas — 31/12/2026 (15:23)

**Resumo:** nenhuma falha crítica aberta.
- O post republicado das 15:00 (Vó Raiz x Vó Moderna parte 2, que tinha falhado por cota em 30/12 21:00) **saiu PUBLISHED** (wofRyj5Pels, público desde 15:08).
- O **especial de Ano Novo** (16:00) **saiu PUBLISHED** (ISMc4vRCGOo). O envio demorou: ainda estava "publishing" às 16:12 e confirmei PUBLISHED às ~16:18 (é um vídeo longo, então é normal).
- Todos os posts de ontem 12:00 até hoje 12:02 estão PUBLISHED nos dois canais. Nenhum ERROR ou FAILED.
- O **vigia** (decisão do dono de hoje 15:18) já está rodando: run 53015872413 "in_progress" desde 15:19, e ele já disparou `localize` e `geladeira-views` às 15:20 (os dois success).
- Horários cheios: QV até dom 03/01 18:02. Geladeira até sáb 02/01 18:00. O sáb 02/01 21:00 (a "coisa de vó") e o dom 03/01 ficam para a produção de amanhã, como manda o Revisor 31/12 item 1.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (últimas 24 h) | ok | 27 execuções desde 30/12 15:00, **nenhuma falhou nem travou**. Hoje: episode2d ×9 (ep86–88 e re-renders, 04:42–05:00), duel ×2 (qv27/qv28, 09:52), geladeira-write/views, comments, search-terms, localize, vigia. Só o `vigia` está em andamento (é o esperado: ele roda ~5h50) |
| Vigia do GitHub (decisão do dono 31/12 15:18) | ok | run `vigia` 53015872413 (workflow_dispatch, 15:19, in_progress). Ele disparou `localize` 53015888128 e `geladeira-views` 53015892139 às 15:20, os dois success. Os agentes agora só conferem o vigia |
| `localize` depois do último post do QV | ok | qv21 (12:02, SjsCRm548o8): a run `schedule` 53008977564 (14:31) tem no log "qv21-ariranha-vs-jacare idioma pt-BR: 200" e "add SjsCRm548o8 to playlist 'Quem venceria? Duelos de animais…': 200". Não precisei disparar |
| Publicados, QV | ok | 30/12 12:02 peixe-limpador (624evHdliZo), 30/12 16:00 longo Torneio (YaI0x1Y86qI), 30/12 18:02 corais (qTj0eGg_eiY), 31/12 12:02 ariranha (SjsCRm548o8): os 4 PUBLISHED e públicos no hootzip_velocity |
| Publicados, Geladeira | ok | 30/12 12:00 lentilha (LnYdpOqXvqE), 30/12 15:00 romã (K9Dx8ECriPQ), 30/12 18:00 Férias 6 (Z6YJubTBKAU), 31/12 12:00 vó gripada (PO3c0xvWEEA), 31/12 15:00 Vó Raiz x Vó Moderna 2 republicado (wofRyj5Pels): os 5 PUBLISHED. O post original de 30/12 21:00 é o mesmo (id 495245170) que foi movido para hoje 15:00 |
| Especial de Ano Novo (hoje 16:00) | ok, PUBLISHED (ISMc4vRCGOo) | post 492113628, "Ano Novo na casa da vó: o relógio parou e ninguém sabe a hora da virada" (71 caracteres), público, `video` |
| Horários futuros, QV | ok | 31/12 18:02 até 03/01 18:02: 6 Shorts, um por horário, públicos, FILM_ANIMATION, madeForKids false. Próximo livre: seg 04/01 12:02 (e 18:02 é o 1º "Brasil contra o mundo") |
| Horários futuros, Geladeira | ok | 31/12 18:00 (Férias 7) e 21:00 (12 uvas); 01/01 12:00 (dia 1º), 18:00 (Férias 8) e 21:00 (cor da roupa); 02/01 12:00 com 2 posts, mas o ep82 é **rascunho** e só o ep82b está ativo (certo); 02/01 18:00 (Férias 9). Vazios: 02/01 21:00 e 03/01, que são da produção de 01/01 |
| Mesmo minuto nos dois canais | ok | Geladeira em :00, QV em :02; o 15:00 e o especial das 16:00 estão sozinhos no minuto |
| Títulos (≤ 100 com " #shorts") | ok | QV 54–85; Geladeira 65–98. Nenhum com a fórmula exata "A vs B: quem venceria?". Nenhum par seguido com a mesma estrutura |
| 1ºs comentários | ok | Nenhum molde repetido em 2 episódios seguidos (conferi os 13 da Geladeira e os 11 do QV). Nenhum com "—", "–" ou " - " |
| Descrições | ok | QV: "Fontes" e a linha das vozes de IA nos 11. Geladeira: a linha das vozes de IA nos 13 (e no especial) |
| Mídia | ok (pelos releases) | static.metricool.com segue bloqueado pelo proxy desta sessão (403). Nos releases, os arquivos dos próximos posts respondem com 206 e tamanho real: ep86 13,4 MB, ep87 15,3 MB, ep88 11,6 MB, qv27 9,0 MB, qv28 9,2 MB |
| Planilhas de métricas | ok | hootzip_velocity e geladeira_velocity gravadas às 15:20 (commit 18:20 UTC, pelo disparo do vigia). Todos os publicados desde ontem 12:00 aparecem como públicos (o wofRyj5Pels das 15:00 já está lá) |
| QA QV: qv22 peixe-boi (hoje 18:02) | ok | 51,6 s (dentro de 45–55); áudio −16,1 dB (pico −0,4); sem tela preta. Grade: silhueta com "?" até a revelação, 3 pistas com cartões em português e fonte (National Geographic Brasil, WWF, Smithsonian, FAO), Zeca e Corujão certos, a pergunta do início é respondida no fim e o fim volta ao começo ("só mais uma moita"). Mesmo detalhe cosmético antigo: nos closes do Zeca a placa "QUEM VENCERIA?" fica cortada na borda esquerda (baixa) |
| QA Geladeira: ep84 12 uvas (hoje 21:00) | ok | 40,0 s; áudio −16,5 dB (pico −0,6); sem tela preta. Grade: neto, neta, vó e a Uva certos; quem fala aparece em cada fala; legendas inteiras e sem [tags]; abre com gente (neto + neta) |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Insights Geladeira (30/12 16:48), Insights QV (17:18), Supervisor (19:41), Comentários (30/12 22:12 e 31/12 14:12), Revisor (03:13), Geladeira produção (04:37), QV produção (09:34). Hoje à noite: Supervisor 19:41, lembrete 21:14 (confere o 21:00) e resumo 20:40, todos ligados. Nada suspenso. "Morning brief" e "Heartbeat" desligados (owner_idle), mas não são dos canais |

## Regras x prática (rodízio de hoje: 3 regras diferentes das de ontem)
1. **"detalhes" nas JSONs da Geladeira e nada repetido no mesmo dia** (Revisor 23/12 item 1; ABERTURA COM GENTE item 4): **ok**. ep81 a ep88 têm a lista. Nenhum detalhe se repete entre os episódios do mesmo dia.
2. **Zeca sem fórmula** (bloco SEM FÓRMULA): **ok**. De qv17 a qv28, só o qv22 é "aposta-perde" (1 em 12). "escolhe-o-publico" só em qv20 e qv27 (no máximo 1 em 3). "qual é o bicho" nunca 2 seguidos (qv17, qv20, qv22). Nenhum par seguido com formato e papel do Zeca iguais. `duel_variety_check.py` dá OK em qv25, qv26, qv27 e qv28. Pré-históricos: nenhum (pausa até 11/01).
3. **Shorts de 31/12 e 01/01 sem os detalhes do especial, e Kiki só depois da estreia** (Revisor 30/12 item 2; Revisor 31/12 item 2): **ok**. Busquei relógio, hora certa, pilha, adiantado, pudim mole, esmalte e contagem nos JSONs ep83–ep88: nada. "kiki" só aparece no ep82 (rascunho) e no ep82b (a estreia de 02/01 12:00).

## Falhas encontradas
| Severidade | Falha | Situação |
|---|---|---|
| média (risco) | Hoje sobem 7 vídeos pelos dois canais; o 21:00 da Geladeira falhou por cota diária em 29/12 e 30/12 | **coberta**: o lembrete do Supervisor das 21:14 confere e, se falhar, republica em 01/01 a partir das 09:00 (Revisor 31/12 item 3) |
| baixa | Placa do estúdio do QV cortada nos closes do Zeca | pendente desde 29/12, cosmético |
| baixa (para o Insights do QV) | O longo "Torneio dos bichos brasileiros" está com 21 views em 23 h, e o qv20 corais com 287 em 21 h | não é falha técnica; os dois estão públicos e com idioma/playlist. Vai para a leitura do Insights do QV de hoje |

## O que corrigi
Nada precisou de correção: nenhum post com erro, nenhum workflow com falha, e o vigia já cobre o `localize` e o `geladeira-views`.

## Pendências e quem faz
- **Supervisor (19:41):** conferir o `localize` depois do qv22 (18:02) pelo vigia (último run "in_progress" ou terminado há menos de 1 h). O prompt da produção do QV já foi atualizado hoje às 15:22 com a decisão do dono das 15:18; o da **produção da Geladeira** ainda é de 27/12 (o item 2 da decisão de 15:18 vale para ela também). Conferir se a sessão do dono vai atualizar; enquanto não, vale o CLAUDE.md.
- **Lembrete das 21:14:** conferir o 21:00 (12 uvas). Se der ERROR, republicar em 01/01 a partir das 09:00.
- **Insights da Geladeira (16:47):** pôr "Idioma do vídeo" e "Idioma do título e da descrição" = Português (Brasil) no especial de hoje, e o "Testar e comparar" das 3 miniaturas.
- **Produção do QV:** ajuste cosmético da placa do estúdio (baixa).
- **Dono:** nada.
