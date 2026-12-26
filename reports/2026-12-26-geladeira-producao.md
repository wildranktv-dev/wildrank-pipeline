# Geladeira da Vó — produção diária de 26/12/2026 (episódios de 27/12)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo a política de
  conteúdo não autêntico (jul/2026) e o YPP de 01/02/2027.
- O que nós fazemos: os 3 títulos têm estruturas diferentes entre si e do anterior (frase gritada entre aspas + ":", frase + capítulo do
  arco, pergunta), todos ≤ 100 caracteres com " #shorts" (75, 92, 57), nenhum conta o final. Finais loop / revelação / virada interna
  (diferentes dos 2 anteriores). Pares de abertura Tia+neta, neta+neto, neto+vó (nenhum igual ao do episódio anterior). Fala ao público
  só no ep71 (o Celular, no fim; a anterior foi o ep65). Linha das vozes de IA nas 3 descrições; 1ºs comentários com 3 moldes
  diferentes; sem marcas e sem pessoas reais ("dona Cida" é inventada). "Eu sou feijão" não aparece. `"detalhes"` nos 3 JSONs, sem
  repetição; variety_check OK nos 3 (1 aviso aceito: no ep70 a vó tem a última fala, porque é ela quem abre o gancho do capítulo).

## Agendados (Metricool, 27/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "\"Esse pote tem meu NOME!\": a Tia escondeu sorvete no pote de feijão" (ep69-sorvete-no-pote-de-feijao; cozinha; 37,9 s;
  id 486461777). Tia x neta pelo pote; o Pote, pela 1ª vez na vida, está com sorvete de verdade; a Tia confessa que escreveu FEIJÃO
  pra ninguém pegar; a vó chega: "o sorvete é seu, filha. Mas o pote tem MEU nome". Final: loop (volta à 1ª fala).
- 18:00 — "Um ronco no sofá da vó acordou os netos de madrugada | Férias na Casa da Vó, parte 3" (ep70-ferias-parte3; sala; 43,8 s;
  id 486461796). Susto engraçado (recomendação 10): os netos acham que tem um bicho no sofá, o neto se esconde atrás do Ventilador
  ("eu sou magrinho!"), a neta quer ligar no três; era a vó roncando (callback da parte 2). Final: revelação + cartão "AMANHÃ: COMIDA!"
  (liga na parte 4, "tá bom de comida?").
- 21:00 — "Quantas flores de bom dia cabem no celular da vó?" (ep71-flores-de-bom-dia; quarto; 43,3 s; id 486461819). Neto x vó pelo
  celular cheio de flores de bom dia; o neto apaga uma flor pra baixar jogo e o Celular apaga o jogo. Final: virada interna.
- 16:00 de 27/12 fica sem longo (decisão do dono de 25/12; o rascunho continua rascunho). QV usa 12:02/18:02: nada no mesmo minuto.

## QA
- 1º render com 4 planos ruins, corrigidos com 1 re-render cada (reuse_audio=true, voz paga uma vez só):
  ep69 — a ação "levar" punha o pote em close na frente do rosto da vó durante a fala dela: trocada por "ir_ate" com close na vó;
  ep70 — close do neto cortava o rosto (virou plano médio); na fala "o bicho era a VÓ" o neto estava escondido atrás do Ventilador
  e não aparecia (ganhou "aparecer"); o cartão final "AMANHÃ: TÁ BOM DE COMIDA?" saía cortado na borda (virou "AMANHÃ: COMIDA!");
  ep71 — depois do "ameaçar" a vó ficava na frente do Celular nas falas dele (ação tirada; Celular maior).
- Conferido nos renders finais: quem fala aparece em todas as falas, legendas inteiras e sem [tags], sem tela preta (blackdetect 0),
  áudio −16,2 a −16,7 dB, todos ≤ 44 s; boca da vó abre e fecha em quadros seguidos (0,5 s).
- Vozes de sempre do cast.json (nenhum personagem novo).

## Números (geladeira_velocity, geladeira_analytics, Metricool YTEV01)
- Inscritos 186 -> **203** (+17 em 1 dia, 2º recorde seguido).
- Fecharam 48 h: Ceia 12 refeita idx 1,08 (1.736), foto de Natal 0,92 (1.571), Vó Raiz x Moderna 1 0,72 (1.197).
- 24 h: papel de presente **4,2** (5.566; 6.265 agora, 2º maior 1º dia do canal), Ceia 13 1,18, pudim 0,81.
- Sem 24 h: Férias parte 1 2.503 em 9 h (melhor começo de capítulo de arco), nomes da família 1.576 em 6 h, pavê 1.281 em 15 h.
- Melhor: papel de presente (dois netos + um objeto na tela + "Me DÁ! É MEU!"). Pior com 48 h: Vó Raiz x Moderna 1 (duas vós
  conversando, sem objeto disputado nem posse na 1ª fala).
- `exp: dois-na-disputa` **fechado**: objeto disputado no 1º quadro + 1ª fala reclamando a posse = acima da mediana; disputa sem objeto
  ou com oferta/queixa na 1ª fala = abaixo. Novo rótulo `exp: posse-gritada` nos 3 de hoje (ler com 48 h em 29/12).

## Decisão
27/12 = três 1ªs falas de posse/acusação gritada com o objeto nomeado, frases diferentes ("Larga! Esse pote tem meu NOME!",
"Para de RONCAR, menino!", "Esse celular agora é MEU, vó!"). Itens "Aplicar já" 1, 2 e 10 de 25/12 marcados como aplicados.

## Mercado
Microdramas seguem crescendo como série curta com gancho (Deloitte TMT 2026, VML); marcas testaram microdramas no Natal (Digiday);
microdramas de frutas/bichos que falam seguem nas paradas, muitos feitos em massa e criticados como "slop". Usado: cartão do próximo
capítulo e história fechada em cada episódio; evitar volume sem história e visual fotorrealista.

## Créditos ElevenLabs
Saldo não lido (o log do render não mostra). Hoje: 3 episódios, ~1,1 mil caracteres na 1ª passada; re-renders sem pagar voz.
O plano renova amanhã (27/12).

## Outros
- Playlist "Férias na casa da vó" e ep60 na playlist "Coisas que só acontecem na casa da vó": sem Chrome nesta rodada; continuam para
  a 1ª sessão com o Chrome do dono.
- Sem Chrome: o sino do Studio não foi conferido. Painel (studio.json/events.json) não reexportado nesta rodada.
- Nova premissa na fila: o áudio de 5 minutos da vó no grupo da família.

## Precisa do dono:
Nada.
