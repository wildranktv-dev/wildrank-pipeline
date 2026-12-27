# Quem Venceria? — produção — 27/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir.**
- Créditos da ElevenLabs: **saldo não lido** (o log do duel não mostra). As vozes dos 2 Shorts de hoje custaram cerca de 1,2 mil caracteres. O plano renova hoje, dia 27.
- Só para você saber (sem ação): o longo "Os 5 animais que fazem a onça-pintada fugir", que saiu ontem às 19:00, tem **7 views em 14 h** na planilha horária. O agente de Insights de hoje (17:17) lê impressões e CTR no Studio e sobe o teste das 3 miniaturas.

## Posts de ontem (passo 1a)
- 26/12 12:02, qv11 sucuri x jacaré: PUBLISHED.
- 26/12 18:02, qv12 orca x cachalote: PUBLISHED.
- 26/12 19:00, longo qvl01: PUBLISHED.
- Nenhum ERROR ou FAILED.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. A busca só traz o YPP de 01/02/2027 e a política de conteúdo não autêntico de jul/2026, que já estão registrados. Bate com o Revisor das 03:13.
- **Do nosso lado:**
  - Os 10 últimos títulos (qv11–qv20) têm estruturas diferentes, e nenhum usa a fórmula "A vs B: quem venceria?".
  - qv19 e qv20 seguem a regra SEM FÓRMULA (25/12 23:36): formato e papel do Zeca diferentes dos anteriores, sem lanche, sem aposta, pergunta na 1ª ou 2ª fala e resposta só no fim, última fala voltando à primeira. `duel_variety_check.py` deu OK nos dois.
  - Fala ao público só no qv20 (o Zeca pergunta "E você?" dentro da história). A anterior foi no qv16, então fica dentro de 1 em 3.
  - O qv20 traz a orientação de segurança do Butantan ("viu coral, se afasta"), sem ensinar a pegar nem a identificar para manusear. As duas corais foram desenhadas quase iguais de propósito, e a descrição diz isso.
  - Descrições com fontes e a linha das vozes de IA. Sem marcas nem pessoas reais.
  - Linha registrada em policy-watch.md. Nada para corrigir nos posts já agendados.

## Agendados (públicos, FILM_ANIMATION, não é para crianças)
| Episódio | Título | Horário | Duração | Formato / papel do Zeca / final |
|---|---|---|---|---|
| qv19 Peixe-limpador do tubarão | O peixinho de 10 cm que limpa tubarão e atende 2.300 peixes por dia | qua 30/12 12:02 | 47,7 s | Curiosidade de um bicho só (bodião-limpador). Zeca sem-aposta: chuta errado e depois traz o fato do Brasil; o Corujão se surpreende com o teste do espelho. Abre com susto (o tubarão-raposa abre a boca na frente do peixinho, com a pergunta grande). A resposta "ele é o médico do recife" só vem na penúltima fala. Loop: "Consulta marcada" → "Próximo paciente!" |
| qv20 Coral verdadeira ou falsa | Duas cobras-corais, e as duas juram que são a falsa. Qual é a venenosa? | qua 30/12 18:02 | 46,6 s | "Qual é o bicho?". Zeca escolhe-o-publico: chuta errado e pergunta a quem assiste. Abre com provocação (as duas dizem que são a falsa). Revelação na penúltima fala, junto com a regra de segurança. Loop: a verdadeira repete "Eu sou a falsa, pode pegar". |

- Os horários estão cobertos até 30/12 18:02, com um post por horário. Nada às 16:00 de quarta (é do longo). Nenhum post no mesmo minuto da Geladeira.
- Sem onça (o longo de quarta pode ter), sem par terrestre estrangeiro, sem pré-histórico. O qv19 é no mar com tubarão; o qv20 é um bicho brasileiro.
- Os dois vêm da fila "insights 26/12" do agente de Insights.
- **Desenhos novos** em `design_duel.py`, conferidos na folha sheet16: tubarão-raposa (variante do tubarão, com a cauda longa), bodião-limpador, garoupa (com a boca que abre para o limpador entrar) e as duas cobras-corais. A boca abre com a voz em todos.
- **Teste local antes da voz** (tempo estimado): achei e corrigi 3 problemas de quadro antes de pagar a voz (corais sobrepostas, cauda do tubarão cortada, um símbolo que a fonte não tinha).
- **QA do release** (grade, quadros inteiros e 6 quadros seguidos da coral falando):
  - O 1º quadro mostra o bicho em ação, com a pergunta grande.
  - As ações aparecem na tela: o limpador nas brânquias ("tic!"), entrando e saindo da boca da garoupa ("SAIU!"), a fila com senhas e o contador, o espelho, a placa "FALSA / VERDADEIRA", o "NÃO!" que congela o Zeca.
  - A boca abre e fecha. Textos em português e inteiros. Sem tela preta (blackdetect 0). Áudio a −16,2 dB e −16,5 dB.
  - Os números batem com as fontes, e a pergunta é respondida no fim nos dois.

## Fatos e fontes
- **qv19:**
  - Tubarões-raposa visitam estações de limpeza nas Filipinas (Oliver et al., PLoS ONE, 2011).
  - Os limpadores tiram parasitas do corpo e da boca de peixes grandes (UT Marine Science Institute).
  - Um bodião-limpador atende ~2.300 peixes por dia e come ~1.200 parasitas por dia (Grutter, MEPS, 1996).
  - Passou no teste do espelho (Kohda et al., PLOS Biology, 2019).
  - *Elacatinus figaro*: limpador que só existe no Brasil, vulnerável (Marine Biodiversity Records; IUCN via FishBase).
  - Cuidado de honestidade: o vídeo não diz que o limpador entra na boca do tubarão. A fonte fala de corpo e brânquias no tubarão, e de boca em peixes grandes, então a cena da boca é com a garoupa.
- **qv20:**
  - Não dá para diferenciar a olho nu; a falsa imita as cores (Butantan, via National Geographic Brasil, 2024).
  - Um rapaz foi picado num acampamento porque acharam que a coral era falsa; tomou soro e se recuperou. Picadas de coral são menos de 1% das notificadas no Brasil (J. Venom. Anim. Toxins incl. Trop. Dis., 2018).

## Números (hootzip_velocity.csv, manhã de 27/12)
| Episódio | Views | Tempo |
|---|---|---|
| qv12 orca x cachalote | **914** | 15 h (60/h, o começo mais rápido do canal) |
| qv11 sucuri x jacaré | 1.040 | 21 h |
| qv10 tamanduá x onça | 948 | 39 h (24 h: 843) |
| qv09 kodiak x tigre | 1.074 | 45 h (24 h: 1.026) |
| Longo qvl01 | 7 | 14 h |

- O teto continua: de 24 h para 48 h, os episódios crescem de +3% a +5%.
- **Decisão (insights.md):** o qv12 junta mar, orca e um número concreto no título, como o qv05 (o 2º melhor resultado em 24 h). O qv19 testa o número concreto no título com outro formato.
- Leitura em 01/01: views em 24 h e 48 h e "continuaram a ver" (meta ≥ 55%) do qv19 e do qv20, comparados com qv17/qv18 e qv09–qv16.

## Outras checagens
- recomendacoes.md: itens 2 (bicho no começo do título) e 4 (temas da Investigação) marcados "aplicado em 27/12".
  - "Formigas vs cobra" ficou parado de propósito. Os únicos registros de formiga-de-correição vencendo cobra são de cobras pequenas mortas (Caribbean J. Sci., 2024), um tema pesado para o público família. Fica para quando houver outro ângulo.
- topics-hootzip.md: qv19 e qv20 registrados em "Duelos (português)", com formato e papel do Zeca. Os 2 temas da fila foram marcados.
- ideias-publico.md: nenhuma ideia escolhida ainda.
- Playlist: os dois entram sozinhos em "Quem venceria? Duelos de animais" (prefixo `_qv` no playlists.json).
- Sem Chrome nesta rodada: o sino do Studio e o "Vídeo relacionado" não foram conferidos, e o painel (dashboard) não foi atualizado.
- Métricas:
  - 13 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 100;
  - entrada do dia no JOURNEY.md.
- Prompt x CLAUDE.md: sem diferença que mude o trabalho. O prompt já traz SEM FÓRMULA, 12:02/18:02 e 45–55 s. O CLAUDE.md acrescenta que não se agenda Short às 16:00 de quarta, e isso foi cumprido.
