# Geladeira da Vó — produção diária de 31/12/2026 (episódios de 01/01 e 02/01)

## Primeiro o mais importante
- Nada crítico. O post de 30/12 21:00 (Vó Raiz x Vó Moderna parte 2), que falhou por cota, já tinha sido republicado pelo Supervisor para **hoje 15:00**
  (id 495245170, PENDING às 04:40). Hoje sobem 5 vídeos da Geladeira (12:00, 15:00, especial 16:00, 18:00, 21:00): o Caça-falhas confere o 15:00 e o especial,
  o lembrete do Supervisor (21:14) confere o 21:00.
- Horários enchidos em ordem (Revisor 31/12 item 1): **01/01 18:00, 01/01 21:00 e 02/01 18:00**. Fica para a produção de amanhã: **02/01 21:00** (a "coisa de vó"
  do dia, porque o 12:00 é a estreia da Kiki; a trovoada do Em alta serve) e 03/01.

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (bate com o Revisor das 03:13). Sino do Studio não conferido (sem Chrome).
- O que nós fazemos: os 3 títulos com estruturas diferentes entre si e do anterior (ep85 "Quando é dia 1º..."), 98, 77 e 92 caracteres com " #shorts",
  nenhum conta o final. Pares de abertura neta+neto, vó+neta, Mãe+neto (nenhum igual ao anterior, nem ao ep82b Kiki+vó). Finais revelacao, confissao e
  virada_interna (nenhum igual aos 2 anteriores). Nenhuma fala ao público. Linha das vozes de IA nas 3 descrições; 1ºs comentários com moldes diferentes;
  sem marcas nem pessoas reais. **Sem Kiki** antes da estreia (Revisor 31/12 item 2). Linha em policy-watch.md.

## Agendados (Metricool, públicos, 2D v2, COMEDY, sem "feito para crianças")
- **01/01 18:00** — "Silêncio, que a vó dormiu: quem fizer barulho lava a louça | Férias na Casa da Vó, parte 8" (ep86-ferias-parte8; cozinha; 40,0 s;
  id 495700869). A vó cochila depois do almoço; quem fizer barulho lava a louça da virada. O neto com fome pede uma vitamina "baixinho" ao Liquidificador
  ("eu nasci pra fazer VRUUUM"). O silêncio é que acorda a vó ("quieto assim é ARTE"). Revelação: a louça está lavada desde ontem, porque a vó lavou tudo na
  virada e fingiu que dormiu (paga a parte 7). Cartão "AMANHÃ: A BRONCA!".
- **01/01 21:00** — "Arroz queimado no dia 1º? Pra vó, a culpa é da cor da roupa da virada" (ep87-cor-da-roupa-da-virada; cozinha; 38,3 s; id 495709617).
  É a **"coisa de vó" do dia com o tema Em alta** (Insights 30/12; recomendacoes itens 1 e 4): a vó culpa o roxo da neta pelo arroz e o verde do neto pelo
  feijão, "branco é paz"; a Panela confessa que queimou de propósito pra ter raspinha; os netos brigam pela raspinha e a vó: "é o roxo". Não usa a camiseta
  branca nem o vestido amarelo do ep74.
- **02/01 18:00** — "O neto se escondeu atrás da vó até a mãe contar tudo | Férias na Casa da Vó, parte 9" (ep88-ferias-parte9; sala + a Mãe na cozinha dela
  ao telefone; 36,3 s; id 495700908). **Estreia da Mãe.** A vó jura que o neto é um anjo até saber que ele mandou no grupo da família o vídeo dela roncando na
  virada "com legenda". A vó entrega o neto; a bronca é só falada. Cartão "AMANHÃ: QUEBROU!".
- Nenhum no mesmo minuto de outro post (QV 01/01 e 02/01 às 12:02 e 18:02).

## Personagem nova: a Mãe
- O desenho dela já estava no elenco aprovado (design_cast.py) e ligado ao render2d (E.FN + MOODS). Conferi a folha PNG (5 humores) antes do render.
- Voz escolhida pelo voices.py: **BR Carla - Clear, Confident and F**, gravada em cartoon/cast.json. Boca abre e fecha em 6 quadros seguidos.
- Biblioteca de personagens atualizada (só personagens.json e voz/mae.mp3).
- Correção no cast.json: a Panela tinha ganhado voz no ep73 (28/12), mas a voz não tinha sido gravada. Gravei "BR Carla - Energetic and Confiden" para ela
  manter a mesma voz (o ep87 já usou essa).

## QA
- 1º render: (1) ep86: a vó cortada na borda do 1º quadro; (2) ep87: a neta escondida no 1º quadro e na fala dela, a Panela tapada pelos netos;
  (3) ep88: cartão "AMANHÃ: O QUE QUEBROU?" cortado nas bordas e o neto meio fora do quadro ao se esconder.
- Corrigido com re-render, sempre com reuse_audio=true (nenhuma voz paga de novo): ep86 1 vez, ep88 1 vez, ep87 3 vezes. No ep87, testei o enquadramento num
  render local antes de mandar ao GitHub.
- Conferido nos finais: quem fala aparece em todas as falas, legendas inteiras e sem [tags], sem tela preta, áudio −16,3 a −17,0 dB, 36–40 s.
- Ressalva pequena: no ep86, nas falas finais do Liquidificador, as cabeças dos netos aparecem cortadas no canto de baixo. Quem fala aparece inteiro.

## Números (geladeira_velocity ~04:40, Metricool YTEV01)
- Inscritos 327 -> **333** (+6, o dia mais lento da semana).
- Férias 5 está com 6.019 em 34 h e segue subindo. O peru tem 5.426 em 40 h.
- Fecharam 48 h: Férias 4 com 1.956 (índice 1,09) e camiseta branca com 1.268 (0,65).
- Decisão em insights.md:
  - "coisa de vó" com tema Em alta às 21:00;
  - Férias 8 abre com um hábito de toda casa (o cochilo da vó);
  - a Mãe entra numa situação que todo mundo reconhece.
- Hipótese: o ep87 passa do índice 1,5 em 48 h. Se ficar abaixo de 1,0, o 21:00 continua fraco mesmo com "coisa de vó".

## Mercado
Nada novo de formato. As marcas testaram microdramas no Natal e o YouTube segue empurrando Shorts em série. Adotado: capítulo com gancho e personagem novo
numa situação reconhecível.

## Créditos ElevenLabs
Saldo não lido (o log não mostra). Hoje foram 3 episódios, ~1,1 mil caracteres. Os 5 re-renders não pagaram voz.

## Outros
- "Aplicar já" 1, 2, 4 e 6 marcados como aplicados em 31/12.
- Fila do Réveillon encerrada: metas na geladeira, fogos e abraço da meia-noite não serão usados (sazonal).
- 53 temas abertos.
- Playlists e painel: sem Chrome nesta rodada, continuam pendentes. Também não tive as ferramentas de dados do painel (export_dashboard).

## Precisa do dono:
Nada.

Fontes: [Tubefilter — conteúdo não autêntico (jul/2026)](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/) ·
[TechCrunch — AI slop (20/07/2026)](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/) ·
[Digiday — marcas e microdramas no Natal](https://digiday.com/marketing/future-of-marketing-briefing-brands-are-using-christmas-to-pilot-microdramas/) ·
[Tubefilter — séries de Shorts e microdramas](https://www.tubefilter.com/2026/09/24/made-on-youtube-shorts-series-microdramas/amp/)
