# Geladeira da Vó — produção diária de 23/12/2026 (episódios de 24/12, véspera de Natal)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo a política de
  conteúdo não autêntico (jul/2026) e o YPP de 01/02/2027.
- O que nós fazemos: 3 títulos com estruturas novas e sem contar o final; finais diferentes (confissão, final feliz,
  revelação); nenhuma fala ao público hoje (a última foi o ep59); linha das vozes de IA nas 3 descrições; sem marcas e sem
  pessoas reais. **Achado e corrigido:** os 1ºs comentários de 23/12 repetiam o molde "Na sua família..." três vezes seguidas;
  os de 24/12 usam 3 moldes diferentes. Posts de 23/12 não mexidos (saem hoje).
- Detalhes de piada (regra do dono 22/12, item 4): os 3 episódios têm `"detalhes"` e nenhum se repete; nada de peru, frango ou
  foto fora do capítulo 13 (pedido do Supervisor). variety_check: OK nos 3 (1 aviso: a vó tem a última fala no capítulo 13, de propósito — é o carinho do final).

## Agendados (Metricool, 24/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "Quando a vó grita "NÃO RASGA O PAPEL!" bem na hora de abrir o presente" (ep60-papel-de-presente; sala; 49,9 s).
  Neta x neto pelo presente; o Presente (**personagem novo**, papel reaproveitado desde 2015, voz "Grampa Werthers") confessa
  que já deu a volta na família três vezes com o mesmo presente dentro. Final: confissão.
- 18:00 — "Na ceia todo mundo quer a coxa do peru. Ele só tem duas | A Ceia da Vó, parte 13" (ep61-ceia-parte13; cozinha/mesa;
  45,9 s). **Final do Arco 1.** Neto x neta pela coxa; a Tia já levou uma; o frango da pontinha (o "peru" da Tia) oferece as
  duas dele. Vó: "Na mesa da vó sempre cabe mais um." Gancho do Arco 2: "Já guardei as MALAS." Cartão "AMANHÃ: AS FÉRIAS".
  4 vozes; entende-se sem ter visto os outros capítulos.
- 21:00 — "Faltam três horas pra ceia. Quem mexeu no pudim da vó?" (ep62-pudim-antes-da-meia-noite; cozinha; 37,9 s). Sai
  às 21:00 de 24/12, a hora em que a história se passa. Netos tentam uma colherada; o Pudim revela que a colher está no bolso
  do avental da vó. Final: revelação.

## QA
- 1º render com falhas, corrigidas com re-render por reuse_audio (voz paga uma vez só): 1º quadro do ep60 cortava o presente
  e a fala final ficava pequena; ep61 não mostrava a mesa/peru no 1º quadro e o cartão saía cortado; ep62 o neto "subia" na
  mesa ao ir até o pudim e o 1º quadro não mostrava a cena. Conferido nos renders finais: quem fala aparece, legendas inteiras,
  sem tela preta, áudio -16,6 a -17,0 dB, todos ≤ 50 s; boca do Pudim abre e fecha (6 quadros seguidos).
- O runner do GitHub travou 2 vezes no passo Setup (apt) no ep60; cancelei e disparei de novo (sem custo de voz).

## Números (geladeira_velocity 03:30 e Metricool)
- Inscritos 152 -> 158. Topo: ventilador (índice 48 h 10,4), novela (9,1), sacola (6,3). Fundo recente: pão de ontem (0,68),
  liquidificador (0,76) — só objetos, ninguém da família brigando.
- Pistas (sem 48 h): Ceia 11 refeita com netos e vó abrindo = 1.500 views em 9,4 h (o capítulo mais rápido desde a parte 1);
  "senta aí" (Tia x vó) 1.132 em 6,4 h; ep55 (guarda-roupa) 1.130 em 15 h, lento — o título contava o final.
- `exp: dois-na-disputa`: 2 de 4 acima da mediana (ventilador, pisca-pisca), 1 lento (ep55), 1 sem dado (foto). Continua.

## Decisão
Gente da família já disputando na 1ª fala + 1º quadro que se entende sem som (`exp: quadro-que-se-explica`, campo
"primeiro_quadro" no JSON). Itens "Aplicar já" de 22/12 marcados em recomendacoes.md.

## Mercado
Microdramas de comida/objeto falante seguem fortes e o YouTube empurra séries de Shorts. Usado hoje: final de temporada que
fecha o conflito e já abre a próxima (gancho das férias) e episódio publicado na hora em que a história acontece.

## Outros
- Biblioteca de personagens atualizada: Presente é o nº 62 (desenho + voz). cast.json com a voz dele.
- Painel atualizado: studio.json/events.json reexportados (evento nº 78), pendência de 22/12 resolvida.
- Playlist "Férias na casa da vó" (recomendação do Insights): sem Chrome nesta rodada; criar quando o capítulo 1 sair (25/12).
- Sem Chrome: o sino do Studio não foi conferido.

## Para o dono
- Nada bloqueado.
- Confirmação opcional: o Presente (nº 62 na Biblioteca) é uma caixa vermelha de papel amassado com fitas velhas e laço torto; voz de senhor ranzinza.

## Atualização 23/12, noite — "pode fazer" do dono ("tudo")
- Coletânea da Ceia (roda 24/12 10:20): o prompt já estava corrigido (versões ep54b/ep57b, parte 10 de fora com cena-ponte, título "A Ceia da Vó — o arco completo", 3 miniaturas). Nada a mudar.
- Miniaturas em teste: os prompts dos dois vídeos longos semanais (Quem Venceria? quinta, Geladeira sexta) agora pedem as 3 miniaturas (_thumb_a/b/c) e o teste no Studio; o da Geladeira também diz que nenhum Short entra em dois vídeos longos (27/12 sem capítulos da Ceia).
- Playlist "Férias na casa da vó": esta sessão não tem o Chrome do dono. A aprovação ficou registrada em recomendacoes.md para a primeira sessão com Chrome criar a playlist quando o capítulo 1 sair (25/12).
