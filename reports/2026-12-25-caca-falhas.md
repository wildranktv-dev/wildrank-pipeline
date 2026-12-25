# Caça-falhas — 25/12/2026 (15:23)

**Resumo:** nenhuma falha crítica aberta. Achei e **corrigi 1 falha que ia deixar um horário vazio**: o título do Short da
Geladeira de **26/12 18:00** (Férias na Casa da Vó, parte 2) tinha **103 caracteres**, e o YouTube recusa título com mais de 100.
Encurtei para 99 caracteres, sem mudar o sentido. Todos os posts de ontem e de hoje 12:00/12:02 saíram (PUBLISHED), as métricas
estão atualizadas, as tarefas rodaram e o QA por amostra passou.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 24/12 15:00) | ok (3 falhas já resolvidas) | 79 execuções: episode2d 19, geladeira-views 23, localize 24, longvideo 3, longform2d 1, search-terms 1 e duel 4, todas com sucesso. **3 `duel` falharam** (51788760539, 51788762913, 51788833315, 25/12 ~12:59 UTC): `exit code 1` no passo de corte do `end_at` (o `mv` da faixa dublada rodava em episódio pt). A produção do QV corrigiu o `duel.yml` e os re-renders 51789412331/51789414835 (13:04 UTC) deram sucesso. Sem efeito no canal |
| Publicados ontem e hoje, QV | ok | 24/12 12:02 leão x gorila PUBLISHED (vk3LIikfjbI); 24/12 18:02 guarda-costas do Pantanal PUBLISHED (k3G21-o2DJA); 25/12 12:02 urso-de-kodiak x tigre PUBLISHED (tjm4vrR1enw). Nenhum ERROR/FAILED. O rascunho antigo em inglês (24/12 12:00) continua rascunho/privado, intocado |
| Publicados ontem e hoje, Geladeira | ok | 24/12 12:00 papel de presente (tTU4dCxfFbY), 18:00 Ceia parte 13 (-Jwi8yLIF5s), 21:00 pudim (i98SvDK7v-o), 25/12 12:00 pavê (Wy7TYhxLVr0): todos PUBLISHED |
| Horários futuros, QV | ok | 25/12 18:02 até 28/12 18:02: um post público por horário (7 Shorts), FILM_ANIMATION, sem "feito para crianças"; longo qvl01 sáb 26/12 16:00 (vídeo público, 93 caracteres) |
| Horários futuros, Geladeira | ok | 25/12 18:00/21:00 e 26/12 12:00/18:00/21:00 preenchidos, públicos, COMEDY; coletânea da Ceia 25/12 16:00; longo "Natal na casa da vó" dom 27/12 16:00. Os Shorts de 27/12 saem na produção de amanhã 04:37 (o normal) |
| Mesmo minuto nos dois canais | ok | Geladeira :00, QV :02; longos 25/12 16:00 (Geladeira), 26/12 16:00 (QV) e 27/12 16:00 (Geladeira), cada um sozinho no minuto |
| Títulos (≤ 100) | **1 falha, corrigida** | QV 61–81 caracteres (longo 93). Geladeira 61–88, **menos o 26/12 18:00 com 103** → corrigido (ver abaixo). Fórmula exata "A vs B: quem venceria?" só no qv07 entre os QV recentes; nenhum par seguido com a mesma estrutura |
| 1ºs comentários | ok | Nenhum molde repetido em 2 episódios seguidos nos dois canais (o "Se ... se encontrassem ... em quem você apostava" do qv07 e do qv09 tem o qv08 no meio) |
| Descrições | ok | QV: "Os fatos", fontes e linha das vozes de IA em todos; Geladeira: linha das vozes de IA em todos (conferido nos 22 posts não-rascunho). Tags ≤ 140 caracteres |
| Mídia | parcial | static.metricool.com bloqueado pela rede desta sessão (403 do proxy, como nos outros dias). Arquivos dos releases conferidos: qv10 6,6 MB e ep64 14,9 MB abrem no ffprobe com vídeo e áudio |
| Métricas | ok | hootzip_velocity.csv e geladeira_velocity.csv: último commit 18:16 UTC (15:16). Todos os publicados desde ontem 12:00 aparecem públicos (QV 25/12 12:02: 228 views em 3,1 h = 73/h; Geladeira 25/12 12:00: 870 views em 3,1 h; papel de presente 5.566 em 24 h, índice 4,2) |
| QA QV (qv10 tamanduá x onça, hoje 18:02) | ok, 2 detalhes conhecidos | Grade + quadros: tamanduá, onça, Corujão e Zeca certos, ações na tela (de pé, garras, cupinzeiro), cartões com fonte, legendas inteiras, textos em português, sem tela preta (blackdetect 0), áudio −16,3 dB. **43,1 s** (abaixo de 45 s; já registrado em 24/12, regra: não pagar voz de novo). No close do Zeca a placa "QUEM VENCERIA?" aparece cortada na borda ("JEM VENCERIA?") e no cartão final a linha "com Prof. Corujão e Zeca" fica atrás das etiquetas: é o problema da placa já corrigido no `duel2d.py` em 24/12, só para renders novos. Não vale refazer |
| QA Geladeira (ep64 Férias parte 1, hoje 18:00) | ok | Grade + quadros: neto, neta, vó e o pote de sorvete certos, quem fala aparece em toda fala, legendas inteiras, cartão "AMANHÃ: O SOFÁ" bate com a parte 2 (26/12 18:00), sem tela preta, áudio −16,4 dB, 45,2 s |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Revisor (25/12 03:13), Geladeira produção (04:37–04:55), QV duelos (09:34–10:09), Geladeira longo semanal (10:13–10:43), Insights Geladeira e QV (24/12 16:48 e 17:18), Supervisor (24/12 19:41). Resumo 20:40 ligado para hoje. Revisão semanal: próxima dom 27/12. Nada suspenso ou desligado que devia estar ligado |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **Zeca nunca "Zica" e vozes dos apresentadores iguais (CANAL BRASILEIRO):** ok. Nenhum "Zica" em qv10–qv16 e qvl01; qv15 e qv16 com `names_pt.zip = "ZECA"`, Corujão JBFqnCBsd6RMkjVDRZzb e Zeca IKne3meq5aSn9XLyUdCD.
2. **"acao" nas falas de ação (ACTIONS) + variety_check sem FAIL:** ok. `variety_check.py` deu OK, sem aviso, no ep66, ep67 e ep68.
3. **Campo "detalhes" e o mesmo detalhe nunca em 2 episódios do mesmo dia (Revisor 23/12, item 1):** ok. ep66 [uva-passa, arroz, canto do prato, bisavó], ep67 [sofá, almofada, cama que range, barulho de noite], ep68 [tomada, carregador, pisca-pisca, conta de luz, suco]: nenhum repetido.

## Falhas encontradas

1. **Média (viraria crítica amanhã), CORRIGIDA: título com 103 caracteres** no Short da Geladeira de 26/12 18:00 (post Metricool
   485266429 → novo id 485846189, uuid -5455920562607862291). O limite do YouTube é 100 caracteres; o upload ia falhar e o capítulo do
   arco ficaria sem post. Troquei "Dois netos, um sofá e uma almofada que não quer ser travesseiro | Férias na Casa da Vó, parte 2 #shorts"
   por **"Dois netos, um sofá e uma almofada que não vira travesseiro | Férias na Casa da Vó, parte 2 #shorts"** (99 caracteres). Mesmo
   sentido, mesma estrutura; descrição, mídia, 1º comentário, tags, horário e o resto iguais. O `"title"` do `ep67-ferias-parte2.json`
   ficou com o texto antigo (não mexo em JSON de episódio, porque dispara render).
2. **Baixa, já resolvida pela produção:** 3 runs do `duel` falharam por um bug do `end_at` em episódio pt; corrigido no mesmo dia.
3. **Baixa, conhecida:** qv10 com 43,1 s (abaixo da faixa) e a placa "QUEM VENCERIA?" cortada no close do Zeca nos renders antigos.

## Pendente / quem faz

- **Produção da Geladeira:** conferir o comprimento do título JÁ com " #shorts" (≤ 100 caracteres) antes do createScheduledPost;
  capítulos do arco somam " | Férias na Casa da Vó, parte N #shorts" (39 caracteres), então a parte livre do título cabe em ~60.
  Vale também para a produção do QV.
- **Revisor de regras:** se quiser, deixar escrito na regra TÍTULOS E FORMATO que o limite de 100 conta o " #shorts".
- **Dono (já no relatório do Supervisor de 24/12 e do Revisor de hoje):** o longo do QV (qvl01) tem 7:57 e está agendado para
  sáb 26/12 16:00; a decisão de publicar assim ou esticar o final continua com ele.
- **Chrome do dono:** a mídia no Metricool não pôde ser conferida daqui (proxy); os arquivos dos releases estão bons.

## Precisa do dono:
Nada novo. (A decisão do qvl01 com 7:57 já está nos relatórios do Supervisor e do Revisor; sem resposta, ele sai sáb 16:00 como está.)
