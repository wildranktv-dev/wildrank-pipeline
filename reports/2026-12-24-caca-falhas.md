# Caça-falhas — 24/12/2026 (15:23)

**Resumo:** há **1 falha crítica que eu não consigo corrigir: os créditos da ElevenLabs acabaram** ("quota of 131000, 0 credits
remaining", confirmado no log do `longvideo` de hoje 10:28). O que já está agendado sai normalmente (Geladeira até 25/12 21:00,
QV até 27/12 18:02, coletânea da Ceia 25/12 16:00). Mas **sem créditos, nada novo com voz sai**: a produção da Geladeira de amanhã
(04:37) não consegue fazer os 3 episódios de **26/12** (os horários 12:00/18:00/21:00 de 26/12 estão vazios), o longo do QV de
sábado 26/12 16:00 continua parado e o longo da Geladeira (tarefa de amanhã, para domingo 27/12) também precisa de voz.
O resto está saudável: todos os posts de ontem e de hoje 12:00/12:02 saíram (PUBLISHED), Actions sem falha fora o `longvideo`,
métricas atualizadas, QA por amostra ok.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 23/12 15:00) | 1 falha | 55 execuções: duel 3, episode2d 23, geladeira-views 23, localize 24, longform2d 1, search-terms 1, elevenlabs-quota 1, todas com sucesso. **Falhou: `longvideo` (run 51594312662, 24/12 10:25)**, job `voices`: `TTS eleven_v3 401 quota_exceeded ... You have 0 credits remaining`. Render e montagem nem rodaram. O `elevenlabs-quota` rodou, mas a chave não lê a cota (tier/status = None) |
| Publicados ontem e hoje, QV | ok | 23/12 12:00 orca vs tubarão PUBLISHED (3gBApIICMT8); 23/12 18:00 deu erro de cota por minuto e foi republicado às 20:15 → PUBLISHED (mm8z1GNUyfM); 24/12 12:02 leão vs gorila PUBLISHED (vk3LIikfjbI). Nenhum ERROR/FAILED hoje: o novo horário 12:02 funcionou (Geladeira 12:00 e QV 12:02 saíram os dois) |
| Publicados ontem e hoje, Geladeira | ok | 23/12 12:00 (vyxBe7Rl958), 18:00 (L56crlXNVRg), 21:00 (PQ6KBz03AoM) e 24/12 12:00 (tTU4dCxfFbY): todos PUBLISHED |
| Horários futuros, QV | ok | 24/12 18:02 até 27/12 18:02: um post público por horário (8 posts), FILM_ANIMATION, sem "feito para crianças". Os 2 rascunhos antigos em inglês (23 e 24/12 12:00) seguem rascunho/privados, intocados. **Sáb 26/12 16:00 (longo) vazio** — ver falha 1 |
| Horários futuros, Geladeira | ok até 25/12 | 24/12 18:00/21:00 e 25/12 12:00/18:00/21:00 preenchidos, públicos, COMEDY; coletânea 25/12 16:00 (vídeo). 26/12 vazio, o normal antes da rodada de amanhã — mas ver falha 1 |
| Mesmo minuto nos dois canais | ok | Nenhum post não-rascunho no mesmo minuto: Geladeira :00, QV :02, coletânea 16:00 sozinha |
| Mídia | parcial | static.metricool.com bloqueado pela rede desta sessão (403 do proxy, igual aos outros dias). Arquivos dos releases conferidos: qv08 8,5 MB, ep61 16,9 MB (abrem no ffprobe com vídeo e áudio); qv09–qv14 abrem por URL |
| Títulos | ok | QV 61–81 caracteres, Geladeira 54–88 (longo 61). Fórmula exata "A vs B: quem venceria?" só no qv07 entre os 8 próximos QV; nenhum par seguido com a mesma estrutura. 1ºs comentários: nenhum molde repetido em 2 seguidos (qv07 e qv09 usam "Se ... se encontrassem ... em quem você apostava", com o qv08 no meio) |
| Descrições | ok | QV: "Os fatos", fontes e linha das vozes de IA em todos; Geladeira: linha das vozes de IA em todos |
| Métricas | ok | hootzip_velocity.csv e geladeira_velocity.csv: último commit 18:17 UTC (15:17 BRT). Todos os publicados desde ontem 12:00 aparecem como públicos (o QV de 24/12 12:02 com 320 views em 3,1 h = 103/h, o melhor começo do canal novo) |
| QA QV (qv08 guarda-costas, hoje 18:02) | ok, 1 detalhe | Grade + quadro final: onça, sucuri, jacaré, Corujão e Zeca certos, textos em português, legendas inteiras, sem tela preta (blackdetect 0), áudio −16,4 dB, 57,5 s. Detalhe: no cartão final o "?" de "QUEM VENCERIA?" encosta na borda direita e a linha "com Prof. Corujão e Zeca" fica atrás das etiquetas (é o problema da placa já corrigido no `duel2d.py` hoje, só para renders novos). Não vale refazer |
| QA Geladeira (ep61 Ceia parte 13, hoje 18:00) | ok | Grade + quadro final: neto, neta, vó e os perus certos, quem fala aparece, legendas inteiras, cartão "AMANHÃ: AS FÉRIAS" inteiro (bate com a parte 1 do Arco 2 em 25/12 18:00), sem tela preta, áudio −17,0 dB, 45,9 s. Detalhe mínimo: no close da neta ("ANO NOVO?") a vó aparece cortada na borda direita |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Revisor (24/12 03:13), QV duelos (09:34–09:54), QV longo (10:13–10:32, sucesso da tarefa, mas bloqueado por cota), Insights Geladeira e QV (23/12 16:48 e 17:18), Supervisor (23/12 19:41). Geladeira 04:37 e coletânea: relatórios de hoje presentes e posts agendados. Ligadas e com próxima execução: Geladeira longo semanal (25/12 10:13), retomada do longo QV (25/12 10:00), resumo 20:40 (hoje). Nada suspenso |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **Par terrestre estrangeiro no máximo 1 em 4 (decisão do dono 23/12):** parcial. Na ordem de publicação: qv06 hipopótamo x rinoceronte (23/12), qv07 leão x gorila (24/12), qv08 trio brasileiro, qv09 urso-de-kodiak x tigre (25/12 12:02) = 3 em 4. Mas o qv09 foi feito na rodada de 23/12 09:34, ANTES do "siga as recomendações" (23/12 à tarde). Do qv12 em diante a produção cumpre (mar, Brasil, pré-histórico). Não mexi: trocar o qv09 exigiria outro episódio pronto. Falha 3 (baixa).
2. **Quem abre varia (Revisor 24/12, item 2):** ok. ep60–62 abriram com neto + neta (registrado pelo Revisor); ep63 Tia + neto, ep64 neta + vó, ep65 vó + neto. `"detalhes"` nos 6 JSONs; variety_check OK no ep64 e ep65, ep63 com 1 aviso (3 seguidos na cozinha), sem FAIL.
3. **Fala ao público no máximo 1 em 3 e pré-histórico no máximo 1 em 7:** ok. QV: só o qv08 tem fala ao público entre qv06–qv14; Titanoboa (qv14) é o 1º pré-histórico. Geladeira: ep59 e depois só ep65.

**Extra — duração dos duelos a partir de 25/12 (45–55 s):** qv09 41,7 s e qv10 43,1 s (curtos), qv11 52,9, qv12 56,2 (longo), qv13 53,0, qv14 54,4. A regra manda não refazer voz; os dois mais novos já estão na faixa.

## Falhas encontradas

1. **CRÍTICA, não corrigível por mim: créditos da ElevenLabs zerados.** Evidência: log do `longvideo` 24/12 10:28 (`quota_exceeded`, 0 créditos de 131.000). Consequência: (a) a produção da Geladeira de 25/12 04:37 não vai conseguir gerar as vozes dos 3 episódios de **26/12** → o canal fica sem Shorts em 26/12 se nada mudar; (b) longo do QV (sáb 26/12 16:00) parado; (c) longo semanal da Geladeira (tarefa de 25/12 10:13, para dom 27/12) também; (d) o QV precisa de voz para 28/12 em diante. Só o dono resolve (recarregar/ampliar o plano). A tarefa de retomada do longo QV (25/12 10:00) tenta de novo sozinha.
2. **Baixa: qv09 (41,7 s) e qv10 (43,1 s) abaixo de 45 s, qv12 (56,2 s) acima de 55 s.** Já registrado pela produção; sem ação (regra: não pagar voz duas vezes).
3. **Baixa: 3 pares terrestres estrangeiros em 4 episódios (qv06, qv07, qv09)**, feitos antes da regra de 23/12. Sem ação; a produção já cumpre do qv12 em diante.
4. **Baixa (já corrigida para os próximos renders): placa do cartão final do QV encosta na borda** (qv08). Os agendados não foram refeitos, o que está certo.

## O que corrigi
- Nada precisou de correção nos posts: nenhum post com ERROR, nenhum horário duplicado, nenhum título fora da regra.

## Pendente e com quem
- **Dono:** recarregar ou ampliar o plano da ElevenLabs **hoje ou até amanhã cedo** (antes da produção da Geladeira das 04:37). Necessário: ~3–4 mil créditos por dia de Shorts (estimativa da tarefa do longo) + ~7 mil para o longo do QV + o longo da Geladeira.
- **Produção Geladeira (25/12 04:37):** se a voz falhar por cota, NÃO tentar de novo em loop; registrar no relatório que 26/12 ficou sem episódios e, quando os créditos voltarem, preencher 26/12 primeiro. Nunca republicar episódio antigo para "tapar" horário (conteúdo reutilizado).
- **Produção QV (25/12 09:34):** precisa de 28/12 12:02 (formato "Quem você escolheria?") e manter 28/12 18:02 para "Brasil contra o mundo"; mesma orientação se a cota falhar.
- **Supervisor (hoje 19:41):** conferir se o dono já foi avisado e se a cota voltou (dá para testar disparando `elevenlabs-quota`, mas a chave não lê a cota; o teste real é a primeira fala).

## Atualização 24/12 15:45 (conversa principal)
- **RESOLVIDO:** o dono recarregou a ElevenLabs (créditos avulsos; total 186 mil, ~55 mil livres até a renovação de 27/12). O `longvideo` do qvl01 foi disparado de novo (run 51644799289) e o job `voices` passou. A produção da Geladeira de 25/12 04:37 deve produzir normalmente os 3 episódios de 26/12. O dono NÃO quer "Auto top up": os agentes avisam no relatório quando o saldo estiver baixo.
