# Quem Venceria? — produção — 26/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir.**
- Créditos da ElevenLabs: **saldo não lido** (o log do duel não mostra). As vozes dos 2 Shorts de hoje custaram cerca de 1,3 mil caracteres. O plano renova amanhã, dia 27.

## Posts de ontem (passo 1a)
- 25/12 12:02, qv09 kodiak x tigre: PUBLISHED (tjm4vrR1enw).
- 25/12 18:02, qv10 tamanduá x onça: PUBLISHED (52P4wTpN0Ac).
- Nenhum ERROR ou FAILED. O longo qvl01 continua como **rascunho** (decisão sua de 25/12 23:41); não mexi.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. A busca só traz o YPP de 01/02/2027 e a política de conteúdo não autêntico de jul/2026, que já estão registrados. Bate com o Revisor das 03:13.
- **Do nosso lado:**
  - Os 10 últimos títulos (qv09–qv18) têm estruturas diferentes, e nenhum usa a fórmula "A vs B: quem venceria?".
  - O qv17 e o qv18 seguem a sua regra SEM FÓRMULA de 25/12 23:36:
    - papel do Zeca diferente em cada um;
    - sem piada de lanche e sem aposta;
    - a pergunta aparece na 1ª ou 2ª fala e só se responde no fim;
    - a última fala volta à primeira.
    - `duel_variety_check.py` deu OK nos dois.
  - Os títulos só prometem o que o vídeo entrega: no qv17 o Corujão erra mesmo os palpites; no qv18 ele diz "mito" e erra.
  - O cronômetro acelerado do qv18 está avisado na tela ("tempo acelerado") e na descrição.
  - Nenhuma fala ao público (a última foi no qv16).
  - As descrições têm fontes e a linha das vozes de IA. Sem marcas nem pessoas reais.
  - Linha registrada em policy-watch.md. Nada para corrigir nos posts já agendados.

## Agendados (públicos, FILM_ANIMATION, não é para crianças)
| Episódio | Título | Horário | Duração | Formato / papel do Zeca / final |
|---|---|---|---|---|
| qv17 Quem faz a orca desistir? | Quem faz a orca largar a foca? Nem o Corujão acertou o bicho | ter 29/12 12:02 | 54,8 s | "Qual é o bicho?": o Zeca faz o quiz (sabe-o-fato). O Corujão erra 2 palpites (outro bando de orcas, o cachalote) até a pista "Megaptera = asa grande": a jubarte. Abre com susto (a orca sobe da água na frente da foca, com a pergunta grande na tela). Final: revelação + loop ("jantar SERVIDO" → "jantar CANCELADO"). |
| qv18 Capivara 5 minutos | A capivara aguenta 5 minutos sem respirar? O Corujão disse que era mito | ter 29/12 18:02 | 53,6 s | "Mito ou verdade": o Corujão diz mito e erra (erra-o-corujao). Abre com fato estranho em ação (a capivara entra no rio com um cronômetro gigante). Final: o cronômetro chega a 5:00, ela sobe, e o Zeca devolve o cronômetro ("segura você agora"). |

- Os horários estão cobertos até 29/12 18:02, com um post por horário. Nenhum fica no mesmo minuto de um post da Geladeira (12:00/18:00/21:00).
- Sem onça, sem par terrestre estrangeiro, sem pré-histórico.
- O qv17 cumpre a fila "O que faz a orca desistir?" (mar com a orca); o qv18 é um bicho brasileiro.
- **Desenhos novos** em `design_duel.py`, conferidos na folha sheet15: jubarte (com a nadadeira longa que levanta), foca-de-weddell e capivara (inclusive nadando, só com o alto da cabeça de fora). A boca abre nas 24 combinações de expressão.
- **QA** (grade do release, quadros inteiros e 6 quadros seguidos):
  - O 1º quadro mostra o bicho em ação, com a pergunta grande.
  - As ações aparecem na tela: a orca subindo, a jubarte erguendo a nadadeira com "SPLASH!", a capivara mergulhando, o cronômetro, as setas "tudo no alto".
  - A boca abre e fecha (jubarte e capivara).
  - Textos em português e inteiros. Sem tela preta (blackdetect 0). Áudio a −16,6 dB e −16,1 dB.
  - Os números batem com as fontes.

## O que deu errado e como foi corrigido
- **O qv17 saiu com 58,7 s no 1º render.** A fala ia até 55,7 s, mais o cartão final. Cortei do áudio já pago a fala do Corujão "Zeca, como você sabia?" (2,45 s) e pus `end_at` 54,0. O vídeo fecha na fala da orca, que é o loop. **Nenhuma voz foi paga de novo.** O áudio cortado ficou em `cartoon/duels/audio_cut/` (`audio_from=repo:`).
- Lição para o próximo quiz com 3 pistas: ~95 palavras.

## Fatos e fontes
- Jubarte: até ~18 m e ~40 t; Megaptera vem das nadadeiras peitorais longas (NOAA Fisheries).
- 115 registros de jubartes se aproximando de orcas que caçavam, de 1951 a 2012. Em ~89% deles, a presa era outra espécie (Pitman et al., Marine Mammal Science 33(1), 2017; National Geographic, 2016).
- Brasil: mais de 35 mil jubartes na estimativa de 2022, ~90% delas em Abrolhos (BA) (Instituto Baleia Jubarte, via Jornal Grande Bahia, nov/2026).
- Capivara (San Diego Zoo Wildlife Alliance):
  - fica até 5 minutos debaixo d'água para se esconder de predadores (o NHM de Londres diz o mesmo);
  - pesa de 27 a 79 kg;
  - as patas têm um pouco de membrana;
  - olhos, orelhas e narinas ficam no alto da cabeça;
  - é da família Caviidae, a mesma do porquinho-da-índia (fact sheet do zoo).

## Números (hootzip_velocity.csv, manhã de 26/12)
| Episódio | Views | Tempo |
|---|---|---|
| qv07 leão x gorila | 1.266 | 45 h (24 h: 1.243) |
| qv08 Guarda-costas | 1.151 | 39 h (24 h: 1.098) |
| qv09 kodiak x tigre | 1.026 | 21 h |
| qv10 tamanduá x onça | **316** | 15 h |

- O teto continua: de 24 h para 48 h, os episódios crescem só de 2% a 4%. Nenhum começou a ser recomendado depois do teste.
- O qv10 tem o começo mais lento desde o qv04. O Supervisor já pediu ao Caça-falhas de hoje que confira se ele tem alguma restrição.
- **Decisão (insights.md):** o qv17 e o qv18 são o 1º teste das regras SEM FÓRMULA. Leitura em 31/12, comparando com qv09–qv16:
  - se algum passa do teto de ~1,25 mil depois de 24 h;
  - "continuaram a ver" (meta ≥ 55%).

## Outras checagens
- recomendacoes.md: itens 1 (final que volta ao começo), 3 (ação no 1º quadro), 5 (bicho nas primeiras palavras do título) e 6 (orca) marcados "aplicado em 26/12".
- topics-hootzip.md: qv17 e qv18 registrados em "Duelos (português)", com formato e papel do Zeca. A fila "O que faz a orca desistir?" foi marcada.
- Playlist: os dois entram sozinhos em "Quem venceria? Duelos de animais" (prefixo `_qv` no playlists.json).
- Sem Chrome nesta rodada: o sino do Studio e o "Vídeo relacionado" não foram conferidos, e o painel (dashboard) não foi atualizado.
- Métricas:
  - 10 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 96 ("1ºs episódios SEM FÓRMULA");
  - entrada do dia no JOURNEY.md.
- Prompt x CLAUDE.md: sem diferença que mude o trabalho. O prompt já traz o bloco SEM FÓRMULA, os horários 12:02/18:02 e 45–55 s.
