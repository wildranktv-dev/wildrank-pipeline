# Quem Venceria? — produção — 25/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir.** Só um aviso, já resolvido: os dois renders saíram longos na 1ª vez (qv15 com 56,9 s, qv16 com 61,3 s). Consertei sem pagar voz de novo e os dois ficaram na faixa (54,9 s e 54,5 s). Detalhes em "O que deu errado e como foi corrigido".
- Créditos da ElevenLabs: **saldo não lido** (o log do duel não mostra). As vozes dos 2 Shorts de hoje custaram ~1,3 mil caracteres. Ontem havia ~55 mil livres até a renovação do dia 27.

## Posts de ontem (passo 1a)
- 24/12 12:02, qv07 leão x gorila: PUBLISHED (vk3LIikfjbI).
- 24/12 18:02, qv08 Guarda-costas do Pantanal: PUBLISHED (k3G21-o2DJA).
- Nenhum ERROR ou FAILED. O rascunho antigo em inglês (24/12 12:00) continua como rascunho, sem mexer.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. A busca só traz a política de conteúdo não autêntico (jul/2026) e o YPP de 01/02/2027, que já estão registrados. O Revisor das 03:13 viu o mesmo.
- **Do nosso lado:**
  - Os 10 últimos títulos (qv07–qv16) têm estruturas diferentes. A fórmula exata "A vs B: quem venceria?" aparece só no qv07.
  - Aberturas: qv14 o final primeiro, qv15 susto, qv16 provocação.
  - Finais: qv14 "nunca se encontram", qv15 reviravolta, qv16 desempate com o público.
  - Fala ao público só no qv16 (regra de no máximo 1 em 3 cumprida).
  - O título do qv16 conta o placar (2 x 2), e o vídeo entrega isso.
  - As descrições têm fontes e a linha das vozes de IA. O qv16 avisa que são comparações de números, não lutas.
  - Os 1ºs comentários usam moldes diferentes do qv14.
  - Sem marcas nem pessoas reais.
  - Linha registrada em policy-watch.md. Nada para corrigir nos posts já agendados.

## Agendados (públicos, horário real, FILM_ANIMATION, não é para crianças)
| Episódio | Título | Horário | Duração | Abertura / final |
|---|---|---|---|---|
| qv15 Aves do acampamento (formato extra "Quem você escolheria?") | Acampar na mata com uma harpia, uma ema ou uma seriema: qual você levava? | seg 28/12 12:02 | 54,9 s | Abertura de susto: a harpia desce na barraca do Zeca, de asas abertas. Final em reviravolta: ele escolhe a seriema contra cobra e ganha um despertador às 5 da manhã (o canto em dueto). |
| qv16 Brasil x África (1º "Brasil contra o mundo", `exp: brasil-x-mundo`) | Brasil x África em 5 rodadas de bichos. Deu empate, e o desempate é seu | seg 28/12 18:02 | 54,5 s | Abertura de provocação: a onça encosta o focinho no leão ("Rei da selva? Aqui é o BRASIL, leão."). A tela fica dividida (Pantanal x savana) com placar. Resultado: 2 x 2, com um empate. No fim, o Corujão pergunta contra qual continente o Brasil joga na próxima. |

- Os horários estão cobertos até 28/12 18:02, com um post por horário.
- A onça aparece só uma vez em 28/12, e não em 2 episódios seguidos (antes dela vêm o qv14 e o qv15, sem onça).
- Nenhum par terrestre estrangeiro e nenhum pré-histórico.
- Nenhuma rodada repete um duelo desta semana.
- **Desenhos novos** em `design_duel.py`, conferidos na folha sheet14: harpia, ema/avestruz (`ratite`), seriema e píton-africana (`python_af`). Na checagem de boca fechada x aberta, todas abrem em todas as expressões. O `lipsync_check.py` não acusou nada novo (só os objetos antigos da Geladeira).
- **QA** (grade do release + quadros inteiros):
  - O 1º quadro mostra os bichos em ação, com o título grande.
  - As ações aparecem na tela: o mergulho da harpia, a ema em zigue-zague, a seriema batendo no chão com uma nuvem de poeira (nada gráfico), o canto em dueto, a balança das cobras, o clã de hienas, a régua de altura.
  - A boca abre e fecha em 6 quadros seguidos (harpia e hiena).
  - Textos em português e inteiros. Sem tela preta (blackdetect 0). Áudio a −16,3 dB nos dois.
  - Os números batem com as fontes.

## O que deu errado e como foi corrigido
1. **Duração.**
   - O qv15 tinha 53,9 s de fala, mais 3 s de cartão final, e passou da faixa. Corrigi com `"end_at": 54,1`.
   - O qv16 tinha 58,3 s de fala: cinco rodadas com números são mais lentas que o duelo comum, mesmo com 104 palavras. Cortei do áudio já pago duas falas que não têm fato:
     - a sucuri: "Dois a zero. Pode anotar.";
     - o Zeca: "Juiz ladrão!", que ficou só como letreiro.
   - Depois disso, `end_at` 53,7. **Nenhuma voz foi paga de novo.** Lição para o próximo "Brasil contra o mundo": ~95 palavras, ou 4 rodadas.
2. **Esta sessão não consegue subir arquivos em release** (403). Por isso o áudio cortado ficou em `cartoon/duels/audio_cut/`. O `duel.yml` agora aceita `audio_from=repo:<caminho>`: só acrescenta essa opção e nunca paga voz.
3. **Bug antigo do `end_at` no `duel.yml`:** em episódio pt, o `mv` da faixa dublada rodava mesmo sem ela existir, e o run falhava. Corrigido. Foram 3 runs com falha antes da correção, sem efeito nenhum no canal.

## Fatos e fontes
- Harpia: garras traseiras de ~7,6 a 10 cm, comparadas às de um urso-pardo (Peregrine Fund).
- Ema: o macho tem de 1,34 a 1,70 m e 26 a 36 kg (Animal Diversity Web). Usa as asas como leme para desviar (Smithsonian's National Zoo).
- Seriema: mata e come cobra-coral e bate a presa no chão. O canto é alto e em dueto, de manhã (Peregrine Fund).
- Força da mordida para o tamanho (índice BFQ): onça 137, leão 112 (Wroe et al., Proc. R. Soc. B, 2005).
- Sucuri-verde: até ~9 m e 250 kg (Smithsonian). Píton-africana: 3 a 5 m e 44 a 55 kg em média (ADW).
- Jacaré-açu: machos muito velhos passam de 5 m (Wikipedia). Crocodilo-do-nilo: máximo registrado de 5 m (San Diego Zoo). Daí o empate.
- Hiena-malhada: clãs de 8 a 80 (San Diego Zoo). Ariranha: grupos de 2 a 20 (Wikipedia).
- Avestruz: perto de 2 m em média (Natural History Museum).

## Números (hootzip_velocity.csv, manhã de 25/12)
| Episódio | Views | Tempo | Por hora |
|---|---|---|---|
| qv08 Guarda-costas (formato extra) | 1.052 | 15 h | **69/h, o melhor começo do canal novo** |
| qv07 leão x gorila | 1.239 | 21 h | 59/h |
| qv06 hipopótamo x rinoceronte | 1.081 | 37 h | 29/h |
| qv05 orca x tubarão | 1.213 | 45 h | 27/h |
| qv01 onça x jacaré | 1.161 | 48 h | — |
| qv03 onça x sucuri | 1.118 | 48 h | — |
| qv04 leão x tigre | 530 | 48 h | — |
| qv02 urso-polar x hipopótamo | 206 | 48 h | — |

- Nenhum episódio ficou abaixo de 100 views em 48 h.
- Inscritos não lidos nesta rodada (o último é 42, do Studio, em 24/12).

## Decisão (insights.md)
O formato extra começa mais rápido que o duelo comum, e o par de bichos pesa mais que a abertura. A decisão:
- manter o formato extra em 1 de cada 4 (o próximo é o qv19 ou o qv20);
- tratar o "Brasil contra o mundo" como episódio único até a leitura de 30/12;
- não fazer gorila novo antes da leitura de 48 h do qv07 (26/12).

## Para a próxima rodada (26/12)
- O 1º horário livre é 29/12 12:02. Não pode ser pré-histórico (o qv14 é de 27/12; o próximo só a partir do qv21 e em outra semana).
- O formato extra também não: o qv15 acabou de sair.
- Boas opções na fila "Insights": "O que faz a orca desistir?" (mar, orca), "Formigas vs cobra" e "Ariranhas vs onça" (onça só se não houver outra no dia). O susto alterna: o qv15 abriu com susto e o qv16 com provocação, então o qv17 pode abrir com susto.

## Outras checagens
- recomendacoes.md: o item 1 (formato extra) foi marcado "aplicado em 25/12". O item 2 (aberturas) e o item 3 (sem gorila, sem par estrangeiro) receberam notas de cumprimento.
- topics-hootzip.md: qv15 e qv16 registrados em "Duelos (português)", e as filas marcadas (aves brasileiras; Brasil contra o mundo).
- Playlist: os dois entram sozinhos em "Quem venceria? Duelos de animais" (`_qv`). As playlists "Duelos no mar" e "Onça" continuam esperando uma sessão com o Chrome do dono.
- Sem Chrome nesta rodada: o sino do Studio, a página do canal e o "Vídeo relacionado" não foram conferidos. O painel (dashboard) não foi atualizado.
- Métricas: 8 linhas em video_snapshots, 1 em channel_snapshots, o evento 88 ("1º Brasil contra o mundo") e a entrada do dia no JOURNEY.md.
- Prompt x CLAUDE.md: sem diferença. O prompt já diz 12:02/18:02 e 45–55 s; o bloco do Revisor de 25/12, item 3, foi seguido.
