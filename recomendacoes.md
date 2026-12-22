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
   Padrão forte em 39 episódios, não prova.
2. **O título não conta o final.** O título do ep55 trocado em 21/12 ("... Só tinha um bilhete") entrega a reviravolta antes do
   vídeo. Os 3 maiores prometem a situação e deixam a piada para o vídeo ("Quando a vó procura uma sacola na sacola de sacolas").
   Título = a situação reconhecível + a pergunta; a reviravolta fica no vídeo. Vale também para quem trocar título depois
   (Caça-falhas: registrar o novo título em metrics/geladeira_title_aliases.txt). Hipótese, não prova.
3. **Arco 2 com as palavras que o brasileiro procura.** Investigação de hoje, "férias na casa da vó": dormir na casa da vó
   (14 mi e 2,9 mi), comer na casa da vó (9,8 mi), "Avós são assim mesmo?" (14 mi), "Casa de vó" (46 mi), "Quando você vai passar
   as férias com sua vó" (2,2 mi). Os capítulos usam "casa da vó", "férias na casa da vó", "dormir na casa da vó" ou "comer na
   casa da vó" no começo do título OU na 1ª linha da descrição, variando a estrutura (regra TÍTULOS E FORMATO). Existe uma série
   pequena parecida ("Férias na casa do Silva", ep 3, 30 mil): não olhar nem copiar; o nosso diferencial é o elenco fixo e os
   objetos da casa que reagem.
4. **Playlist "Férias na casa da vó"** (nome de busca) assim que o capítulo 1 sair (25/12), com a descrição "Todo dia às 18h um
   capítulo das férias dos netos na casa da vó: dormir na sala, almoço que não acaba..." e os capítulos em ordem. Precisa do
   Chrome do dono (a Geladeira não tem token de escrita): quem tiver o Chrome (produção, revisão semanal ou este agente, se o
   dono liberar escrita) cria; até lá, listar no relatório.
5. **O que o nosso público vê fora daqui** (o Studio mostrou pela 1ª vez): canais de historinha curta com emoção e suspense leve
   para jovens (Mundo da Kami, Rhyku, PinguimBR, Brasil Huss, Zeca Verso; ex.: "Você teria coragem de abrir esse livro?", "O aluno
   e o elevador"). 22,4% do público tem 13–17 anos. Uso: no Arco 2, o capítulo da noite ("barulhos na casa da vó") pode abrir com
   um susto engraçado que se resolve em riso; nada de terror. Só a premissa; nunca o episódio, os personagens ou o bordão deles.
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

## Quem Venceria? — leitura do Studio 21/12/2026, 17:20 (2ª leitura, agente de Insights)
Ainda não há NENHUM episódio em português no ar (o qv01 estreia hoje às 18:00, o qv02 às 21:00). Base zero antes da estreia: 27
inscritos, 7 dias = 1,9 mil views e +2 inscritos, 28 dias = 26,6 mil; "continuaram a ver" 41,3% (Shorts, 28 dias); Brasil fora
dos 5 primeiros países (o 5º tem 4,2%). Nenhum Short nem vídeo longo público no canal às 17:20.
Os duelos em inglês servem só de alerta, não de base de comparação: "continuaram a ver" 25,7% (Gorila vs Grizzly), 21,8%
(Hipopótamo vs Crocodilo), 16,9% (Texugo vs Naja) e **8,6% (Urso-polar vs Hipopótamo)**.
**Correção:** o "recorde" Urso-polar vs Hipopótamo (558 views) teve só **53 visualizações ativas** e 34% assistido. Não prova que
"dois gigantes famosos" funciona. A escolha dos duelos passa a seguir o que o brasileiro procura.
### Aplicar já (para a produção de 22/12 em diante; aprovado também pelo dono em 21/12/2026 17:31)
1. **Trocar a abertura.** Os 18 roteiros de duelo que temos, inclusive o qv01 e o qv02, começam igual: Zeca grita
   "X contra Y!" e aposta o lanche (16 com essa fórmula exata, 2 só com a aposta). Além de parecer modelo (regra TÍTULOS E FORMATO), nenhum
   dos 4 que o Studio mediu passou de 26% de "continuaram a ver" (meta 55%). Não prova que a causa é a fala, mas é o que mais se
   repete. No qv03 em diante, marcar `exp: abertura-bicho`: **o 1º quadro já mostra um bicho fazendo algo com o outro, e a 1ª fala
   é de um BICHO, com até 8 palavras.** A aposta do Zeca vai para a 2ª ou 3ª fala e não precisa existir em todo episódio. Alternar:
   (a) ameaça ou susto entre os bichos; (b) o fato mais estranho, com número e fonte; (c) o final primeiro ("ele fugiu. Quer ver por quê?").
   **Aplicado em 21/12/2026** (produção 20:41): qv03 susto (a sucuri cai do galho), qv04 ameaça (o leão), qv05 o final primeiro (o tubarão foge). **Aplicado em 22/12/2026** (produção 09:34): qv06 fato estranho (a boca de 150°), qv07 provocação (o gorila batuca), qv08 o final primeiro (a sucuri aceita o emprego).
2. **Mais curto, mas só a partir de 25/12** (um teste de cada vez: antes, ler a abertura em 24/12): 45 a 55 s, até ~90 palavras. Até lá,
   60 a 70 s, como o qv01 (65,8 s; o qv02 tem 76,5 s). No canal antigo, o duelo de 55 s teve 63% assistido;
   os de 69 a 82 s, de 32% a 40%. São poucas views: é teste (`exp: duelo-curto`), não regra provada. **Aplicado em 22/12/2026** (pedido do dono na conversa, "seguir as recomendações"): qv09 e qv10, os dois de 25/12, com ~90 palavras; saíram com 42–43 s, abaixo dos 45 s (as vozes leem ~2,2 palavras/s). Próximos: ~100 palavras.
3. **Fila dos próximos duelos** (ordem em topics-hootzip.md, "Insights 21/12"). Onça no máximo 1 por dia, nunca em dois episódios
   seguidos. Primeiros: **Onça vs sucuri** (22/12 12:00) e **Leão vs tigre** (22/12 18:00). **Aplicado em 21/12/2026** (qv03, qv04; qv05 Orca vs tubarão-branco em 23/12 12:00).
4. **O par de bichos vem nas primeiras palavras do título ou na 1ª linha da descrição** ("onça vs sucuri"). É assim que se procura;
   "quem venceria" sozinho, na busca do YouTube, traz Goku, Saitama e memes. Continua valendo: título único, sem fórmula. **Aplicado em 21/12/2026** (qv03–qv05: o par na 1ª linha da descrição e nas tags).
5. **Não fazer onça vs pitbull ou vs cachorro**, mesmo com muita procura (4,4 mi): briga com cão doméstico é sofrimento animal para a
   regra da casa e risco com o YouTube. A mesma curiosidade cabe em onça vs javalis ou vs ariranhas.
6. **Fala do Zeca ao público**: o qv01 já usa. Próxima só a partir do qv04. **Aplicado em 21/12/2026**: qv03 e qv04 sem; qv05 tem (o Corujão faz o quiz).
7. **Horários: não mexer.** O mapa de "quando o público está on-line" ainda é do público estrangeiro (pico das 9 às 16 h de Brasília).
   Ficam 12:00 e 18:00; reler quando o Brasil for o 1º país.
8. **Medir por visualizações ativas e "continuaram a ver"**, não pelo total de views (o caso do urso-polar mostra por quê).
9. Playlist em português, já pedida pelo Caça-falhas: "Quem venceria? Duelos de animais"; e "Onça-pintada: quem vence a onça?" quando houver 3.
#### Pendentes de antes (continuam valendo)
- Ganchos de mistério ("o único animal que..."), sempre com fonte.
- Comparação com coisa do dia a dia brasileiro, com número real ("Qual mordida amassa o caldeirão da feijoada?" foi a 1,6 mi e a
  continuação, a 596 mil).
- Títulos variados — aplicado em 21/12 no qv01 e no qv02.
### Previsões registradas (ler com 48 h, em 23 e 24/12)
- qv01 e qv02 (abertura antiga): "continuaram a ver" abaixo de 40%. qv03 e qv04 (bicho abre): acima dos dois primeiros.
  Se não ficarem acima, a abertura não é o problema e o próximo teste é o 1º quadro (desenho).
### Para o dono decidir — APROVADO pelo dono em 21/12/2026 17:31 ("pode seguir com todas as recomendações")
Vale o episódio de teste de 28/12 às 18:00. Ler com 48 h (30/12) e só então perguntar ao dono se vira série semanal.
1. **Série semanal "Brasil contra o mundo"** (5 rodadas curtas de bichos brasileiros contra os de outro lugar: África, EUA, Ásia), no lugar
   de 1 dos 14 Shorts da semana, sem aumentar a quantidade. Evidência: "Animais do Brasil vs Estados Unidos" fez 1,6 mi (21x o normal do
   canal), "Brasil x Mundo" 532 mil (6x, canal de 29,6 mil inscritos), "Brasil vs África" 480 mil e 101 mil. Todos dos últimos 2 meses.
   Teste sugerido: 1 episódio, segunda 28/12 às 18:00.
### Já decididos pelo dono em 21/12/2026 14:47 (aprovados)
1. Formato extra "Quem você escolheria?" em 1 de cada 4 episódios. Reforço de hoje: "Escolha 10 animais" 8,1 mi; "Homem vs animal" 952 mil;
   "Animais x humano" 529 mil; "Quantos humanos no cabo de guerra" 151 mil em 1 dia.
2. Vídeo longo semanal (8–12 min), sábado 16:00; em 26/12 "Os animais que fazem a onça fugir". Reforço: "O Único Animal Que Faz a ONÇA
   Fugir" (9 min) tem 1,9 mi, 68x o normal, num canal de 9,9 mil inscritos. Não copiar o título.
