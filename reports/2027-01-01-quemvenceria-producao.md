# Quem Venceria? — produção — 01/01/2027 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir hoje.**
- **Créditos da ElevenLabs:** saldo não lido (o log do duel não mostra). Hoje foram pagas as vozes de 3 Shorts (~1,6 mil caracteres).

## Posts de ontem e de hoje (passo 1a)
- **31/12:** qv21 (12:02) e qv22 (18:02) PUBLISHED.
- **01/01:** qv23 (12:02) e qv24 (18:02) PENDING, o normal antes da hora.
- Nenhum ERROR nem FAILED no QV. Geladeira de 02 a 03/01 conferida: nenhum post no mesmo minuto dos nossos.
- **Vigia:** o run das 10:19 UTC está "in_progress"; o último `localize` terminou com sucesso às 12:52 UTC. Não disparei nada à mão.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. Só reaparecem a política de conteúdo não autêntico (jul/2026) e o YPP de 2027, já registrados.
- **Os 10 últimos títulos (qv22–qv31):**
  - nenhum com a fórmula "A vs B: quem venceria?";
  - nenhuma estrutura repetida em sequência;
  - nenhum conta o resultado (o qv30 sai sem placar, como pede a série).
- **Papéis do Zeca (qv26–qv31):** sabe-o-fato, escolhe-o-público, erra-o-corujão, sabe-o-fato, aposta-perde, aposta-ganha.
  - O aposta-perde do qv30 é o primeiro desde o qv22.
  - Sem lanche.
  - Fala ao público só no qv27.
- Linha registrada em policy-watch.md. Sino do Studio não conferido (sessão sem Chrome).
- **Prompt x CLAUDE.md:** nenhuma divergência hoje. O prompt já traz as decisões de 29 a 31/12.

## Agendados (públicos, FILM_ANIMATION, não é para crianças, isAiGeneratedContent false)
| Episódio | Título | Horário | Duração | Formato, papel do Zeca e final |
|---|---|---|---|---|
| qv29 Pássaro atrás da cachoeira | Esse pássaro mora ATRÁS de uma cachoeira (48 caracteres com " #shorts") | seg 04/01 12:02 (Metricool 497678292) | **44,3 s** | "Qual é o bicho?" com o pássaro em silhueta. **O Zeca sabe o fato**: dá as pistas, e o Corujão chuta martim-pescador e beija-flor. Abre com a silhueta furando a cortina de água e falando primeiro. Final: a revelação do andorinhão-das-cataratas, e o loop do "Licença, cachoeira!". |
| qv30 Brasil x Oceania | Brasil x Oceania com um tatu de garra gigante (53) | seg 04/01 18:02 (Metricool 497678743) | 51,7 s | **1º episódio da série semanal "Brasil contra o mundo".** Três rodadas: ovo (kiwi, ponto da Oceania), garra (tatu-canastra contra casuar, ponto do Brasil) e peixe de rio (pirarucu contra bacalhau-de-murray, ponto do Brasil). **O Zeca aposta na Oceania e perde.** Placar na tela, título sem placar. Final: 2 x 1 e o loop do ovo do kiwi. |
| qv31 Tamanduá, 1 minuto | O tamanduá só come 1 minuto em cada formigueiro (55) | ter 05/01 12:02 (Metricool 497678764) | 46,4 s | Duelo brasileiro: tamanduá-bandeira contra formigas. **O Zeca aposta que o formigueiro fica de pé e acerta**; o Corujão duvida. Abre com a formiga-chefe dando o alarme. Final: a despensa poupada e o loop do "Alerta no formigueiro". |

- **Horários cobertos até ter 05/01 12:02.** O próximo livre do QV é ter 05/01 18:02.
- **qv29 ficou 0,7 s abaixo da faixa de 45–55 s.** As vozes saíram mais rápidas que a estimativa. Pela regra de nunca pagar a voz duas vezes, não refiz; fica registrado.
  - Aprendizado: ~510 caracteres deram 44 s. Para 45–48 s, os próximos roteiros ficam em ~520–560 caracteres (~95 palavras).
  - Com isso, o item 8 do Insights (45–48 s) saiu cumprido no qv31 e abaixo da faixa no qv29.
- **Aplicado de recomendacoes.md (marcado "aplicado em 01/01"):**
  - item 1, título de uma imagem (`exp: titulo-imagem`): nos 3;
  - item 2, a 1ª fala é do bicho em ação: no qv31, e também no qv29 e no qv30;
  - item 3, duelo brasileiro com o Zeca que acerta: qv31;
  - item 6, tema "Em alta": andorinhão de Foz do Iguaçu (qv29) e kiwi (qv30). A premissa da Investigação, formiga que faz bicho grande mudar de plano, entrou no qv31.
- **Variedade:**
  - sem pré-histórico, sem onça e sem lanche;
  - formatos, papéis do Zeca, aberturas e finais diferentes dos 2 anteriores;
  - `duel_variety_check.py` OK nos três.
- **Desenhos novos em `design_duel.py` (folha sheet20):**
  - andorinhão (asas em foice, modo silhueta `sil`, gotas `wet`);
  - kiwi (com o ovo enorme `egg`);
  - casuar (capacete, pescoço azul e a garra `claw`);
  - tatu-canastra (garra gigante `claw`, cavando `dig`);
  - pirarucu (traseira vermelha, salto `jump`);
  - bacalhau-de-murray (a garoupa recolorida);
  - formiga (formiga-chefe com capacete de folha).
  - Conferi por pixel que a boca abre com a voz em todos, em todas as expressões.
- **Teste local antes da voz:** linha do tempo estimada e render completo dos três.
  - Ajustes feitos antes de pagar voz: o placar saiu de baixo da legenda, o kiwi entrou no quadro, os bichos ficaram maiores, a etiqueta do bacalhau não corta mais, o tamanduá entra de frente, e o cronômetro e o calendário não ficam mais cortados.
- **QA do release** (grade, quadros e áudio):
  - O 1º quadro tem bicho em ação e a pergunta grande nos três.
  - As ações aparecem na tela:
    - qv29: a silhueta atravessa a água, a régua de 18 cm, os ninhos atrás da queda, o marcador de 80 m, a revelação;
    - qv30: o ovo, a garra do casuar, a garra do tatu, o pirarucu saltando, o placar mudando;
    - qv31: a língua, as formigas no focinho, os "AI!", o cronômetro de 1 min, o calendário "AMANHÃ".
  - A boca mexe com a voz: 6 quadros seguidos do kiwi.
  - Textos em português e inteiros. Sem tela preta. Áudio entre −16,2 e −16,6 dB.
  - A pergunta é respondida no fim nos três. Nada gráfico.

## Fatos e fontes
- **qv29:**
  - nome "andorinhão-das-cataratas" e ~18 cm (ICMBio, guia de aves do Parque Nacional do Iguaçu);
  - ninho atrás das quedas, voo pela água, 50–100 g, quedas de ~80 m e 1º voo do filhote pela água (BBC Wildlife);
  - Birds of the World (Cornell Lab).
- **qv30:**
  - ovo do kiwi ~15% do peso da fêmea, não 20% como estava no "Em alta" (Smithsonian's National Zoo);
  - garras: tatu-canastra ~20 cm, casuar ~13 cm (National Geographic);
  - bacalhau-de-murray até 1,8 m e 113,5 kg (Australian Museum);
  - pirarucu com peso máximo publicado de 200 kg (FishBase).
  - Não usei a harpia na rodada das garras: as fontes divergem (10 ou 13 cm).
- **qv31:**
  - até 30 mil por dia, ~1 minuto por formigueiro, língua de ~60 cm e até 150 vezes por minuto (San Diego Zoo);
  - as formigas picam e ele nunca destrói o ninho (National Geographic);
  - ~140 insetos por visita (Smithsonian's National Zoo).

## Números (hootzip_velocity.csv)
| Episódio | Views | Leitura |
|---|---|---|
| qv19 peixe-limpador | 928 em 24 h, 1.047 agora | cresceu 13% depois de 24 h |
| qv20 coral | 310 em 24 h, 430 aos 40 h | ainda subindo, pela pesquisa |
| qv21 ariranha | 793 aos 21,5 h | |
| qv22 peixe-boi | 186 aos 15,6 h | saiu na noite da virada |

- **Decisão (insights.md):** o que cresce depois de 24 h tem busca própria. Por isso, nos 3 de hoje, título de uma imagem mais tema buscado.
- **Leituras marcadas:**
  - qv29 e qv30 na qua 06/01;
  - qv31 na qui 07/01;
  - o "Brasil contra o mundo" é lido pela coluna de 48 h (Revisor 01/01, item 4).

## Outras checagens
- **topics-hootzip.md:**
  - qv29–qv31 em "Duelos (português)";
  - série "Brasil contra o mundo" 04/01 marcada;
  - "Em alta" marcado como usado (andorinhão, kiwi, premissa da formiga).
- **ideias-publico.md:** nenhuma ideia escolhida para hoje. A do @0Pedr7 é a do dia 18/01.
- **Playlist:** os três entram sozinhos em "Quem venceria? Duelos de animais" (`localize`, prefixo `_qv`).
- **Métricas:**
  - 24 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 134;
  - entrada no JOURNEY.md.
- **Painel:** studio.json e events.json reexportados (96 medições, 140 eventos) e enviados. Os datasets "Medições registradas" e "Mudanças nos canais" apontam para os arquivos novos.
