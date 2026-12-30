# Quem Venceria? — produção — 30/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir hoje.**
- **Créditos da ElevenLabs:** saldo não lido, porque o log do duel não mostra. Hoje foram pagas as vozes de 2 Shorts (~1,2 mil caracteres).

## Posts de ontem e de hoje (passo 1a)
- **29/12:** qv17 às 12:02 e qv18 às 18:02 estão PUBLISHED.
- **30/12:** qv19 às 12:02 e qv20 às 18:02 estão PENDING (normal). O longo qvl02 sai às 16:00, também PENDING.
- Nenhum ERROR nem FAILED no QV.
- **Na Geladeira, o post de 29/12 21:00 falhou** por cota diária de envios do Metricool no YouTube. A produção da Geladeira já reagendou para hoje 15:00.
  - O QV não foi afetado. Fica o alerta: essa cota existe, e num dia com muitos envios os posts dos dois canais disputam a mesma cota.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. Só reaparece o YPP de 01/02/2027, que já está registrado.
- **Os 10 últimos títulos (qv17–qv26):**
  - nenhum usa a fórmula "A vs B: quem venceria?";
  - nenhuma estrutura se repete em sequência;
  - nenhum conta o resultado.
- **Papéis do Zeca:**
  - qv25 é aposta-ganha e qv26 é sabe-o-fato;
  - o único aposta-perde recente é o qv22;
  - sem lanche e sem fala ao público (a última foi no qv20).
- **Corrigido antes de publicar:** tirei a tag "maior peixe do brasil" do qv26. Não há fonte de que o mero seja o maior, então a tag prometia algo que o vídeo não mostra.
- Linha registrada em policy-watch.md. Sino do Studio não conferido (sessão sem Chrome).
- **Prompt x CLAUDE.md:** o prompt ainda diz "pré-histórico no máximo 1 em 7". Segui a pausa até 11/01, que está no CLAUDE.md.

## Agendados (públicos, FILM_ANIMATION, não é para crianças, isAiGeneratedContent false)
| Episódio | Título | Horário | Duração | Formato, papel do Zeca e final |
|---|---|---|---|---|
| qv25 Sucuri x píton-reticulada | A sucuri chega a 227 kg e não é a mais comprida (55 caracteres com " #shorts", 47 sem) | sáb 02/01 12:02 (Metricool 494065927) | 53,7 s | Mito ou verdade. O Zeca aposta em "meio mito, meio verdade" e **acerta**; o Corujão dizia que "ciência não tem meio". Abre com provocação em ação: a píton se estica na fita métrica, com a pergunta grande na tela. Gag nova: a balança pede socorro. Final: veredito dividido e loop invertido ("encosta na BALANÇA"). |
| qv26 Mero | Mero: o peixe de até 360 kg que faz BUM no mar (54 caracteres com " #shorts", 46 sem) | sáb 02/01 18:02 (Metricool 494066313) | 52,8 s | Curiosidade de um bicho só. O Zeca **sabe o fato** e segura a resposta; o Corujão fica impaciente ("Tá, Zeca, mas e o BUM?"). Abre com som e ameaça na porta da toca, com os anéis de som na tela. Resposta só no fim: a bexiga natatória vira um tambor, e o som é um aviso. Loop: "sai da minha toca". |

- **Horários cobertos até sáb 02/01 18:02**, um post por horário. O próximo horário livre do QV é dom 03/01 12:02.
  - Nada no mesmo minuto da Geladeira: ela tem 12:00 em 02/01 (a estreia da Kiki), e o QV fica 2 minutos depois.
- **Aplicado de recomendacoes.md (marcado "aplicado em 30/12"):**
  - item 1, teste de título curto (`exp: titulo-curto`) nos dois episódios;
  - item 2, 1º tema "Em alta": a píton, usada sem citar a notícia;
  - item 3, o mero, da fila "Insights 29/12".
- **Variedade:**
  - sem onça e sem pré-histórico;
  - o qv26 é bicho do litoral do Brasil;
  - formatos, papéis do Zeca, aberturas e finais diferentes dos 2 anteriores;
  - `duel_variety_check.py` OK nos dois.
- **Desenhos novos em `design_duel.py`:**
  - píton-reticulada dourada (corpo da sucuri com outra paleta, mais fina e esticável para a fita);
  - mero (garoupa recolorida, com os anéis de som).
  - A boca abre com a voz nos dois desenhos e na sucuri, em todas as expressões usadas. Também conferi 6 quadros seguidos de uma fala real da píton.
- **Teste local antes de pagar voz:** linha do tempo estimada e render completo dos dois.
  - Ajustes feitos antes da voz: uma faixa de papel cobre a placa do estúdio por trás dos balões (as letras apareciam), etiquetas legíveis na fita, e mero e caranguejos maiores.
  - A duração estimada (52–53 s) bateu com a real.
- **QA do release** (grade, quadros inteiros, 1º quadro e boca):
  - O 1º quadro tem bicho em ação e a pergunta grande.
  - As ações aparecem na tela:
    - qv25: a fita métrica, a balança chegando a 227 kg, a píton passando dos 6 m, a tela dividida Ásia | Brasil;
    - qv26: os anéis do BUM, a régua de 2,5 m, o caranguejo engolido (nada gráfico), o raio X da bexiga natatória.
  - Textos em português e inteiros. Sem tela preta. Áudio a −16,4 dB e −15,9 dB.
  - A pergunta é respondida no fim nos dois.

## Fatos e fontes
- **qv25:**
  - a sucuri-verde é a cobra mais pesada; a mais pesada registrada tinha 227 kg;
  - a píton-reticulada é a mais comprida e passa dos 6,25 m com frequência; a sucuri raramente (Natural History Museum, Londres);
  - a sucuri tem olhos e narinas no alto da cabeça (Smithsonian's National Zoo);
  - a reticulada é do Sudeste Asiático (Animal Diversity Web), então as duas nunca se encontram.
- **qv26:**
  - o mero chega a ~2,5 m e ~363 kg, engole crustáceos inteiros e usa o som como aviso, que viaja longe (Florida Museum);
  - o som vem da bexiga natatória e dos músculos, com pico de ~60 Hz (Florida Atlantic University);
  - vive mais de 30 anos, em quase todo o litoral do Brasil (NOAA Fisheries).
  - Observação: não usei "pesca proibida no Brasil". Só achei a prorrogação de 2016, válida até 2023, e não confirmei se ainda vale.

## Números (hootzip_velocity.csv, 06:53 de 30/12)
| Episódio | Views | Tempo | Leitura |
|---|---|---|---|
| qv16 Brasil x África | 913 em 24 h | 978 aos 36,8 h | começo recorde, mas parou no teto de sempre |
| qv15 Acampar | 424 em 24 h | 527 aos 42,8 h | fraco |
| qv17 Orca (qual é o bicho?) | 569 | 18,8 h | 30 por hora, o melhor ritmo atual |
| qv18 Capivara (mito ou verdade) | 237 | 12,8 h | saiu às 18:02 e pegou a noite; só julgar com 48 h |

- **Decisão (insights.md):** o qv25 também é "mito ou verdade". Se o qv18 fechar 48 h abaixo de 600, o próximo "mito ou verdade" espera a leitura do qv25 (04/01).
- **Título curto:** qv25 e qv26 serão comparados com a mediana de qv15–qv24 em 48 h.

## Outras checagens
- **topics-hootzip.md:**
  - qv25 e qv26 em "Duelos (português)";
  - mero marcado na fila "Insights 29/12";
  - píton marcada como usada em "Em alta".
- **ideias-publico.md:** nenhuma ideia escolhida.
- **Playlist:** os dois entram sozinhos em "Quem venceria? Duelos de animais" (prefixo `_qv` no `localize`).
- **Métricas:**
  - 19 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 124;
  - entrada no JOURNEY.md.
- **Painel:** studio.json e events.json reexportados e enviados. Os datasets "Medições registradas" e "Mudanças nos canais" apontam para os arquivos novos.
