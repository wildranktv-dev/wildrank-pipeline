# Caça-falhas — 29/12/2026 (15:23)

**Resumo:** nenhuma falha crítica. Uma falha **média** foi achada e já corrigida. É a mesma de ontem: o agendador do GitHub continua irregular.
- O `localize` não rodava desde 08:05 (horário de Brasília). Por isso o Short do QV das 12:02 (qv17, orca) estava sem pt-BR e sem playlist.
- O `geladeira-views` não rodava desde 10:58, e as planilhas estavam 4,5 h atrasadas.
- Disparei os dois às 15:24. Os dois terminaram com sucesso: o qv17 ficou com pt-BR e entrou na playlist, e as planilhas voltaram a ficar em dia.

Todos os posts de ontem 12:00 até hoje 12:02 saíram PUBLISHED. Os horários do QV estão preenchidos até sex 01/01 18:02. Os da Geladeira estão preenchidos até qua 30/12 21:00, mais qui 31/12 12:00 (ep81) e o especial de qui 31/12 16:00.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (últimas 24 h) | **falha média, corrigida** | 21 execuções, nenhuma falhou ou travou: episode2d ×9, duel ×2, especial16 ×1, geladeira-views, geladeira-write, localize e search-terms. **Execuções agendadas (`schedule`) nas últimas 24 h:** `localize` só 2 (23:59 de 28/12 e 08:05 de hoje), quando deveriam ser ~48; `geladeira-views` só 3 (19:59, 01:57 e 10:58), quando deveriam ser ~24. 2º dia seguido. Os disparos manuais funcionam normalmente |
| Correção do item acima | ok | Às 15:24 disparei `localize` (run 52585111728) e `geladeira-views` (run 52585115361); os dois com sucesso. Log do localize: "qv17-quem-faz-a-orca-desistir idioma pt-BR: 200" e "add d3uU9EtU1w0 to playlist 'Quem venceria? Duelos de animais…': 200". Commit 561d5af (snapshot 18:24 UTC) |
| Publicados, QV | ok | 28/12 12:02 aves (WGLsb5G1ZVI), 18:02 Brasil x África (G-_-FSx0y0c), 29/12 12:02 orca (d3uU9EtU1w0): os três PUBLISHED |
| Publicados, Geladeira | ok | 28/12 12:00 áudio da vó (yd6xAL8sqPM), 18:00 Férias parte 4 (s175SD5fkf0), 21:00 camiseta branca (xsN67NyYCmE), 29/12 12:00 sobra do peru (Dz4b_QegkBA): os quatro PUBLISHED. Nenhum ERROR ou FAILED nos dois canais |
| Horários futuros, QV | ok | 29/12 18:02 até 01/01 18:02: 7 Shorts, um por horário, todos públicos, FILM_ANIMATION, madeForKids false. Longo qvl02 na qua 30/12 16:00 (público, `video`). Próximo horário livre: sáb 02/01 12:02 (é da produção de amanhã) |
| Horários futuros, Geladeira | ok | 29/12 18:00/21:00 e 30/12 12:00/18:00/21:00 preenchidos. 31/12 12:00 tem o ep81 (vó gripada, pedido do dono). Especial de Ano Novo na qui 31/12 16:00 (público, `video`, COMEDY). 31/12 18:00/21:00 e 01/01 ficam para a produção de amanhã (normal). O ep82 (Kiki) está em rascunho por decisão do dono e não ocupa horário |
| Mesmo minuto nos dois canais | ok | Geladeira sempre em :00 e QV em :02. Os longos (qua 16:00 QV, qui 16:00 Geladeira) não dividem minuto com nenhum outro post |
| Títulos (≤ 100 caracteres com " #shorts") | ok | QV de 63 a 85; Geladeira de 69 a 96; longos 84 e 71. Nenhum título usa a fórmula exata "A vs B: quem venceria?". Nenhum par seguido com a mesma estrutura de frase |
| Título do JSON igual ao do Metricool (Revisor 28/12, item 2) | ok | Conferido por script: qv15 a qv24 e qvl02, os 11 iguais letra por letra e todos com `"language": "pt"` |
| 1ºs comentários | ok | Nenhum molde se repete em 2 episódios seguidos, nos dois canais |
| Descrições | ok | QV: "Os fatos" com fontes e a linha das vozes de IA. Geladeira: a linha das vozes de IA em todos; o especial também tem |
| Mídia no Metricool | parcial | static.metricool.com bloqueado pelo proxy desta sessão (403, como nos outros dias). Conferi os arquivos dos releases: qv18 8,3 MB e ep76 12,9 MB, os dois baixados inteiros |
| Planilhas de métricas | ok depois da correção | Antes de disparar: geladeira_velocity com última gravação às 10:58 (4,5 h). Depois, gravada às 15:24. O qv17 aparece como público (220 views em 3,4 h) e o peru da vó (Dz4b_QegkBA) também. Todos os publicados desde ontem 12:00 estão nas planilhas |
| QA QV: qv18 capivara (hoje 18:02) | ok | 53,6 s; áudio −16,1 dB (pico −0,5); blackdetect sem nada. Grade: capivara, Corujão e Zeca certos; cronômetro e cartões em português e inteiros ("27 A 79 kg", "ATÉ 5 MINUTOS", com a fonte San Diego Zoo); "tempo acelerado" na tela, que é honesto; a pergunta do início é respondida no fim. Detalhe cosmético antigo: a cabeça do Corujão tapa parte de "Corujão" na placa "com Prof. Corujão e Zeca" (baixa) |
| QA Geladeira: ep76 Férias parte 5 (hoje 18:00) | ok | 37,5 s; áudio −17,5 dB; sem tela preta. Grade: neto, neta, vó e a Garrafa certos; quem fala aparece; legendas inteiras; o cartão "AMANHÃ: CHUVA?" bate com a parte 6 de amanhã (joelho/chuva). Boca da vó abre e fecha em 6 quadros seguidos (0,1 s) |
| Tarefas agendadas | ok | Com SUCCEEDED nas últimas 24 h: Insights Geladeira (28/12 16:48), Insights QV (17:18), Supervisor (19:41), Revisor (29/12 03:13), Geladeira produção (04:37), QV produção (09:34) e Geladeira longo (10:13). Resumo das 20:40 agendado para hoje. Nada suspenso. "Morning brief" e "Heartbeat" estão desligados (owner_idle), mas não são dos canais. Os prompts dos dois Insights foram atualizados hoje às 12:21 (regra "Temas em alta") |

## Regras x prática (rodízio de hoje: 3 regras)
1. **`"detalhes"` na Geladeira, sem repetir nos 2 anteriores, e "relógio" reservado ao especial** (Revisor 23/12 item 1; Revisor 27/12 item 2b): **ok**.
   - ep74 a ep82 têm a lista.
   - Nenhum detalhe se repete entre episódios vizinhos.
   - Nenhum Short de 29/12 a 31/12 usa relógio, hora certa, pilha ou celular adiantado. A lista de detalhes do especial está em topics-geladeira.md.
2. **Papel do Zeca** ("aposta-perde" no máximo 1 em 4 e nunca 2 seguidos; nenhum "aposta-perde" nos 3 depois do qv22; nunca "Zica"): **ok**.
   - Papéis de qv17 a qv24: sabe-o-fato, erra-o-corujao, sem-aposta, escolhe-o-publico, aposta-ganha, aposta-perde, erra-o-corujao, sem-aposta.
   - "Zica" não aparece em nenhum JSON de qv15 a qv24.
3. **Título do JSON = título do Metricool no QV** (Revisor 28/12, item 2): **ok**, 11 de 11 iguais (ver tabela).

## Falhas encontradas
| Severidade | Falha | Situação |
|---|---|---|
| média | Agendador do GitHub irregular pelo 2º dia: o `localize` e o `geladeira-views` quase não rodam sozinhos | **corrigida para hoje** com o disparo manual. A causa está fora do nosso código: os workflows estão ativos, e o cron e os disparos manuais funcionam. Vai continuar enquanto o GitHub não normalizar |
| baixa | Placa "QUEM VENCERIA? com Prof. Corujão e Zeca": a cabeça do Corujão tapa parte do nome | pendente. É cosmético e antigo; fica para a produção do QV ajustar a altura da placa em design_duel.py quando mexer no estúdio |

## O que corrigi
- Disparei `localize` (52585111728) e `geladeira-views` (52585115361) às 15:24. O qv17 ficou com pt-BR e na playlist, e as planilhas foram atualizadas.

## Pendências e quem faz
- **Supervisor (19:41):** pela regra do Revisor 29/12 item 1, conferir e, se faltar, disparar o `localize` depois do qv18 (18:02).
  - Se o agendador continuar assim amanhã (30/12), o 3º dia, o Supervisor descreve ao dono uma alternativa em "Precisa do dono".
  - Ideia: as produções e os agentes disparam o `localize` no fim de cada execução. Ou um passo no fim do `duel.yml` agenda um disparo atrasado. Ou o cron passa para minutos menos disputados (ex.: :07/:37), porque o GitHub atrasa ou pula mais os crons perto do início da hora.
- **Insights do QV (qua 30/12 17:17):** antes do passo 3b, conferir o `localize` depois do longo qvl02 (16:00).
- **Produção do QV:** ajuste cosmético da placa do estúdio (baixa, sem pressa).
- **Dono:** nada.
