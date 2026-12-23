# Recomendações dos agentes de Insights (dono, 21/12/2026)

Regra em CLAUDE.md "AGENTES DE INSIGHTS DO CANAL". Cada agente reescreve a seção do seu canal todo dia (datada).
"Aplicar já": a produção do canal lê e aplica na próxima rodada e marca "aplicado em <data>".
"Para o dono decidir": só entra em produção depois do "sim" do dono (registrar a resposta aqui).

## Geladeira da Vó — leitura do Studio 22/12/2026, 17:05 (3ª leitura, agente de Insights)
Números (Studio, Shorts): 28 dias (24/11–21/12) = 112,3 mil views, 53,0 mil views ativas (47%), +192 inscritos, 627,2 h;
**"continuaram a ver" 60,0%** (meta 70%; ontem 59,9%). 7 dias (15–21/12) = 63,1 mil views, 31,0 mil ativas, +107 inscritos.
Total 153 inscritos. Feed de Shorts 95,8%, busca 2,8%. TV 47,9% do tempo (1,45 pessoa por tela), celular 42,3%. Brasil 89,6%.
**A regra dos 70% continua de pé**: só 3 episódios passaram de 70% no 1º segundo (sacola 80,4%, ventilador 76,3%, TV/novela
73,2%) e os 3 são os maiores do canal (10,6 a 17,9 mil). Os outros 36 lidos ficaram entre 37% e 68% e nenhum passou de 5,9 mil.
Hoje: pisca-pisca 58,1% (2,3 mil em 53 h, parou), Ceia 9 56,1% (2,0 mil), pão de ontem 47,7% (1,2 mil), Ceia 10 41,4% (487).
**ep55 (esconderijo, 22/12 12:00, neto x neta): 53,8% e 1,1 mil em 4 h 40, quase parado na última hora.** A previsão de
ontem (65% ou mais) está falhando. Veredito só com 48 h (24/12 12:00).

### Aplicar já (para a produção de 23/12 em diante; dentro das regras atuais)
1. **O 1º segundo precisa mostrar a situação absurda JÁ acontecendo, entendida sem som.** É o que os 3 episódios acima de 70%
   têm e os outros não: a TV ligada para ninguém, o ventilador travado com os dois netos girando, a sacola dentro da sacola.
   Ter "duas pessoas em cena" não basta (uva-passa 37,7%, ep55 53,8%, pisca-pisca 58,1%, todos com gente). No roteiro, escrever
   o 1º quadro como uma imagem ("o que se vê no 1º segundo") antes da 1ª fala, e conferir no QA olhando o 1º quadro SEM som:
   dá para entender a situação? Lembrar a TV: quase metade assiste na tela grande, em família. Marcar `exp: quadro-que-se-explica`.
   Padrão forte em 39 episódios, não prova. **Aplicado em 23/12** (ep60–62: campo "primeiro_quadro" + QA sem som).
2. **O título não conta o final.** O título do ep55 trocado em 21/12 ("... Só tinha um bilhete") entrega a reviravolta antes do
   vídeo. Os 3 maiores prometem a situação e deixam a piada para o vídeo ("Quando a vó procura uma sacola na sacola de sacolas").
   Título = a situação reconhecível + a pergunta; a reviravolta fica no vídeo. Vale também para quem trocar título depois
   (Caça-falhas: registrar o novo título em metrics/geladeira_title_aliases.txt). Hipótese, não prova. **Aplicado em 23/12** (ep60–62).
3. **Arco 2 com as palavras que o brasileiro procura.** Investigação de hoje, "férias na casa da vó": dormir na casa da vó
   (14 mi e 2,9 mi), comer na casa da vó (9,8 mi), "Avós são assim mesmo?" (14 mi), "Casa de vó" (46 mi), "Quando você vai passar
   as férias com sua vó" (2,2 mi). Os capítulos usam "casa da vó", "férias na casa da vó", "dormir na casa da vó" ou "comer na
   casa da vó" no começo do título OU na 1ª linha da descrição, variando a estrutura (regra TÍTULOS E FORMATO). Existe uma série
   pequena parecida ("Férias na casa do Silva", ep 3, 30 mil): não olhar nem copiar; o nosso diferencial é o elenco fixo e os
   objetos da casa que reagem. **Aplicado em 23/12** no gancho/cartão da Ceia parte 13 ("FÉRIAS NA CASA DA VÓ"); capítulos a partir de 25/12.
4. **Playlist "Férias na casa da vó"** (nome de busca) assim que o capítulo 1 sair (25/12), com a descrição "Todo dia às 18h um
   capítulo das férias dos netos na casa da vó: dormir na sala, almoço que não acaba..." e os capítulos em ordem. Precisa do
   Chrome do dono (a Geladeira não tem token de escrita): quem tiver o Chrome (produção, revisão semanal ou este agente, se o
   dono liberar escrita) cria; até lá, listar no relatório. **23/12: sem Chrome nesta rodada; listado no relatório.**
5. **O que o nosso público vê fora daqui** (o Studio mostrou pela 1ª vez): canais de historinha curta com emoção e suspense leve
   para jovens (Mundo da Kami, Rhyku, PinguimBR, Brasil Huss, Zeca Verso; ex.: "Você teria coragem de abrir esse livro?", "O aluno
   e o elevador"). 22,4% do público tem 13–17 anos. Uso: no Arco 2, o capítulo da noite ("barulhos na casa da vó") pode abrir com
   um susto engraçado que se resolve em riso; nada de terror. Só a premissa; nunca o episódio, os personagens ou o bordão deles. (Para o capítulo 3 do Arco 2, 27/12; registrado em 23/12.)
#### Pendentes de antes (continuam valendo)
- **Dono, 22/12 13:43 (regra do topo do CLAUDE.md):** pessoa (vó/neto/neta/Tia) nas 2 primeiras falas e no 1º quadro, de
  preferência duas em disputa; no máximo 4 vozes; capítulo de arco que funciona sozinho; nunca o mesmo detalhe de piada em dois
  episódios do mesmo dia (variety_check.py dá FAIL). Aplicado em 22/12 nos ep57–59 (produção de 22/12).
- Arco 2: cada capítulo abre com uma situação que todo mundo viveu na casa da vó (colchão na sala, almoço de domingo, "come mais
  um pouquinho").
- 1ª fala em ação ou disputa, nunca o personagem se apresentando (`exp: abertura-acao`) — aplicado em 22/12 (ep57–59).
- 1º quadro com dois personagens e o objeto da briga; o mesmo gesto de abertura no máximo 2 seguidos — aplicado em 22/12 (ep58, ep59).
- Mais sala e cozinha nos avulsos — aplicado em 22/12 (ep58 sala, ep59 cozinha).
- Reviravolta que se entende sem som e na 1ª vez (a fala final diz o que aconteceu e o quadro mostra).
- Teste `exp: disputa-as-21`: em 26/12 e 28/12 o avulso de netos em disputa vai às 21:00; continuam 3 por dia.
- Não usar a premissa novela/TV de novo por enquanto.
- Playlist "Coisas que só acontecem na casa da vó" (ventilador, sacola, sofá de plástico, controle, lata de biscoito, carregador)
  — ainda não feita (precisa do Chrome do dono).
- Títulos únicos, estrutura nunca repetida — aplicado em 22/12 (3 estruturas diferentes em 23/12).
- Gancho para o próximo capítulo nos capítulos do arco; fala ao público no máximo 1 em 3.
### Previsões registradas
- De ontem, ler com 48 h em 24/12: ep55 guarda-roupa 65% ou mais (hoje 53,8% com 4 h 40: a caminho de falhar); ep56 "senta aí"
  55–65%; ep54 Ceia 11 abaixo de 55%.
- Nova (item 1): dos episódios de 23/12, o que tiver a situação mais legível no 1º quadro sem som fica acima dos outros dois em
  "continuaram a ver". Minha aposta pelo roteiro: ep58 (a foto da família com o dedão da vó) acima do ep57 e do ep59. Ler em 25/12.
### Para o dono decidir
Nada novo hoje. Os pedidos de 21/12 (Arco 2 "Férias na casa da vó", vídeo longo de domingo, série "Vó Raiz x Vó Moderna")
já foram aprovados e estão em produção. Reforços de hoje na Investigação, sem mudar nada: "Se a sua VÓ disser NÃO… não é ela"
(animação de 11 min, 520 mil, 50x o normal do canal) e "5 regras para sobreviver à viagem de Natal" (25 min, 356 mil, 20x)
mostram que vídeo longo animado de família está crescendo; "Mãe Nutella x Mãe Raiz (Parte 3)" segue com 547 mil (45x).

## Quem Venceria? — leitura do Studio 22/12/2026, 17:20 (3ª leitura, agente de Insights)
Primeira leitura com episódios em português no ar (qv01 23 h, qv02 20 h, qv03 5 h; o qv04 sai às 18:00). Nenhum tem 48 h: são
pistas, não veredito. Canal: 29 inscritos; 28 dias (até 21/12) 27,4 mil views, +28 inscritos; 48 h 1.353 views.
| Episódio | Views | Continuaram a ver | Duração média | Ativas | Inscritos |
|---|---|---|---|---|---|
| qv01 Onça vs jacaré (Zeca abre, 66 s) | 1,0 mil | 36,9% | 0:22 (~33%) | 416 | +1 |
| qv02 Urso-polar vs hipopótamo (Zeca abre, 77 s) | 124 | **11,4%** | 0:56 (14 ativas) | 14 | 0 |
| qv03 Onça vs sucuri (a sucuri cai do galho, 62 s) | 132 em 5 h | **51,8%** | 0:36 (57%) | 59 | +1 |
O qv03 é o melhor "continuaram a ver" da história do canal (o recorde antigo era 25,7%). Público dos 28 dias ainda estrangeiro
(EUA 11,1%, Reino Unido 9,4%; Brasil fora dos 5 primeiros), 99,8% novos; o detalhe por país dos qv ainda não existe no Studio.
### Aplicar já (produção de 23/12 em diante)
1. **Abertura por bicho continua, agora com evidência.** qv03 (bicho abre) 51,8% x qv01 36,9% x qv02 11,4% (Zeca abre). Manter
   `exp: abertura-bicho` em todos os duelos e alternar os tipos. O susto/ataque surpresa no 1º quadro (qv03) foi o que mais segurou
   até agora: usar 1 em cada 3. Confirmar com 48 h em 24/12 (qv03/qv04) antes de virar regra. **Aplicado em 21–22/12** (qv03–qv10).
2. **Bicho brasileiro no 1º quadro e no título.** O par estrangeiro (urso-polar x hipopótamo) teve 88,6% de "ignoraram"; o par do
   Pantanal, 63,1%, e o 2º do Pantanal, 48,3%. Para pares sem bicho brasileiro (kodiak x tigre, orca x tubarão), o 1º quadro tem
   que ser a ação mais estranha/forte do vídeo, nunca os dois parados lado a lado. **Aplicado em 23/12** (qv12: a orca mede a cabeça do cachalote com fita no 1º quadro).
3. **Duelo curto a partir de 25/12** (`exp: duelo-curto`, ~100 palavras, 45–55 s): mantém. A duração média do qv03 (36 s, 57%)
   sugere que ~45–50 s é o tamanho que o público assiste inteiro. **Aplicado em 22/12** (qv09, qv10) **e 23/12** (qv11, qv12: ~105 palavras = 50–53 s).
4. **Fila nova com demanda (Investigação, 22/12; acrescentada em topics-hootzip.md marcada "insights")**, cada fato com fonte:
   - "Tigre, leão ou onça: qual é o mais perigoso?" (2,9 mi, 37x) → formato "Quem você escolheria?" com os três; dia sem outro episódio de onça.
   - Formigas x cobra ("Até as cobras têm medo de formiga", 1,6 mi, 18x) → formiga-de-correição/lava-pés vs cobra: o pequeno que vence o grande.
   - Bando de jacarés vs crocodilo ("20 jacarés contra um crocodilo", 1,6 mi, >100x) → só fatos de tamanho/força, sem violência gráfica.
   - "Por que a onça não ataca gente?" (497 mil, 20x) → gancho de mistério para um duelo humano x onça do formato extra.
   - Confirmado de novo para o longo de 26/12: "Apenas esse animal coloca a onça pra correr" (1,6 mi, 38x) e "O único animal que faz a onça
     fugir" (1,9 mi, 68x). O nosso título precisa ser diferente desses dois.
5. **Onça no máximo 1 por dia e nunca em 2 episódios seguidos** (continua). **Nunca onça vs pitbull/cachorro** (continua).
6. **Horários 12:00 e 18:00: não mexer.** O mapa de público on-line ainda é do público antigo; reler quando o Brasil aparecer entre os 5 países.
7. **Medir por "continuaram a ver" e visualizações ativas**, não pelo total. Meta do canal: ≥ 55% (o qv03 está a 3 pontos).
8. Playlists: "Quem venceria? Duelos de animais" (já em playlists.json, `_qv`); "Onça-pintada: quem vence a onça?" quando houver
   3 episódios públicos com onça (qv01, qv03 e o qv08 em 24/12): criar na rodada de 25/12.
#### Pendentes de antes (continuam valendo)
- Ganchos de mistério ("o único animal que..."), sempre com fonte; comparação com coisa do dia a dia brasileiro, com número real.
- O par de bichos nas primeiras palavras do título ou na 1ª linha da descrição. **Aplicado desde 21/12.**
- Fala ao público no máximo 1 em 3. **Aplicado** (qv01, qv05, qv08).
### Previsões registradas (ler com 48 h)
- 24/12: qv03 e qv04 acima de 45% de "continuaram a ver" e acima do qv01. Se o qv04 (leão x tigre, estrangeiro, bicho abre) ficar abaixo
  de 30%, o problema do qv02 é o par estrangeiro, e não só a abertura.
- 27/12: qv09/qv10 (duelo curto) com % assistido acima de 55%.
### Para o dono decidir
1. **(NOVO 22/12) Bichos pré-históricos de vez em quando (no máximo 1 em cada 7 episódios)?** Ex.: "O maior dinossauro carnívoro do
   Brasil venceria o T. rex?", "Titanoboa vs sucuri de hoje". Evidência (Investigação 22/12, canais brasileiros): Titanoboa na Amazônia
   1,4 mi; Livyatan 1,5 mi (23x); "Esse dinossauro brasileiro venceria o T.rex?" 11x; "Urso-polar contra os predadores da era do gelo"
   3,3 mi. Muda o formato (bicho que não existe mais, desenhos novos, ciência com mais incerteza), por isso fica para você.
### Aprovados pelo dono (21/12/2026)
- 17:31: episódio de teste "Brasil contra o mundo" em 28/12 18:00 (ler em 30/12 e só então perguntar se vira série semanal).
- 14:47: formato extra "Quem você escolheria?" em 1 de cada 4 (1º: qv08, 24/12) e vídeo longo semanal sábado 16:00 (26/12: "Os animais
  que fazem a onça fugir").
