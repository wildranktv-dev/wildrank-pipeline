# Caça-falhas — 01/01/2027 (15:23)

**Resumo:** nenhuma falha crítica.
- Todos os posts de ontem 12:00 até hoje 12:02 estão **PUBLISHED** nos dois canais, incluindo o 21:00 de 31/12 (12 uvas). Nenhum ERROR ou FAILED.
- Horários cheios: **QV até ter 05/01 12:02**; **Geladeira até dom 03/01 18:00**. O 03/01 21:00, o 04/01 12:00 e o 04/01 18:00 ficam para a produção de amanhã, como diz o relatório dela.
- Achei uma falha média: **3 `geladeira-views` falharam hoje** (04:59, 10:19 e 15:38 UTC), sempre na troca de um vigia para o outro. Não se perdeu nada, porque o run seguinte grava. **Corrigi o `vigia.yml`** (o Revisor 01/01 item 3 autorizou). A correção vale a partir do próximo vigia (~21:30 UTC).
- O prompt da produção da Geladeira foi atualizado hoje às 14:33 (sessão do dono, commit "Roteiro da produção da Geladeira atualizado (dono, 01/01)"). Ele já traz "coisa de vó", Em alta, Kiki, Férias até 06/01 e vigia. Isso resolve o item 5 do Revisor 01/01 e o nº 1 do Supervisor 31/12 para a Geladeira.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (últimas 24 h) | 3 falhas, 1 cancelado, resto ok | Desde 31/12 15:00: episode2d ×5, duel ×3, localize ×41, geladeira-views ×42, geladeira-write ×2, comments ×2, search-terms ×1, vigia ×4. Falharam os `geladeira-views` 53091583401 (04:59), 53124697605 (10:19) e 53160041756 (15:38). Log do de 15:38: "Pulling is not possible because you have unmerged files", e o laço de 3 tentativas do `git pull --rebase` fica preso no conflito. O vigia 53105921242 (schedule de reserva, 07:18) foi cancelado pela fila de concorrência, o que é normal. Nenhum run travado |
| Causa das falhas do geladeira-views | vigia | Na última volta, o vigia antigo disparava os dois workflows e, no mesmo minuto, o "Religar" ligava um vigia novo, que disparava de novo. Resultado: dois `geladeira-views` em ~1 min, e o 2º batia no commit do 1º. Os três horários de falha coincidem com os vigias novos (10:19, 15:38) |
| Vigia ativo | ok | run 53160028752 (workflow_dispatch, 15:38 UTC), "in_progress" |
| Publicados, QV | ok | 31/12 12:02 ariranha (SjsCRm548o8, 821 views), 31/12 18:02 peixe-boi (81diBj_PHRo, 200), 01/01 12:02 gorila (t_YWPovEaGE, 39 em 2,9 h): os 3 PUBLISHED e públicos no hootzip_velocity |
| Publicados, Geladeira | ok | 31/12 12:00 vó gripada (PO3c0xvWEEA, 1.738), 15:00 Vó Raiz x Vó Moderna 2 (wofRyj5Pels, 2.288), 16:00 especial de Ano Novo (ISMc4vRCGOo, em long_views.csv), 18:00 Férias 7 (rqSi35FimtQ, 1.694), 21:00 12 uvas (W76brxuwxjI, 1.219), 01/01 12:00 dia 1º (N_2AcczUi4I, 724 em 2,9 h): todos PUBLISHED e públicos |
| Horários futuros, QV | ok | 01/01 18:02 até 04/01 18:02: um post por horário, públicos, FILM_ANIMATION, madeForKids false. 05/01 12:02 também agendado (qv31). Próximo livre: ter 05/01 18:02 |
| Horários futuros, Geladeira | ok | 01/01 18:00 (Férias 8), 21:00 (cor da roupa); 02/01 12:00 com ep82b ativo e ep82 em **rascunho** (certo), 18:00 (Férias 9), 21:00 (trovoada); 03/01 12:00 (lista da mãe), 18:00 (Férias 10). Livre: 03/01 21:00 em diante (produção de amanhã) |
| Mesmo minuto nos dois canais | ok | Geladeira em :00, QV em :02. Nenhum outro horário |
| Títulos (≤ 100 com " #shorts") | ok | QV: 48–85 caracteres; Geladeira: 65–98. Nenhum com a fórmula "A vs B: quem venceria?" e nenhum par seguido com a mesma estrutura. "Brasil x Oceania com um tatu de garra gigante" sai sem placar, como pede a série |
| 1ºs comentários | ok | Nenhum molde repetido em 2 seguidos. Nenhum com "—", "–" ou " - " |
| Descrições | ok | QV: "Os fatos:" com fontes e a linha das vozes de IA nos 10. Geladeira: a linha das vozes de IA nos 13 Shorts |
| Mídia dos próximos posts | ok (pelos releases) | static.metricool.com segue bloqueado pelo proxy desta sessão (403). Nos releases, os arquivos respondem com 206 e têm tamanho real: ep87 15,3 MB, ep82b 14,6, ep88 11,6, ep89 12,8, ep90 14,0, ep91 14,3; qv25 7,6, qv26 8,7, qv27 9,0, qv28 9,2, qv29 8,6, qv30 5,2 MB |
| Planilhas de métricas | ok | hootzip_velocity e geladeira_velocity gravadas às 15:04 (commit 18:04 UTC, menos de 2 h antes). Todos os publicados desde ontem 12:00 aparecem como públicos. O especial está em metrics/long_views.csv |
| QA QV: qv24 boto x piranhas (hoje 18:02) | ok | 51,6 s (dentro de 45–55); áudio −16,1 dB (pico −0,5); sem tela preta. Grade: a pergunta "Por que a piranha anda em bando?" abre e só é respondida no fim; cartões em português com fonte (Grubich et al. 2012, National Geographic, Animal Diversity Web, Queiroz e Magurran 2005); Zeca e Corujão certos; loop "mais junto!". O detalhe cosmético continua: a placa "QUEM VENCERIA?" fica cortada na borda esquerda nos closes do Zeca |
| QA Geladeira: ep86 Férias 8 (hoje 18:00) | ok | 40,0 s; áudio −17,0 dB (pico −0,4); sem tela preta. Grade: neta, neto, vó e Liquidificador certos; quem fala aparece; legendas inteiras e sem [tags]; abre com gente (neta + neto); cartão final "AMANHÃ: A BRONCA!" liga com a parte 9 |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Insights Geladeira (31/12 16:48), Insights QV (17:18), Supervisor (19:41), Comentários (31/12 22:12 e 01/01 14:12), Revisor (03:13), Geladeira produção (04:37), QV produção (09:34). Hoje à noite: Insights 16:47 e 17:17, Supervisor 19:41 e resumo 20:40 (lembrete de um disparo, ligado). Longos semanais: QV seg 04/01, Geladeira ter 05/01. Revisão semanal dom 03/01. Nada suspenso. "Morning brief" e "Heartbeat" estão desligados desde 25/12 por inatividade do dono; não são tarefas dos canais |

## Regras x prática (rodízio de hoje: 3 regras diferentes das de ontem)
1. **"acao" nas falas de ação** (regra ACTIONS): **ok**. O `variety_check.py` dá OK em ep89, ep90 e ep91. Ele avisa em duas falas, mas os dois são falsos alarmes: no ep89 fala 2, "raio não **entra** pelo celular", ninguém entra em cena; no ep90 fala 8, "sobremesa **escondida**" é leitura do papel. No ep91 também avisa "a vó tem a última fala de novo", o que é só preferência. A regra não fala disso, e o final é a revelação do Controle.
2. **Kiki só na estreia, com limite, e 1 tema "Em alta" por dia** (Revisor 31/12 item 2, Revisor 01/01 item 1, bloco TEMAS EM ALTA): **ok**. "kiki" não aparece no ep89, no ep90 nem no ep91 (0 ocorrências); a próxima pode ser no mínimo seg 04/01. Em alta: Geladeira ep89 (trovoada) e ep90 (lista da mãe). QV qv29 (Foz do Iguaçu), qv30 (kiwi / Nova Zelândia) e qv31 (premissa da Investigação), todos marcados como usados em topics-hootzip.md.
3. **Duração do QV 45–55 s e "Brasil contra o mundo" sem placar** (Revisor 22/12 item 3; decisão do dono 31/12 15:18 item 3): **quase ok**. qv30 tem 51,7 s e título sem placar; qv31 tem 46,4 s. O **qv29 tem 44,3 s, 0,7 s abaixo da faixa**. A produção já registrou isso e, pela regra de nunca pagar a voz duas vezes, não refez. `duel_variety_check.py` dá OK em qv29, qv30 e qv31.

## Falhas encontradas
| Severidade | Falha | Situação |
|---|---|---|
| média | `geladeira-views` falhando na troca do vigia (3 vezes hoje; a planilha atrasa ~30 min nessas horas) | **corrigida** no `vigia.yml` (ver abaixo); vale a partir do próximo vigia |
| baixa | O vigia sempre terminava com "failure" (o `if` da última volta devolvia 1) | **corrigida** junto |
| baixa | qv29 com 44,3 s (0,7 s abaixo da faixa) | registrada pela produção; o próximo roteiro fica em ~520–560 caracteres |
| baixa | Placa do estúdio do QV cortada nos closes do Zeca | pendente desde 29/12, cosmético (produção do QV) |

## O que corrigi
- `.github/workflows/vigia.yml`: o laço agora tem 11 voltas e **dorme também depois do último disparo** (11 × 29 min ≈ 5h19, dentro do limite de 355 min). Com isso:
  - o vigia seguinte só dispara ~29 min depois do último disparo do anterior, e não saem mais dois `geladeira-views` juntos;
  - o passo não termina mais com código 1 (o falso "failure");
  - o intervalo de ~30 min continua igual.
  - É seguro e reversível: é um commit só, e dá para voltar ao texto antigo.
  - O vigia que está rodando agora (53160028752) ainda usa o texto antigo; a troca das ~21:30 UTC já sai no formato novo.

## Pendências e quem faz
- **Supervisor (19:41):** conferir o vigia das ~21:30 UTC no formato novo. Ele deve terminar com "success" ~5h20 depois; nesse meio-tempo, basta ver que o próximo run apareceu. Também conferir que não houve mais falha do `geladeira-views` na próxima troca. Conferir ainda o 18:02 (qv24) e o `localize` pelo vigia.
- **Produção da Geladeira (amanhã):** encher 03/01 21:00, 04/01 12:00 e 04/01 18:00 (Férias parte 11).
- **Produção do QV:** ajuste cosmético da placa do estúdio (baixa). Próximo livre: ter 05/01 18:02.
- **Insights da Geladeira (hoje 16:47):** idioma Português (Brasil) nos Shorts publicados desde a última execução.
- **Dono:** nada.
