# Geladeira da Vó — produção diária de 22/12/2026 (episódios de 23/12)

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (busca de hoje; bate com o Revisor das 03:13). Seguem valendo as regras de
  01/02/2027 (YPP 8.000 h ou 20 mi de views de Shorts/90 d) e a política de conteúdo não autêntico (jul/2026).
- O que nós fazemos: os títulos de 21–22/12 alternavam só "Quando..." e "POV:" -> os 3 de amanhã têm 3 estruturas diferentes.
  Finais diferentes nos 3 (revelação, plano que falha, inversão de papéis). Fala ao público só em 1 dos 3 (o neto, dentro da
  história, sem "comenta 1"). Linha das vozes de IA nas 3 descrições. Sem marcas e sem pessoas reais. Nada a corrigir nos posts já agendados.
- **Divergência prompt x CLAUDE.md (vale o CLAUDE.md):** o prompt desta tarefa ainda diz que o Arco 2 é "A Geladeira Nova". Segui o
  CLAUDE.md: o Arco 2 é "Férias na casa da vó" (25/12–06/01), e a quarta 21:00 é "Vó Raiz x Vó Moderna". Li recomendacoes.md e os
  relatórios dos últimos 3 dias (o prompt não manda).

## Agendados (Metricool, 23/12, todos públicos, 2D v2, COMEDY, sem "feito para crianças")
- 12:00 — "\"Só uma fotinho!\": a foto de Natal da família na casa da vó" (ep58-foto-da-familia; sala; 45,9 s). Neta x neto pelo meio
  da foto, a vó cai na câmera da frente; 47 fotos e o dedão da vó bem no meio, na cara da neta. Final: plano_falha. `exp: dois-na-disputa` (4º caso).
- 18:00 — "Na véspera da ceia sempre aparece um peru a mais | A Ceia da Vó, parte 12" (ep57-ceia-parte12; geladeira; 42,4 s). Peru x
  "Peru da Tia" (desenho novo: maior, com etiqueta) pela prateleira; o Pavê sem leite; o Pote volta do armário e lê a etiqueta: é um
  FRANGÃO vestido de peru. Final: revelacao (+ confissão). Abre para a parte 13: o pavê sem leite e o Frangão na ceia.
- 21:00 — "Vó Raiz x Vó Moderna, parte 1: a ceia de Natal" (ep59-vo-raiz-moderna-1; cozinha; 42,8 s). Estreia da série semanal.
  Vó Raiz = a nossa Vó; **Vó Moderna = personagem nova** (cabelo lilás, óculos, moletom, celular na mão; voz "Jane"). Peru de
  aplicativo x peru no tempero desde sexta; o neto escolhe o da Vó Raiz, que no fim pede pra Moderna fotografar o peru dela e ensinar
  a mandar no grupo. Final: inversao_papeis. O neto pergunta a quem assiste "na sua casa, quem ganha?".
- Nenhum 3D a substituir (slots vazios).

## QA
- 1º render: 3 problemas, corrigidos e re-renderizados com reuse_audio (sem pagar voz de novo): no capítulo 12 o Pote ficava na frente
  dos perus e escondia quem falava (agora ele volta ao lugar); no ep58 o close final mostrava o neto em vez do Celular; no ep59 a Vó
  Moderna ficava atrás da mesa e pequena (agora na frente, mesmo tamanho da vó, os dois no 1º quadro).
- Conferido nos renders finais: quem fala aparece, legendas inteiras, sem quadro preto, áudio presente (-16 dB), boca abre e fecha
  (6 quadros seguidos da Vó Moderna), todos ≤ 46 s.

## Números (velocity às ~03:30 de 22/12, API e Metricool)
- Inscritos: 137 -> 149. API (35 episódios): 91,2 mil views, 175 inscritos = 1,92 por mil; engajadas/views ~0,48.
- Melhor: ventilador, 17.904 em 63 h (índice 48 h 10,4; 3,8 inscritos por mil). Por quê: dois netos em conflito por um objeto
  que toda casa tem, na sala, 12:00, título com momento concreto.
- Pior recente: pão de ontem (índice 24 h 0,72) e liquidificador (0,78): só objetos, sem duas pessoas em disputa.
- Sinal novo (sem veredito antes de 48 h): pisca-pisca (neto x neta) 2.293 em 15 h. Ceia parte 9: 1.895 em 24 h (melhor capítulo desde a parte 2).

## Decisão
`exp: dois-na-disputa` continua, com o 4º caso amanhã às 12:00; leitura das 48 h em 24/12. Capítulos com 3–4 vozes e abertura em disputa.

## Mercado
Objetos/alimentos falantes viraram trend genérica no Brasil (muitos vídeos avulsos feitos por IA, alguns espalhando dica de saúde
falsa). O que nos separa: elenco fixo, arcos, desenho próprio. Usado hoje: série com "Parte N" e duas versões opostas do mesmo papel.

## Outros
- Biblioteca de personagens atualizada: Vó Moderna é o nº 61 (desenho + voz). O Peru da Tia é uma variação do desenho do Peru (sem ficha nova).
- cast.json: vozes da Vó Moderna e do Peru da Tia gravadas.
- Painel (dashboard): os arquivos `studio`/`events` não foram reexportados nesta rodada (ficou para a próxima; o evento nº 74 já está em metrics/events.csv).

## Para o dono
- Nada bloqueado.
- Só uma confirmação, quando puder: a Vó Moderna (nº 61 na Biblioteca) ficou com cabelo lilás, moletom turquesa e o celular sempre
  na mão; voz "Jane". Se quiser outra cara ou outra voz, diga antes da parte 2 (30/12).
- Continua pendente (já pedido pelo Supervisor e pelo Revisor): aprovar a correção do prompt desta tarefa (Arco 2 = "Férias na casa da vó"), antes da rodada de 24/12.
