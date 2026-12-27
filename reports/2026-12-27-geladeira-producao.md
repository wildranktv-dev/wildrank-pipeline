# Geladeira da Vó — produção diária de 27/12/2026 (episódios de 28/12)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo a política de
  conteúdo não autêntico (jul/2026) e o YPP de 01/02/2027. Sino do Studio não conferido (sem Chrome).
- O que nós fazemos: os 3 títulos têm estruturas diferentes entre si e do anterior (frase com "e", capítulo do arco, prazo + "só tem UMA"),
  todos ≤ 100 caracteres com " #shorts" (77, 85, 77) e nenhum conta o final. Finais inversao_papeis / plano_falha / revelacao (diferentes
  dos 2 anteriores). Pares de abertura Tia+neta, vó+neto, neta+neto (nenhum igual ao anterior). Fala ao público: nenhuma (a última foi o
  ep71). Linha das vozes de IA nas 3 descrições; 1ºs comentários com 3 moldes diferentes; sem marcas, sem times nem pessoas reais.
  `"detalhes"` nos 3 JSONs, sem repetição; variety_check OK nos 3.
- Detalhe aceito: a palavra "QUEM" aparece na 1ª fala do ep72 e na 2ª fala do ep73 (a 1ª fala do ep73 é o ultimato da vó).

## Agendados (Metricool, 28/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "A vó mandou um áudio de 5 minutos no grupo da família e ninguém ouviu" (ep72-audio-de-cinco-minutos; sala; 39,8 s;
  id 487848409). A Tia e a neta mandam coraçãozinho sem ouvir; o Celular avisa que no minuto 4 a vó perguntava quem queria a receita do
  bolo de fubá; agora a Tia tem que ouvir o áudio e mais quatro. Final: inversao_papeis.
- 18:00 — "O prato dos netos enche sozinho na casa da vó | Férias na Casa da Vó, parte 4" (ep73-ferias-parte4; cozinha; 38,5 s;
  id 487850856). Ultimato da vó, os netos passam comida um pro outro, trégua, e quem enche os pratos é a Panela. Sobremesa em dobro;
  cartão "AMANHÃ: A GARRAFA" (liga na parte 5). Final: plano_falha.
- 21:00 — "Faltam 3 dias pro Ano Novo e só tem UMA camiseta branca na casa da vó" (ep74-camiseta-branca; quarto; 44,0 s; id 487848429).
  Netos em disputa (`exp: disputa-as-21`, 2º teste); o Guarda-roupa entrega que a vó vai de amarelo ("dá dinheiro") e a camiseta é a de
  dormir dela. 1º avulso de Ano Novo; detalhes anotados na fila para o especial de 31/12 não usar. Final: revelacao.
- Nada no mesmo minuto de outro post (QV em 12:02/18:02).

## QA
- 1º render: no ep73 a ação "sair" na 1ª fala escondia a vó enquanto ela falava. Corrigido (ela aponta na 1ª fala e sai na 2ª) e
  re-renderizado com reuse_audio=true (voz paga uma vez só).
- Conferido nos renders finais: quem fala aparece em todas as falas (a vó entra deslizando no ep72 em ~0,3 s), legendas inteiras e sem
  [tags], sem tela preta (blackdetect 0), áudio −16,5 a −16,8 dB, todos ≤ 44 s. No ep73 a toalha da mesa fica grande na frente nas falas
  da Panela, mas ela aparece inteira. No ep74 o bilhete antigo da vó dentro do guarda-roupa ("EU SABIA!") aparece de fundo.
- Vozes de sempre do cast.json (nenhum personagem novo).

## Números (geladeira_velocity ~03:20, Metricool YTEV01)
- Inscritos 203 -> **217** (+14 em 1 dia).
- Fecharam 48 h: papel de presente **4,54** (6.431), Ceia 13 1,10, pudim 0,73, Vó Raiz x Moderna 1 0,72.
- 24 h: **Férias parte 1 2,81** (3.895; 5.291 agora), nomes da família 1,44, pavê 0,87.
- Melhor: papel de presente (dois netos + objeto + "Me DÁ! É MEU!"). Pior com 48 h: Vó Raiz x Moderna 1 (conversa sem objeto cobrado).
- `exp: posse-gritada` (ep69–71) lê com 48 h em 29/12; `disputa-as-21` 2º teste hoje.

## Decisão
1ª fala = cobrança por objeto ou prazo concreto, palavra variando (QUEM / ultimato / MEU). Itens "Aplicar já" 1 e 2 de 26/12 marcados como
aplicados. Começa o clima de Ano Novo pelo avulso das 21:00 (os de 29/12 a 01/01 seguem a fila "Semana do Réveillon").

## Mercado
O YouTube está empurrando Shorts em série (série episódica e assinatura de séries anunciadas em set/2026); microdramas seguem crescendo, e os
de frutas/bichos que falam seguem virais, muitos feitos em massa. Usado: "parte N" + cartão do próximo capítulo e uma história fechada em
cada episódio; evitar volume sem história e visual fotorrealista.

## Créditos ElevenLabs
Saldo não lido (o log do render não mostra). Hoje: 3 episódios, ~1,15 mil caracteres; o re-render do ep73 não pagou voz. O plano renova hoje (27/12).

## Outros
- Playlist "Férias na casa da vó" e ep60 na playlist "Coisas que só acontecem na casa da vó": sem Chrome nesta rodada; ficam para a revisão
  semanal de hoje (10:23) ou a 1ª sessão com o Chrome do dono.
- Painel (studio.json/events.json) não reexportado nesta rodada.
- Fila: 2 premissas novas (papel-alumínio reaproveitado; "já tomou banho?"). 54 temas abertos.

## Precisa do dono:
Nada.
