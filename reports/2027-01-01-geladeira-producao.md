# Geladeira da Vó — produção diária de 01/01/2027 (episódios de 02/01 e 03/01)

## Primeiro o mais importante
- Nada crítico. Enchi os próximos 3 horários livres em ordem (CLAUDE.md, Revisor 01/01 item 1): **sáb 02/01 21:00, dom 03/01 12:00 e dom 03/01 18:00**.
  Fica para a produção de amanhã: **03/01 21:00, 04/01 12:00 e 04/01 18:00** (Férias parte 11, "a casa em greve"; o cartão do ep91 já promete "AMANHÃ: GREVE!").
- Nenhum dos 3 usa a Kiki (estreia 02/01 12:00; próximo Short com ela no mínimo seg 04/01). Nada de Réveillon.
- Vigia conferido às 07:50 UTC: um run em andamento (desde 04:59 UTC) e o próximo já na fila. Não disparei nada à mão.

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (só reaparece o YPP de 01/02/2027, já registrado). Sino do Studio não conferido (sem Chrome).
- O que fazemos: 3 títulos com estruturas diferentes entre si e do anterior (ep88 "O neto se escondeu atrás da vó até..."), de 65, 65 e 98 caracteres com " #shorts";
  nenhum conta o final. Pares de abertura vó+neto, neta+neto, vó+neta (nenhum igual ao do episódio anterior). Finais inversao_papeis, plano_falha, revelacao
  (nenhum igual aos 2 anteriores; nenhum veredito da vó nem bordão). Estrelas Celular, Pudim, Controle. Sem fala ao público. Linha das vozes de IA nas 3 descrições;
  1ºs comentários com moldes diferentes; sem marcas nem pessoas reais. Linha em policy-watch.md.

## Agendados (Metricool, públicos, 2D v2, COMEDY, sem "feito para crianças")
- **02/01 21:00** — "Começou a trovejar e a vó tirou até a geladeira da tomada" (ep89-trovoada-da-vo; sala; 36,2 s; id 497378877). "Coisa de vó" do dia +
  Em alta (trovoada, Insights 30/12). Abre com a vó tomando o celular do neto ("Larga esse CELULAR! DESLIGA!"), como pediu o Insights. O Celular com 2% entra em
  pânico, a vó cobre o espelho e tira até a geladeira da tomada; o neto que dizia "é lenda" é quem pede o pano pro espelho. A crença é da vó; o neto diz que é lenda.
- **03/01 12:00** — "\"Nada de doce\", diz a lista da mãe. A vó achou uma brecha" (ep90-lista-da-mae; cozinha; 41,8 s; id 497385033). Em alta de 31/12 (lista
  de regras da Mãe; premissa nossa, sem "suco de cola" nem horário de Portugal). Abre com a neta barrando o neto no pudim; a vó: "pudim não é doce, é SOBREMESA";
  no verso do papel a Mãe escreveu pra vó: "NADA de sobremesa escondida". Callback da bronca de ontem (parte 9).
- **03/01 18:00** — "A xícara de visita da vó apareceu colada e ninguém assume | Férias na Casa da Vó, parte 10" (ep91-ferias-parte10; cozinha; 39,3 s;
  id 497385055). Cada um tem álibi (o neto "tava levando bronca da mãe"); o Controle, detetive da casa (ep40), examina a cola: "em 1998 só tinha UMA pessoa nessa
  cozinha". Foi a vó. Troquei o Limão do plano pelo Controle (mora na casa toda e já foi detetive). Cartão "AMANHÃ: GREVE!".
- Nenhum no mesmo minuto de outro post (QV 02/01 e 03/01 às 12:02 e 18:02).

## QA
- ep89 aprovado no 1º render (quem fala aparece em todas as falas; o neto fica meio na borda no 1º quadro, mas com o rosto visível).
- ep90: na fala da vó ("Deixa a vó ler..."), a cabeça do neto tapava a vó. ep91: na fala do neto ("Eu tenho álibi"), a vó ficava na frente dele. Causa: na cozinha,
  vó e neto estavam na mesma linha de profundidade, e no ep91 a vó ficava do lado da neta depois de "ameaçar". Corrigi as posições, fiz a vó voltar ao lugar e testei
  num render local antes. Re-render no GitHub com reuse_audio=true (nenhuma voz paga de novo). Conferi nas grades finais.
- Finais: legendas inteiras e sem [tags], sem tela preta, áudio −16,1 a −16,4 dB, 36–42 s (faixa de 34–42 s do Insights).

## Números (geladeira_velocity ~04:40, Metricool YTEV01)
- Inscritos 333 -> **338** (+5).
- Fecharam 48 h: lentilha 1.114 (índice 0,67), romã 1.110 (0,66), Férias 6 1.127 (0,68). Todos abriam com uma pessoa explicando uma crença.
- No terço de cima estão os episódios que abrem com dois disputando ou escondendo um objeto e têm 38–40 s: o pote com NOME (índice 8,71), o áudio (4,59), o papel de presente (4,54), Férias 5 (3,37) e o peru (3,04).
- Decisão em insights.md: 1ª fala com alguém tomando um objeto de outra pessoa nos 3 episódios; 36–42 s.
- Hipóteses para ler em 48 h: ep89 passa do índice 1,0 às 21:00; ep90 passa de 2 mil.

## Mercado
Nada novo de formato. Os microdramas de IA com frutas e objetos (traição, choro) seguem em alta, e é isso que a política de jul/2026 mira. Adotado: conflito de família
no 1º segundo e objeto falante como reviravolta. Evitado: romance e drama sem piada.

## Créditos ElevenLabs
Saldo não lido (o log não mostra). 3 episódios, ~1,1 mil caracteres; os 2 re-renders não pagaram voz. Vozes iguais às do cast.json (Controle "BR Joe", Celular "BR Bunty",
Pudim "BR Amandoca"): nada novo a gravar.

## Outros
- "Aplicar já" 1, 2 e 3 de recomendacoes.md marcados como aplicados em 01/01. A lista da Mãe também foi usada como Em alta (03–05/01).
- 2 ideias novas na fila "Coisa de vó" (saco de pão velho, controle escondido pra economizar luz); mais de 9 temas abertos.
- Playlists e painel: sem Chrome e sem as ferramentas de dados do painel nesta rodada; continuam pendentes.

## Precisa do dono:
Nada.
