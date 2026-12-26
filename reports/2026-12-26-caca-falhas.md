# Caça-falhas — 26/12/2026 (15:23)

**Resumo:** nenhuma falha crítica e nenhuma média. Tudo o que estava agendado de ontem 12:00 até hoje 12:02 saiu com status
PUBLISHED. Todas as execuções do GitHub Actions das últimas 24 h deram sucesso. As métricas estão em dia e todas as tarefas rodaram.
No QA por amostra (qv12, ep67 e o especial "A Ceia da Vó" de hoje 19:30) não achei defeito novo. Não precisei corrigir nada.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 25/12 15:20) | ok | 63 execuções, **todas com sucesso**: duel 3, episode2d 6, especial16 2, geladeira-views 23, localize 28, search-terms 1. Nenhuma falhou e nenhuma ficou travada |
| Publicados, QV | ok | 25/12 12:02 kodiak x tigre PUBLISHED (tjm4vrR1enw); 25/12 18:02 tamanduá x onça PUBLISHED (52P4wTpN0Ac, público 18:04); 26/12 12:02 sucuri x jacaré PUBLISHED (TkQB6EygTyA). Nenhum ERROR/FAILED |
| Publicados, Geladeira | ok | 25/12 12:00 pavê (Wy7TYhxLVr0), 18:00 Férias parte 1 (gghJP9sRgqk), 21:00 nomes da família (-5YBPx3FDis), 26/12 12:00 uva-passa (KZFlmM0I3JE): todos PUBLISHED. O post da coletânea da Ceia (25/12 16:00) consta como PUBLISHED no Metricool; o vídeo foi excluído no Studio com o "sim" do dono (bloco de 25/12 18:16), o que está certo |
| Horários futuros, QV | ok | 26/12 18:02 até 29/12 18:02: 7 Shorts públicos, um por horário, FILM_ANIMATION, sem "feito para crianças". O longo qvl01 (26/12 16:00) continua **rascunho**, como o dono decidiu |
| Horários futuros, Geladeira | ok | 26/12 18:00/21:00 e 27/12 12:00/18:00/21:00 preenchidos, públicos, COMEDY. Especial "A Ceia da Vó" hoje 19:30 (vídeo público). "Natal na casa da vó" 27/12 16:00 continua **rascunho**. 28/12 ainda vazio: é o normal, porque a produção de amanhã 04:37 preenche (folga de ~1 dia) |
| Mesmo minuto nos dois canais | ok | Geladeira :00 e 19:30; QV :02. Nenhum par de posts não-rascunho no mesmo minuto |
| Títulos (≤ 100, contando " #shorts") | ok | QV de 61 a 81 caracteres; Geladeira de 57 a 99 (Férias parte 2 = 99, já corrigido ontem); especial 75. Nenhum usa a fórmula "A vs B: quem venceria?"; nenhum par seguido com a mesma estrutura |
| 1ºs comentários | ok | Nenhum molde repetido em 2 episódios seguidos nos dois canais (conferi os 7 do QV e os 9 da Geladeira) |
| Descrições | ok | QV: "Os fatos", fontes e a linha das vozes de IA em todos; Geladeira: a linha das vozes de IA em todos os Shorts e no especial |
| Mídia no Metricool | parcial | static.metricool.com continua bloqueado pela rede desta sessão (403 do proxy, igual aos outros dias). Os arquivos dos releases estão bons: qv12 8,1 MB, ep67 15,0 MB e especial 217 MB abrem no ffprobe com vídeo e áudio |
| Métricas | ok | hootzip_velocity.csv e geladeira_velocity.csv: último commit hoje 15:09 (18:09 UTC). Todos os publicados desde ontem 12:00 aparecem como públicos. QV: kodiak 1.026 em 24 h, tamanduá 742 em 21 h, sucuri 697 em 3 h (232/h, o melhor começo do canal). Geladeira: Férias parte 1 3.414 em 24 h (índice 2,46), pavê 1.295 em 24 h (0,87) |
| QA QV (qv12 orca x cachalote, hoje 18:02) | ok, 2 detalhes antigos | Grade: orca, cachalote, Corujão e Zeca certos; ações na tela (mergulho, as 35 orcas contra 9 cachalotes, a "margarida"); cartões com fonte (NOAA, Pitman et al. 2001); legendas inteiras; textos em português; sem tela preta (blackdetect vazio); áudio −16,4 dB. **56,2 s**, acima da faixa (já registrado em 24/12; regra: não pagar voz duas vezes). No close do Zeca a placa aparece cortada ("UEM VENCERIA?"): é o defeito dos renders antigos, já corrigido no duel2d.py em 24/12. Tem a piada do lanche, mas o qv12 foi feito antes da regra SEM FÓRMULA e fica como está |
| QA Geladeira (ep67 Férias parte 2, hoje 18:00) | ok | Grade: neto, neta, vó e a almofada certos; quem fala aparece em toda fala; a almofada foge na tela; legendas inteiras; cartão "AMANHÃ: O BARULHO" bate com a parte 3 (27/12 18:00); sem tela preta; áudio −16,7 dB; 45,5 s |
| QA especial (A Ceia da Vó, hoje 19:30) | ok | 1920x1080, **8:38**, áudio −17,0 dB, sem tela preta. A grade (1 quadro a cada 10 s) mostra cenas novas 16:9: cozinha, mesa, sala com árvore, quarto, guarda-roupa; capítulos com relógio (23:21, 23:44, 23:59); final "CONTINUA NOS SHORTS: Férias na casa da vó". Nenhum trecho de Short à vista |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Insights Geladeira (25/12 16:48) e QV (17:18), Supervisor (19:41), Revisor (26/12 03:13), Geladeira produção (04:37), QV duelos (09:34). Longos semanais: Geladeira 25/12 ok; QV roda quinta 31/12. Revisão semanal: amanhã 27/12 10:23. Resumo 20:40 agendado para hoje (23:40 UTC). Desligados: só "Morning brief" e "Heartbeat" (pausados por inatividade, não são dos canais) |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **QV SEM FÓRMULA (dono, 25/12 23:36):** ok. qv17 tem `"zeca": "sabe-o-fato"`, `"format": "qual-e-o-bicho"` e curiosidade
   "Quem faz a orca desistir de caçar a foca?"; qv18 tem `"zeca": "erra-o-corujao"`, `"format": "mito-ou-verdade"` e curiosidade
   "A capivara aguenta 5 minutos debaixo d'água?". `duel_variety_check.py` deu **OK** nos dois. Formato e papel do Zeca diferentes entre
   os dois.
2. **ABERTURA COM GENTE + no máximo 4 vozes (dono, 22/12) e o par de abertura muda (Revisor 24/12):** ok. Duas primeiras falas:
   ep69 Tia + neta, ep70 neta + neto, ep71 neto + vó. Nenhum par se repete em seguida, todos com gente. Vozes: 4, 4 e 3.
   `"detalhes"` nos 3, sem repetição. `variety_check.py` OK nos 3.
3. **Pré-histórico no máximo 1 em 7 e nunca 2 na mesma semana (dono, 23/12):** ok. Só o qv14 Titanoboa (27/12) entre qv08 e qv18;
   a descrição diz que ela está extinta e que o tamanho é estimativa de fósseis.

## Falhas encontradas

1. **Baixa, conhecida:** qv12 com 56,2 s (acima de 55) e a placa cortada no close do Zeca. É render antigo e a regra manda não refazer.
2. **Baixa:** o `variety_check` avisa que a fala 4 do ep69 ("Escrevi feijão pra ninguém pegar") tem a palavra "pegar" sem `"acao"`. É
   falso alarme: ninguém pega nada nessa fala. Sem ação.
3. **Baixa, de processo:** o especial da Geladeira vai ao ar hoje às 19:30, depois que o agente de Insights da Geladeira já rodou
   (16:47). As duas execuções de Insights de ontem duraram só 4 a 5 minutos, o que sugere que estavam sem o Chrome. Então o "Testar e
   comparar" das 3 miniaturas e o "Vídeo relacionado" provavelmente ficam para a execução de amanhã ou para a revisão semanal (o prompt
   já diz "ou na primeira execução depois").

## O que corrigi
Nada; não houve o que corrigir.

## Pendente / quem faz
- **Insights Geladeira / revisão semanal (amanhã):** subir o "Testar e comparar" do especial "A Ceia da Vó" (thumbs a/b/c no release
  especial-ceia-da-vo) e pôr o especial como "Vídeo relacionado" dos Shorts publicados depois das 19:30 de hoje. Precisa do Chrome do dono.
- **Produção da Geladeira (amanhã 04:37):** preencher 28/12 12:00/18:00/21:00 (o 21:00 de 28/12 é o avulso de netos em disputa).
- **Chrome do dono:** a mídia no Metricool não pôde ser conferida daqui (proxy). Os arquivos dos releases estão bons.

## Precisa do dono:
Nada novo.
