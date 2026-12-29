# Quem Venceria? — produção — 29/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir hoje.**
- Créditos da ElevenLabs: **saldo não lido** (o log do duel não mostra). Hoje foram pagas as vozes de 2 Shorts (~1,2 mil caracteres).
- Para você saber (sem ação): o **"Brasil contra o mundo" (qv16)** teve o começo mais rápido do canal novo: **671 views em 10,6 h (63,5 por hora)**.
  O qv13 tinha 52,6 por hora. A leitura de 48 h e a pergunta "vira série semanal?" ficam com o Insights de amanhã (30/12), como decidido em 21/12.

## Posts de ontem e de hoje (passo 1a)
- 28/12 12:02, qv15 (acampar): PUBLISHED.
- 28/12 18:02, qv16 (Brasil x África): PUBLISHED.
  - O Supervisor disparou o `localize` à mão às 19:42 e o log mostrou pt-BR 200 e a playlist.
- Hoje (29/12) qv17 às 12:02 e qv18 às 18:02: PENDING, normal.
- Nenhum ERROR ou FAILED.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. Só reaparecem o YPP de 01/02/2027 e a política de conteúdo não autêntico, já registrados. Bate com o Revisor das 03:13.
- **Os 10 últimos títulos (qv15–qv24):**
  - nenhum usa a fórmula "A vs B: quem venceria?";
  - nenhuma estrutura se repete em sequência;
  - os novos não contam o resultado.
- **Revisor 29/12, item 4: cumprido.**
  - 01/01 sem "qual é o bicho?" (qv23 é curiosidade e qv24 é duelo).
  - Nenhum "aposta-perde" depois do qv22 (os papéis do Zeca são erra-o-corujao e sem-aposta).
- **qv23 e qv24:**
  - sem lanche e sem fala ao público (a última foi no qv20);
  - `duel_variety_check.py` OK nos dois;
  - descrições com fontes e a linha das vozes de IA;
  - os 1ºs comentários usam moldes diferentes do anterior.
- Linha registrada em policy-watch.md.

## Agendados (públicos, FILM_ANIMATION, não é para crianças)
| Episódio | Título | Horário | Duração | Formato, papel do Zeca e final |
|---|---|---|---|---|
| qv23 Gorila sem academia | Gorila de até 220 kg comendo folha o dia todo: de onde vem tanta força? (79 caracteres com " #shorts") | sex 01/01 12:02 (Metricool 492026430) | 53,9 s | Curiosidade de um bicho só. O Corujão diz que folha quase não tem proteína, e o **Zeca o corrige** com o número. Abre com provocação em ação: o gorila bate no peito ("BUM!") com a pergunta grande na tela. Resposta só no fim: a "fábrica" na barriga. Loop: "Academia? Eu tenho uma FÁBRICA aqui dentro." |
| qv24 Boto x piranhas | O boto-cor-de-rosa nadou direto pro cardume de piranhas (63 caracteres) | sex 01/01 18:02 (Metricool 492026477) | 51,6 s | Duelo de dois bichos brasileiros de rio. O Zeca chuta "pra atacar junto", sem aposta. Abre com susto: o cardume vira uma bola quando o bico do boto aparece. Reviravolta: o bando é escudo, a "fera" tem medo. Loop: "Todo mundo MAIS junto!" |

- **Horários cobertos até sex 01/01 18:02**, com um post por horário.
  - Nada no mesmo minuto da Geladeira (12:00/18:00/21:00, especial qui 31/12 16:00).
  - O próximo horário livre do QV é sáb 02/01 12:02.
- **Variedade:**
  - sem onça e sem pré-histórico;
  - o qv24 é bicho brasileiro; o gorila conta como estrangeiro (o último par estrangeiro foi há mais de 4 episódios);
  - formatos, papéis do Zeca, aberturas e finais são diferentes dos 2 episódios anteriores.
- **Desenhos novos:** piranha (vermelha e preta) e boto-cor-de-rosa, com o pescoço que dobra, em `design_duel.py`.
  - Conferidos na folha sheet18.
  - A boca abre com a voz: conferido em 6 quadros seguidos de uma fala do gorila e de uma do boto.
- **Teste local antes da voz:** linha do tempo estimada com o ritmo real do qv21 (12,2 caracteres por segundo).
  - Ajustes feitos antes de pagar voz: gorila maior, placas legíveis e o boto fora do chão do rio.
  - A duração estimada bateu com a real.
- **QA do release** (grade, quadros inteiros e 6 quadros seguidos):
  - O 1º quadro tem bicho em ação e a pergunta grande.
  - As ações aparecem na tela:
    - qv23: o gorila batendo no peito, comendo folha, a pilha de 20 kg, o raio X da barriga com as bactérias, o Zeca com o halter;
    - qv24: o cardume fechando, a piranha-preta quebrando uma semente, o boto dobrando o pescoço entre as raízes, a comparação 2 x 8.
  - Textos em português e inteiros. Sem tela preta. Áudio a −16,3 dB e −16,1 dB.
  - A pergunta é respondida no fim nos dois.
  - Nada gráfico: ninguém é comido na tela.

## Fatos e fontes
- **qv23:**
  - Macho adulto com média de ~136 kg, até ~227 kg; come ~20 kg (45 libras) por dia (Zoo Nacional Smithsonian).
  - Na época das folhas, ~30% da energia vem da proteína, em gorilas-da-montanha (Rothman et al., Biology Letters 2011).
  - Até ~57% da energia vem da fibra fermentada (estimativa; Popovich et al., J. Nutrition 1997, gorila-do-ocidente).
  - Observação: a página do Zoo Smithsonian escreve "45 pounds (32 kilograms)", o que não bate. Usei 45 libras ≈ 20 kg e deixei as libras no cartão e na descrição.
- **qv24:**
  - A piranha-preta morde com mais de 30 vezes o próprio peso (Grubich et al., Scientific Reports 2012).
  - O boto chega a ~2,4 m e ~200 kg, e o pescoço dobra até 90° (National Geographic).
  - O boto come 43+ espécies de peixe, com as piranhas entre as preferidas (Animal Diversity Web).
  - Quanto menor o grupo, mais rápida a respiração da piranha, e o bando serve de proteção (Queiroz e Magurran, Biology Letters 2005).

## Números (hootzip_velocity.csv, 04:41 de 29/12)
| Episódio | Views | Tempo | Leitura |
|---|---|---|---|
| qv16 Brasil x África | **671** | 10,6 h | 63,5 por hora, o melhor começo do canal novo |
| qv15 Acampar | 421 | 16,6 h | 25 por hora, começo lento |
| qv13 Onça x queixadas | 1.135 em 24 h | 40,5 h | no teto de sempre |
| qv14 Titanoboa | 89 | 34,6 h | parado (a pausa dos pré-históricos espera a sua resposta) |

- **Decisão (insights.md):** curiosidade com "por que" e duelo brasileiro, os dois com bicho em ação no 1º quadro.
- **Leitura em 03/01:** qv23 e qv24 comparados com qv13, qv16 e qv21/qv22.

## Outras checagens
- **recomendacoes.md:** item 3 (gorila) marcado "aplicado em 29/12".
- **topics-hootzip.md:** qv23 e qv24 registrados em "Duelos (português)" e o tema do gorila marcado.
- **ideias-publico.md:** nenhuma ideia escolhida.
- **Playlist:** qv23 e qv24 entram sozinhos em "Quem venceria? Duelos de animais" (prefixo `_qv` no `localize`).
- **Sem Chrome nesta rodada:** o sino do Studio não foi conferido e o painel (dashboard) não foi atualizado.
- **Métricas:**
  - 17 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 112;
  - entrada do dia no JOURNEY.md.
- **Prompt x CLAUDE.md:** o prompt não cita o item 4 do Revisor de 29/12 (formatos de 01/01). Segui o CLAUDE.md.
