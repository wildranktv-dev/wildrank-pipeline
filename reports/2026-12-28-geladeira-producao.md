# Geladeira da Vó — produção diária de 28/12/2026 (episódios de 29/12)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo a política de conteúdo
  não autêntico (jul/2026) e o YPP de 01/02/2027. Sino do Studio não conferido (sem Chrome).
- O que nós fazemos: os 3 títulos têm estruturas diferentes entre si e do anterior ("Cinco dias depois do Natal, ...", "Na geladeira da vó,
  ... | Férias, parte 5", "A vó guardou ... Agora ninguém acha ..."), todos ≤ 100 caracteres com " #shorts" (77, 93, 81) e nenhum conta o
  final. Finais confissao / loop / revelacao (diferentes dos 2 anteriores). Pares de abertura Tia+vó, neto+neta, vó+neta (nenhum igual ao
  anterior). Fala ao público: nenhuma (a última foi o ep71). Linha das vozes de IA nas 3 descrições; 1ºs comentários com 3 moldes diferentes;
  sem marcas nem pessoas reais. `"detalhes"` nos 3 JSONs, sem repetição entre eles nem com o especial (relógio continua reservado).
- Segurança de comida: o peru do ep75 é dito CONGELADO pela vó (nada de sugerir sobra de 5 dias na geladeira).

## Agendados (Metricool, 29/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "Cinco dias depois do Natal, o peru da vó ainda aparece em todo almoço" (ep75-sobra-do-peru; cozinha; 38,7 s; id 489490022).
  A Tia reclama do peru todo dia; o Peru já foi ceia, sanduíche, farofa e arroz; quem leva um pedaço toda madrugada é a própria Tia.
  Final: confissao. Callback: o peru da Tia (Ceia 12).
- 18:00 — "Na geladeira da vó, a garrafa de refri tem um segredo | Férias na Casa da Vó, parte 5" (ep76-ferias-parte5; cozinha; 37,5 s;
  id 489490093). O neto guarda o "refri" pro Ano Novo, é água; a vó escondeu o refri de verdade na garrafa de água; a última fala repete a
  primeira (loop). Cartão "AMANHÃ: CHUVA?" (liga na parte 6, o joelho da vó).
- 21:00 — "A vó guardou a semente de romã na carteira. Agora ninguém acha a carteira" (ep77-roma-na-carteira; sala; 45,0 s; id 489495171).
  A carteira estava costurada dentro da Almofada. Final: revelacao. 2º avulso de Ano Novo.
- Nada no mesmo minuto de outro post (QV em 12:02/18:02 no dia 29).

## QA
- 1º render: (1) no ep76 a Garrafa do elenco é o suco de uva roxo com "UVA" no rótulo, o que não combinava com "achei refri"; (2) no ep75 a vó
  ficava cortada na borda no 1º quadro; (3) no ep77 a neta ficava cortada no 1º quadro; (4) no ep76 o cartão "AMANHÃ: VAI CHOVER" saía cortado
  e a reação do neto cobria parte da fala da vó.
- Correções, todas re-renderizadas com reuse_audio=true (nenhuma voz paga de novo): campo novo `"looks"` no render2d (a Garrafa desenhada como
  o "Refri (sem marca)" do elenco aprovado, mesma voz), vó e neta reposicionadas, plano geral sem aproximação na 1ª fala, cartão mais curto,
  reação tirada. O re-render do ep77 travou 17 min no "Setup" do GitHub; cancelei e disparei de novo (deu certo).
- Conferido nos renders finais: quem fala aparece em todas as falas, legendas inteiras e sem [tags], sem tela preta, áudio −15,7 a −17,5 dB,
  boca abrindo e fechando (6 quadros seguidos da vó no ep75). O ep77 tem 45,0 s (no limite dos 30–45 s, contando o cartão final).
- Nenhum personagem novo com voz (o refri usa a voz da Garrafa, BR Will).

## Números (geladeira_velocity ~04:30, Metricool YTEV01)
- Inscritos 217 -> **257** (+40 em 1 dia, o maior salto até agora).
- Fecharam 48 h: **Férias parte 1 5.756 (índice 3,98)**, nomes da família 2.584 (1,56). 24 h: uva-passa 0,89, Férias parte 2 0,97, tomada 0,89.
- Em andamento: **pote de feijão 7.908 em 12,5 h**, Férias parte 3 1.167 em 6,5 h, flores de bom dia 965 em 3,5 h.
- `exp: posse-gritada` lê com 48 h amanhã (29/12); `disputa-as-21` (ep74) roda hoje às 21:00.

## Decisão
Os 3 melhores dos últimos 12 têm um objeto-meme da casa da vó no 1º quadro (papel de presente guardado, malas sumidas, pote de sorvete com
feijão). Hoje os 3 episódios giram em torno de um objeto assim (peru que volta todo dia, garrafa de refri com água, romã na carteira). Itens
"Aplicar já" 1 e 2 de 27/12 marcados como aplicados.

## Mercado
Microdramas seguem empurrados pelo YouTube Brasil e já há teste de microdrama "comprável" com varejo; a trend de "objetos que falam revoltados"
feita em massa por IA está saturada. Usado: objeto que o público reconhece da própria casa + história fechada + capítulo. Evitar: objeto
falando sozinho sem situação humana, qualquer produto/marca.

## Créditos ElevenLabs
Saldo não lido (o log do render não mostra). Hoje: 3 episódios, ~1,18 mil caracteres; os 3 re-renders não pagaram voz.

## Outros
- Playlist "Férias na casa da vó" e ep60 na playlist "Coisas que só acontecem na casa da vó": sem Chrome nesta rodada; continuam pendentes.
- Painel (studio.json/events.json) não reexportado nesta rodada.
- Fila: 1 premissa nova (talheres "de visita"). 52 temas abertos. Fila "Semana do Réveillon": usados sobra do peru e romã; o especial de
  31/12 não usa os detalhes de hoje (anotados na fila).

## Precisa do dono:
Nada.
