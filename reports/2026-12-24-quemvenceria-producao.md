# Quem Venceria? — produção — 24/12/2026 (rodada das 09:34)

## Precisa do dono
- Nada para decidir. Aviso: o formato extra "Quem você escolheria?" (1 em 4) está atrasado. O último foi o qv08, e já são 6 duelos normais desde então. A próxima rodada faz o 28/12 12:02 nesse formato, e o 28/12 18:02 continua reservado para "Brasil contra o mundo".

## Posts de ontem (passo 1a)
- Os dois saíram, com status PUBLISHED: o qv05 às 12:00 e o qv06 às 20:15. O qv06 foi republicado pelo Supervisor depois do erro de cota por minuto. Está público no hootzip_velocity.csv, com 477 views em 13 h.
- Nenhum ERROR ou FAILED. Desde 24/12 os horários são 12:02 e 18:02, e de 24 a 26/12 já estão todos movidos.

## Checagem de conformidade
- Regras do YouTube, últimos 7 dias: nada novo. A busca só mostra a política de conteúdo não autêntico (jul/2026) e o YPP novo de 01/02/2027, que já estão registrados.
- Do nosso lado:
  - Os 10 últimos títulos (qv05–qv14) têm 10 estruturas diferentes. A fórmula exata "A vs B: quem venceria?" aparece só no qv07.
  - As aberturas alternam de tipo: o qv12 abre com fato estranho, o qv13 com susto e o qv14 com o final primeiro.
  - Os finais também mudam: veredito no qv12, reviravolta no qv13 e "nunca se encontram" no qv14.
  - Não há fala ao público nesses episódios (a última foi no qv08).
  - Os 1ºs comentários usam moldes novos.
  - As descrições têm fontes e a linha das vozes de IA, e não há marcas nem pessoas reais.
  - Linha registrada em policy-watch.md.
- Corrigido o pedido do Caça-falhas de 23/12 (falha 2). No close do Zeca, a placa "QUEM VENCERIA? / com Prof. Corujão e Zeca" saía cortada na borda. Agora o letreiro fica só na parte visível da placa e diminui para caber (`duel2d.py`). Os episódios novos também não usam mais o close extremo do Zeca. Vale para todos os próximos renders; os episódios já agendados não foram refeitos.

## Agendados (públicos, horário real)
| Episódio | Título | Horário | Duração | Abertura / final |
|---|---|---|---|---|
| qv13 Onça vs queixadas | Não é porco, é queixada. E o bando assusta até a onça | dom 27/12 12:02 | 53,0 s (fala 50,0 s) | Susto: a onça está bebendo água quando o bando sai do mato batendo os dentes ("TEC-TEC-TEC! Aqui ninguém anda sozinho!"). Final em reviravolta: a onça vai pescar e o bando come a fruta do lanche do Zeca. |
| qv14 Titanoboa vs sucuri (1º PRÉ-HISTÓRICO) | Titanoboa vs sucuri: 13 metros contra 9, separadas por 60 milhões de anos | dom 27/12 18:02 | 54,4 s (fala 51,4 s) | O final primeiro: "Relaxa, sucuri. Eu sou só um fóssil." Final: elas nunca se encontram, mais a comparação de tamanho, e a sucuri leva o lanche ("aposta em fóssil não vale"). |

- Os horários estão cobertos até 27/12 18:02, com um post por horário. Os rascunhos antigos em inglês não foram tocados.
- Nenhum par terrestre estrangeiro nos 2 episódios, como o Supervisor pediu em 23/12. Os dois têm bicho brasileiro. A onça aparece uma vez no dia (27/12), e o episódio anterior a ela, o qv12, não tem onça.
- Pré-histórico, regra de 23/12: este é o 1º. O próximo só pode sair a partir do qv21 e em outra semana-calendário. No qv14:
  - "extinta" e "estimativa" aparecem na fala, na tela e na descrição;
  - a Titanoboa aparece meio transparente, como algo de outro tempo;
  - a descrição avisa que a cor do desenho é imaginada;
  - não há veredito apresentado como fato.
- Desenhos novos em `design_duel.py`, conferidos na folha sheet12: a queixada (com a mancha branca no queixo, a crista de cerdas e os dentes batendo), o javali (aparece só como invasor) e a Titanoboa (corpo de boídeo em tom terra). Na checagem de boca aberta x fechada, todas as expressões abrem. O `lipsync_check.py` não acusou nada novo: só os itens antigos da Geladeira, que são objetos.
- QA: antes de pagar as vozes, testei aqui com uma linha do tempo falsa. Depois do render, conferi a grade e os quadros inteiros dos dois episódios.
  - O 1º quadro mostra os dois bichos já em ação, com "A vs B".
  - As ações aparecem na tela: o pulo da onça, a balança, o contador até 300, a onça pescando, a cobra enrolando a lancheira.
  - A boca abre e fecha em 6 quadros seguidos: queixada, Titanoboa e sucuri.
  - Textos em português e inteiros, sem tela preta, áudio a -16,3 e -15,9 dB.
  - O qv14 foi refeito reaproveitando o áudio, sem pagar voz de novo, porque no último quadro o Zeca saía cortado na borda e a lancheira ficava escondida.
  - Detalhe menor: no cartão PESO do qv14, o "kg" de "~1.135 kg" encosta na borda do cartão, mas fica dentro da tela.

## Fatos e fontes
- Queixada: adulto de 25 a 40 kg, bandos de 20 a 300, bate os dentes em conflito. A onça está entre os principais predadores; come frutas, sementes e castanhas de palmeira (Ultimate Ungulate).
- Em bando grande, a queixada já foi vista espantando onças com o barulho (Wikipedia, "White-lipped peccary").
- Javali: espécie exótica invasora no Brasil, com manejo autorizado (Ibama, IN 03/2013).
- Titanoboa: ~13 m e ~1.135 kg, ESTIMADOS a partir de vértebras; precisava de uma média anual de 30–34 °C. É uma cobra da família das boas (Head et al., Nature 457, 2009).
- Titanoboa: viveu na Colômbia (Cerrejón), há ~58–60 milhões de anos (Queen Mary University of London).
- Sucuri-verde: até ~9 m e 250 kg (Smithsonian's National Zoo).

## Números (hootzip_velocity.csv, 12:23 UTC)
- qv01 Onça vs jacaré: 1.161 views em 48 h.
- qv02 Urso-polar vs hipopótamo: 206 em 48 h.
- qv03 Onça vs sucuri: 1.118 em 48 h.
- qv04 Leão vs tigre: 285 em 24 h (464 em 39 h).
- qv05 Orca vs tubarão-branco: 1.175 em 24 h, ou 55 por hora, o melhor do canal.
- qv06 Hipopótamo vs rinoceronte: 477 em 13 h.
- Inscritos não foram lidos nesta rodada (o último número é 39, do Studio, em 23/12).

## Decisão (insights.md)
Na leitura de 48 h, os episódios com bicho brasileiro e com a orca no mar passam de 1 mil views, e os pares estrangeiros ficam em 200–460: o par de bichos pesa mais que a abertura. Mantidos o bicho brasileiro e o mar, e a abertura por bicho com tipos alternados. Na próxima rodada vem o formato extra, sem par estrangeiro. O qv14 será lido com 48 h, em 29/12, antes do 2º pré-histórico.

## Para a próxima rodada (25/12)
- O 1º horário livre é 28/12 12:02. Vai nele o formato extra "Quem você escolheria?", sem par terrestre estrangeiro e sem onça (a "Brasil contra o mundo" das 18:02 deve ter a onça). Por exemplo: "Humano vs animal: quem ganha no cabo de guerra?" ou "Humano vs onça: por que a onça quase nunca ataca gente?", que precisa de outro dia sem onça.
- 28/12 18:02: "Brasil contra o mundo" (5 rodadas, placar, fonte em cada rodada). Não repetir como rodada um duelo da mesma semana: onça x queixadas e Titanoboa x sucuri saíram em 27/12.

## Outras checagens
- recomendacoes.md: os itens 1 (susto em 1 de cada 2) e 2 (par estrangeiro no máximo 1 em 4) foram marcados como "aplicado em 24/12".
- topics-hootzip.md: qv13 e qv14 registrados em "Duelos (português)", e as filas marcadas.
- Playlist: o qv13 e o qv14 entram sozinhos em "Quem venceria? Duelos de animais" (`_qv`). "Duelos no mar" e a playlist da onça continuam esperando uma sessão com Chrome.
- Sem Chrome nesta rodada: o sino do Studio, a página do canal e o "Vídeo relacionado" não foram conferidos, e o painel (dashboard) não foi atualizado.
- Prompt x CLAUDE.md: não achei diferença nesta rodada (o prompt já foi atualizado em 24/12 00:50).
