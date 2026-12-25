# Geladeira da Vó — produção diária de 25/12/2026 (episódios de 26/12)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo a política de
  conteúdo não autêntico (jul/2026) e o YPP de 01/02/2027.
- O que nós fazemos: 3 títulos com estruturas novas ("X: frase", lista "Dois netos, um sofá e...", duas frases "Na casa da vó só...
  E...") e nenhum conta o final. Finais revelação / inversão de papéis / plano que falha (diferentes entre si e dos 2 anteriores).
  Pares de abertura neto+Tia, vó+neta, neto+neta (nenhum igual ao do episódio anterior; o ep65 abriu com vó+neto). Fala ao público
  em nenhum (a última foi o ep65). Linha das vozes de IA nas 3 descrições; 1ºs comentários com 3 moldes diferentes; sem marcas e sem
  pessoas reais. `"detalhes"` nos 3 JSONs, sem repetição entre eles; variety_check OK nos 3, sem aviso.
- Diálogo: ep66 ficou com 410 caracteres (limite ~400) e 44,6 s; os outros ≤ 400. Todos entre 44,6 e 45,5 s.

## Agendados (Metricool, 26/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "Uva-passa no arroz: o neto abriu um tribunal no almoço da vó" (ep66-uva-passa-tribunal; cozinha; 44,6 s). O neto quer
  julgamento, a Tia "não bota mas também não tira", a vó defende o arroz de Natal; a Uva-passa revela que a vó passa as dela pro prato
  do neto: a vó também NUNCA gostou, só bota porque a mãe dela botava. "Tribunal encerrado: culpa da BISAVÓ!" Final: revelacao.
  Premissa com demanda do Insights de 23/12, agora com gente (a versão só de objetos, Ceia 7, teve índice 0,98).
- 18:00 — "Dois netos, um sofá e uma almofada que não quer ser travesseiro | Férias na Casa da Vó, parte 2" (ep67-ferias-parte2;
  sala; 45,5 s). Neta e neto disputam o sofá, a Almofada se esconde atrás da vó, a vó fica com o sofá e manda os netos pra cama
  dela, "que range... e de noite a casa faz barulho". Final: inversao_papeis + cartão "AMANHÃ: O BARULHO" (liga na parte 3).
  Sem novela/TV (premissa em pausa pela recomendação).
- 21:00 — "Na casa da vó só uma tomada funciona. E os dois netos precisam dela" (ep68-tomada-boa; sala; 45,1 s). **1º teste
  `exp: disputa-as-21`** (receita do ep60: dois netos + um objeto). Os netos se juntam para tirar o Pisca-pisca da tomada, a vó
  desliga TUDO por causa da conta de luz e a tomada vira do liquidificador. Final: plano_falha.
- 16:00 continua livre na Geladeira; o QV usa 12:02/18:02 (2 min dos nossos horários).

## QA
- 1º render com planos ruins, corrigidos com 1 re-render cada (reuse_audio=true, voz paga uma vez só):
  ep66 — a Tia ficava atrás da xícara da mesa (rosto coberto) e o neto cortado na borda: Tia e vó reposicionadas (como no ep57b),
  closes do neto trocados por plano médio, fala final da Tia em close;
  ep67 — os dois netos iam para o mesmo lugar e a câmera da neta mostrava o neto: cada um vai para um lado do sofá;
  ep68 — close da neta cortava o rosto.
- Conferido nos renders finais: quem fala aparece, legendas inteiras e sem [tags], sem tela preta (blackdetect 0), áudio −15,9 a
  −16,7 dB, todos ≤ 46 s; boca do Pisca-pisca abre e fecha (6 quadros seguidos, 0,1 s). Ensaio local do ep66 antes do re-render.
- Vozes de sempre do cast.json (nenhum personagem novo).

## Números (geladeira_velocity 03:30, geladeira_analytics, Metricool)
- Inscritos 169 -> **186** (+17 em 1 dia, recorde diário; Metricool YTEV01).
- ep60 (papel de presente) = 5.235 views em 15,4 h: a caminho do 2º ou 3º maior 1º dia do canal (ventilador 8.888 em 24 h, sacola 4.906).
- Topo do índice 48 h: ventilador 10,4, sacola 6,3, bolo 1,4, pisca-pisca 1,33. Fundo: esconderijo 0,59, "senta aí" 0,63, pão 0,68,
  novela 0,76.
- Pistas (sem 48 h): Ceia 12 refeita 1.694 (idx 24 h 0,99), foto 1.565 (0,95), Vó Raiz x Moderna 1 1.171 (0,77, parada), Ceia 13 1.293
  em 9,5 h, pudim 1.193 em 6,5 h.
- `exp: dois-na-disputa` (leitura parcial): só o ep60 disparou; Tia x vó e netos x bilhete ficaram no fundo. O que separa é um objeto
  físico disputado já no 1º quadro. Continua aberto até ler ep58–62 com 48 h (26/12).

## Decisão
26/12 = três disputas por um objeto concreto visível no 1º quadro (arroz com passa, sofá, tomada), com gente abrindo e pares
diferentes. Itens "Aplicar já" de 24/12 aplicados (receita do ep60 nos avulsos, "detalhes", uva-passa com gente, palavras "casa da
vó/férias" no capítulo).

## Mercado
Microdramas: o setor fala em apostar em qualidade e história original contra o "AI slop" (People's Daily, 11/12). Usado: capítulo
que se entende sozinho, com gancho no cartão final; nada copiado.

## Créditos ElevenLabs
Saldo não lido (o log do render não mostra). Ontem havia ~55 mil livres até a renovação de 27/12; os 3 episódios de hoje gastaram
só a 1ª passada de vozes (~1,2 mil caracteres).

## Outros
- Playlist "Férias na casa da vó" e ep60 na playlist "Coisas que só acontecem na casa da vó": sem Chrome nesta rodada; continuam para
  a 1ª sessão com o Chrome do dono depois de 25/12 18:00.
- Sem Chrome: o sino do Studio não foi conferido. Painel (studio.json/events.json) não reexportado nesta rodada.

## Precisa do dono:
Nada.
