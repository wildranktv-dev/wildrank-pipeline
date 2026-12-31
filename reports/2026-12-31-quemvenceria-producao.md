# Quem Venceria? — produção — 31/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir hoje.** (A decisão aberta do "Brasil contra o mundo" como série semanal continua no resumo, vinda do Insights de 30/12.)
- **Créditos da ElevenLabs:** saldo não lido (o log do duel não mostra). Hoje foram pagas as vozes de 2 Shorts (~1,2 mil caracteres).

## Posts de ontem e de hoje (passo 1a)
- **30/12:** qv19 (12:02), longo qvl02 (16:00) e qv20 (18:02): os três PUBLISHED.
- **31/12:** qv21 (12:02) e qv22 (18:02) PENDING, o normal antes da hora.
- Nenhum ERROR nem FAILED no QV. Na Geladeira, conferido às 09:40, tudo PENDING. O republicado de 30/12 21:00 está às 15:00 de hoje.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. Só reaparece o YPP de 2027, que já está registrado.
- **Os 10 últimos títulos (qv19–qv28):**
  - nenhum com a fórmula "A vs B: quem venceria?";
  - nenhuma estrutura repetida em sequência;
  - nenhum conta o resultado.
- **Papéis do Zeca (qv23–qv28):** erra-o-corujao, sem-aposta, aposta-ganha, sabe-o-fato, escolhe-o-publico, erra-o-corujao.
  - Nenhum aposta-perde desde o qv22.
  - Sem lanche.
  - Fala ao público só no qv27; a anterior foi no qv20.
- Linha registrada em policy-watch.md. Sino do Studio não conferido (sessão sem Chrome).
- **Prompt x CLAUDE.md:** o prompt ainda diz "pré-histórico no máximo 1 em 7". Segui a pausa até 11/01, que está no CLAUDE.md.

## Agendados (públicos, FILM_ANIMATION, não é para crianças, isAiGeneratedContent false)
| Episódio | Título | Horário | Duração | Formato, papel do Zeca e final |
|---|---|---|---|---|
| qv27 Peixe que o tubarão desiste | O tubarão faminto desiste desse peixe de 26 cm. Por quê? (64 caracteres com " #shorts") | dom 03/01 12:02 (Metricool 496090298) | 52,3 s | Duelo. O Zeca **escolhe-o-público**: vira para a câmera e pergunta "tamanho, pele ou outra coisa?". Abre com susto: o tubarão parte para cima do peixe chato na areia, com a pergunta grande. Gag nova: os dois olhos do mesmo lado e o "ECA!" do tubarão. Final: a arma secreta (líquido leitoso e amargo) e o loop do "petisco deitado na areia". |
| qv28 Onça-parda, uns 40 nomes | Suçuarana, puma ou leão-baio? É o mesmo gato, e ele não sabe rugir (74 caracteres com " #shorts") | dom 03/01 18:02 (Metricool 496090342) | 54,4 s | Curiosidade de um bicho só. **O Corujão erra**: jura que puma e suçuarana são bichos diferentes, e o Zeca corrige. Abre com fato estranho em ação: ela salta para o galho com os nomes em volta. Gag nova: o Corujão espera um rugido e sai um ronronar. Final: o mapa do Canadá à Argentina e o loop dos nomes. |

- **Horários cobertos até dom 03/01 18:02**, um post por horário. O próximo horário livre do QV é seg 04/01 12:02.
  - Seg 04/01 18:02 fica livre para o "Brasil contra o mundo", se você aprovar a série.
  - Nada no mesmo minuto da Geladeira.
- **Aplicado de recomendacoes.md (marcado "aplicado em 31/12"):**
  - item 1, título de "resposta única escondida": qv27, `exp: resposta-escondida`;
  - item 3, tema "Em alta": a onça-parda no qv28;
  - item 4, pergunta ao público com escolha real: qv27.
- **Item 2 (45–48 s) não foi cumprido.** Os roteiros tinham 98 e 101 palavras e saíram 52,3 s e 54,4 s contando o cartão final. Ainda estão dentro de 45–55 s, então não refiz a voz (regra de nunca pagar duas vezes). Os próximos ficam com ~90 palavras.
- **Variedade:**
  - sem pré-histórico e sem lanche;
  - a onça-parda conta como "onça" do dia, e o qv27 não tem onça;
  - formatos, papéis do Zeca, aberturas e finais diferentes dos 2 anteriores;
  - `duel_variety_check.py` OK nos dois.
- **Desenhos novos em `design_duel.py` (folha sheet19):**
  - linguado-de-moisés (oval chato, marmorizado, os dois olhos do mesmo lado e a nuvem leitosa `ooze`);
  - tubarão de recife (cinza, com ponta branca na nadadeira e mordida `gape`);
  - onça-parda (`coat="puma"`: lisa, ponta do rabo preta, focinho claro).
  - Conferi que a boca abre com a voz nos 3, em todas as expressões usadas, e em 6 quadros seguidos de uma fala do linguado.
- **Teste local antes da voz:** linha do tempo estimada e render completo dos dois.
  - Ajustes feitos antes de pagar voz: tubarão mais perto do peixe na mordida, peixe maior, nomes sem cortar na borda, balão na fala 2 do qv28 (cobria a placa) e o marcador de 5,5 m legível.
- **QA do release** (grade, quadros e áudio):
  - O 1º quadro tem bicho em ação e a pergunta grande.
  - As ações aparecem na tela:
    - qv27: a régua de 26 cm, a seta nos dois olhos, a mordida que para no ar, a nuvem branca, o tubarão sacudindo a cabeça e indo embora;
    - qv28: o salto para o galho, o ronronar ("prrr"), o salto de 5,5 m e o mapa que fica laranja do Canadá à Argentina.
  - Textos em português e inteiros. Sem tela preta. Áudio a −16,4 dB e −16,2 dB.
  - A pergunta é respondida no fim nos dois. Nada gráfico.

## Fatos e fontes
- **qv27:**
  - linguado-de-moisés (Pardachirus marmoratus): até 26 cm, com uma substância amarga que sai da base das nadadeiras (FishBase);
  - tubarões com fome param e sacodem a cabeça (Smithsonian Ocean; Clark e George 1979);
  - a pardaxina irrita as brânquias (Tachibana e Gruber, Toxicon 1988).
  - Não usei "único": outro linguado do mesmo gênero também tem essa defesa.
- **qv28:**
  - o mamífero com mais nomes, mais de 40 só em inglês (Guinness);
  - não ruge, ronrona; pula ~5,5 m do chão até a árvore;
  - tirando o ser humano, tem a maior área de um mamífero terrestre das Américas, do Canadá à Argentina (San Diego Zoo Wildlife Alliance).

## Números (hootzip_velocity.csv, 07:20 UTC)
| Episódio | Views | Leitura |
|---|---|---|
| qv17 orca | 841 aos 40 h | |
| qv18 capivara | 317 aos 34 h | vai fechar 48 h abaixo de 600, então o "mito ou verdade" segue esperando o qv25 |
| qv19 peixe-limpador | 923 aos 16 h | parou depois de 5 h |
| qv20 coral | 252 aos 10 h | saiu à noite |
| longo qvl02 | 20 aos 12 h | |

- **Decisão (insights.md):** ler qv27 e qv28 em 48 h (05/01), contra a mediana de qv15–qv26.

## Outras checagens
- **topics-hootzip.md:**
  - qv27 e qv28 em "Duelos (português)";
  - item marcado em "Insights 30/12";
  - onça-parda marcada como usada em "Em alta".
- **ideias-publico.md:** nenhuma ideia escolhida.
- **Playlist:** os dois entram sozinhos em "Quem venceria? Duelos de animais" (`localize`, prefixo `_qv`).
- **Métricas:**
  - 22 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 129;
  - entrada no JOURNEY.md.
- **Painel:** studio.json e events.json reexportados e enviados. Os datasets "Medições registradas" e "Mudanças nos canais" apontam para os arquivos novos.
