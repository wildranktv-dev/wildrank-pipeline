# Geladeira da Vó — produção diária de 29/12/2026 (episódios de 30/12)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem a política de conteúdo não autêntico
  (jul/2026) e o YPP de 01/02/2027. Sino do Studio não conferido (sem Chrome).
- O que nós fazemos: os 3 títulos têm estruturas diferentes entre si e do anterior (dois-pontos / duas frases curtas / dois-pontos com o nome da
  série; o anterior era "A vó guardou... Agora..."), todos ≤ 100 caracteres com " #shorts" (75, 96, 93), nenhum conta o final, e o 1º e o 3º
  têm "virada". Finais inversao_papeis / virada_interna / final_feliz (nenhum igual aos 2 anteriores). Pares de abertura neto+vó, neta+vó,
  neto+vó-moderna (nenhum igual ao anterior). Fala ao público: nenhuma. Linha das vozes de IA nas 3 descrições; 1ºs comentários com moldes
  diferentes; sem marcas nem pessoas reais. `"detalhes"` nos 3 JSONs, sem repetir os de 28–29/12 nem o relógio (reservado ao especial).
- Segurança: na Vó Raiz x Moderna ninguém sobe em cadeira pulando (a cadeira fica só na fala); a "onda" é um copinho de água no pé da vó.

## Agendados (Metricool, 30/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "Lentilha no arroz, na farofa e até no pudim: a virada na casa da vó" (ep78-lentilha-em-tudo; cozinha; 41,6 s; id 491602593).
  A vó põe lentilha em tudo "pra dar dinheiro"; o Feijão fica com ciúme ("lentilha é feijão que fez intercâmbio") e se mistura no prato do
  neto: feijão com lentilha = dinheiro em dobro. Final: inversao_papeis.
- 18:00 — "O joelho da vó diz que vai chover. O celular diz que não | Férias na Casa da Vó, parte 6" (ep79-ferias-parte6; sala; 45,5 s;
  id 491599342). A neta abre com o meme e o prazo ("chove ANTES do almoço! O JOELHO doeu!"); o celular diz zero por cento, os netos apostam a
  sobremesa, o celular morre com 1%; o joelho doeu porque o neto sentou nele. Celular no lugar da TV (premissa TV/novela em pausa). Cartão
  "AMANHÃ: A VIRADA!".
- 21:00 — "Virada sem praia: sete ondas no celular e uma cadeira | Vó Raiz x Vó Moderna, parte 2" (ep80-vo-raiz-moderna-2; cozinha; 44,4 s;
  id 491599372). O neto cobra o mar das sete ondas; Vó Raiz = subir na cadeira à meia-noite com o pé direito, Vó Moderna = ondas baixadas no
  celular; a Raiz pula as ondas do celular escondida e a neta traz o copinho de água. Lentilha/romã/metas da fila trocadas para não repetir o
  detalhe do 12:00 nem o romã de ontem. Final: final_feliz.
- Nada no mesmo minuto de outro post (QV em 30/12: 12:02, 16:00 longo, 18:02).

## QA
- 1º render: (1) ep78 — o Feijão ficava escondido atrás do neto no 1º quadro e a vó cortada na borda; (2) ep80 — na fala "Aaai, MOLHOU!" a
  cabeça do neto tapava a boca da vó.
- Correções, re-renderizadas com reuse_audio=true (nenhuma voz paga de novo): ep78 com o neto à direita e plano geral na 1ª fala (2 re-renders);
  ep80 com o neto mais à esquerda e plano médio na fala da vó.
- Conferido nos renders finais: quem fala aparece em todas as falas, legendas inteiras e sem [tags], sem tela preta, áudio −16,1 a −16,6 dB,
  boca do vó abrindo e fechando (6 quadros seguidos no ep78). ep79 tem 45,5 s (meio segundo acima dos 30–45, contando o cartão final;
  bem abaixo dos 60).
- Personagem com voz nova: **Feijão** (desenho aprovado do elenco, já em produção). Voz = a padrão do canal; fixada em cast.json por voice_id.
  Biblioteca de personagens atualizada (fala real do ep78).

## Números (geladeira_velocity ~04:45, Metricool YTEV01)
- Inscritos 257 -> **302** (+45 em 1 dia).
- Pote de feijão 14.086 em 40,6 h (índice 24 h 7,93); áudio de 5 minutos 6.376 em 16,5 h; flores 1.645 (1,09 em 24 h); Férias 3 1.289 (0,77);
  Férias 4 1.561 em 10,6 h; camiseta branca 1.223 em 7,6 h (saiu publicada, como o Supervisor pediu para conferir).
- `exp: posse-gritada` FECHADO: o grito na 1ª fala não explica nada sozinho; o que decide é a situação-meme de vó. `disputa-as-21` lê amanhã.

## Decisão
Os de cima têm situação "coisa de vó" reconhecível no 1º segundo (objeto ou celular/grupo da família). Hoje: simpatia da lentilha, joelho que
prevê chuva contra o app do celular, simpatias da virada raiz x moderna. Itens "Aplicar já" 1, 2, 6 e 7 de 28/12 aplicados e marcados em recomendacoes.md.

## Mercado
Circulam momentos reais de avós e listas genéricas de "curtas de IA do dia a dia". Usado: simpatia de vó do Ano Novo com a família em cena.
Evitar: piada genérica sem a vó, marca, copiar quadro de outro canal.

## Créditos ElevenLabs
Saldo não lido (o log do render não mostra). Hoje: 3 episódios, ~1,16 mil caracteres; os 3 re-renders não pagaram voz.

## Outros
- Playlist "Férias na casa da vó", ep60 na "Coisas que só acontecem na casa da vó" e o especial em playlist: sem Chrome; continuam pendentes.
- Painel (studio.json/events.json) não reexportado nesta rodada.
- Fila do Réveillon para 31/12–01/01: 12 uvas, metas na geladeira, fogos, almoço do dia 1º, abraço da meia-noite. 49 temas abertos.

## Precisa do dono:
Nada.
