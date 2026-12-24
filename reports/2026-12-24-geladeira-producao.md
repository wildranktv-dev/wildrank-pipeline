# Geladeira da Vó — produção diária de 24/12/2026 (episódios de 25/12, dia de Natal)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo a política de
  conteúdo não autêntico (jul/2026) e o YPP de 01/02/2027.
- O que nós fazemos: 3 títulos com estruturas novas (frase-fato; pergunta + fato com a etiqueta do arco; "Quando...") e nenhum
  conta o final. Finais diferentes (plano_falha, gancho, loop). **Regra nova do Revisor de hoje cumprida:** cada episódio abre com
  um par diferente (Tia + neto, neta + vó, vó + neto); o ep60–62 tinham aberto os três com neto + neta. Fala ao público só no ep65
  (a última foi o ep59). Linha das vozes de IA nas 3 descrições; 1ºs comentários com 3 moldes diferentes; sem marcas e sem pessoas
  reais (os nomes que a vó troca são inventados). `"detalhes"` nos 3 JSONs, sem repetição; variety_check OK nos 3 (1 aviso no ep63:
  3º episódio seguido na cozinha — os outros dois de hoje são na sala).

## Agendados (Metricool, 25/12, públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "Sobrou UM pedaço de pavê e todo mundo jura que tá cheio" (ep63-ultimo-pedaco-pave; cozinha; 43,8 s). Tia x neto;
  o neto finge que está cheio, todo mundo empurra o pavê pro outro, o Pavê implora ("é pavê ou pacomê?... e agora NINGUÉM come?!")
  e a Tia leva: "Ué. Você não tava CHEIO?". Final: plano_falha. Premissa com demanda do Insights de 23/12 ("o último pedaço").
- 18:00 — "Cadê as malas? A mãe vem buscar os netos hoje | Férias na Casa da Vó, parte 1" (ep64-ferias-parte1; sala + Pote na
  geladeira; 45,2 s). **Estreia do Arco 2.** A neta cobra as malas, a vó "guardou bem guardadinhas" e liga pra mãe: "até o Dia de
  REIS!"; os netos comemoram; o Pote: "A sobra da ceia só aguenta até TERÇA! E eles vão dormir ONDE?!". Cartão "AMANHÃ: O SOFÁ"
  (parte 2 = quem dorme no sofá). Entende-se sem ter visto a Ceia.
- 21:00 — "Quando a vó fala o nome da família inteira antes de acertar o seu" (ep65-nomes-da-familia; sala; 44,3 s). A vó chama o
  neto de "Carlos! Paulo! Roberto!... ESSE AÍ!", a neta se gaba de ser a preferida e vira "Fifi" (a cachorra); o Controle confessa
  que é "o negócio" há 20 anos; a neta pergunta a quem assiste; o neto fecha chamando a irmã de "ESSA AÍ" (loop).
- 16:00 fica para a coletânea da Ceia (tarefa própria). O QV usa 12:02/18:02, a 2 min dos nossos horários (regra de 24/12).

## QA
- 1º render dos 3 com planos ruins, corrigidos por re-render com reuse_audio (voz paga uma vez só):
  ep63 — 1º quadro escondia o pavê e o neto cobria a neta (3 re-renders até ficar certo);
  ep64 — o Pote não aparecia (personagem de geladeira numa cena da sala precisa de `"scene": "fridge"` no plano; anotado abaixo),
  a neta ficava atrás do neto, closes cortavam o rosto e o cartão saía cortado;
  ep65 — o Controle no sofá ficava escondido atrás da neta (foi para cima da TV), closes cortados.
- Conferido nos renders finais: quem fala aparece, legendas inteiras e sem [tags], sem tela preta (blackdetect 0), áudio -16,4 a
  -16,7 dB, todos ≤ 46 s; boca do Controle abre e fecha (6 quadros seguidos, 0,1 s).
- Aprendizado técnico: no render2d, só gente (vó, netos, Tia) corta sozinha para a própria cena; objeto em outra cena
  (`"fridge:mid_c"`) precisa de `"shot": {"scene": "fridge", ...}` em cada fala dele.

## Números (geladeira_velocity 04:30, geladeira_analytics, Metricool)
- Inscritos 158 -> **169** (+11 em 1 dia, Metricool YTEV01).
- Topo do índice 48 h: ventilador 10,4, novela 9,1, sacola 6,3 — todos situação universal (2 pessoas + 1 objeto, ou a casa inteira).
- Fundo: esconderijo ep55 0,64 (24 h, título contava o final), "senta aí" ep56 0,67 (24 h), pão de ontem 0,68, liquidificador 0,76.
- Pistas (sem 48 h, não julgado): Ceia 11 refeita 1.769 (índice 24 h 1,03), foto de Natal 1.468 em 15 h, Ceia 12 1.312 em 9 h,
  Vó Raiz x Moderna 1 1.079 em 6 h — os 3 de 23/12 começaram mais rápido que os de 22/12.
- % assistido e inscritos/1.000 views (API) não separam o terço de cima do de baixo nesta janela.
- `exp: dois-na-disputa`: +2 casos hoje (ep63, ep65). Continua aberto; ler ep58–62 em 48 h (25–26/12).

## Decisão
Dia de Natal = família em casa: três verdades de toda casa brasileira, com gente abrindo e par diferente em cada episódio; o
capítulo 1 do Arco 2 fecha a piada (a vó escondeu as malas) antes do gancho (comida e lugar para dormir). Itens "Aplicar já" de
23/12 marcados em recomendacoes.md.

## Mercado
Séries de Shorts/microdramas continuam o formato que o YouTube empurra; os microdramas de Natal desta semana giram em torno de
reencontro de família. Usado hoje: estreia de temporada que se entende sozinha nos 2 primeiros segundos.

## Outros
- Painel atualizado: studio.json/events.json reexportados e apontados (evento nº 81: início do Arco 2).
- Obs.: metrics/events.csv tem dois eventos com nº 80 (23/12 e 24/12, escritos por sessões diferentes); não mexi nas linhas
  antigas (histórico só cresce); o novo é o 81.
- Playlist "Férias na casa da vó": sem Chrome nesta rodada. Segue aprovada para a 1ª sessão com o Chrome do dono depois que o
  capítulo 1 sair (25/12 18:00).
- Sem Chrome: o sino do Studio não foi conferido.

## Para o dono
- Nada bloqueado.
