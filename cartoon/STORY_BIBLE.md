# Geladeira da Vó — bíblia da série (11/12/2026)

Por que existe: o dono viu que os episódios ficaram repetitivos (o final era sempre a mesma regra), que várias vozes
estavam sem graça (a do Ovo é a referência de energia) e que a série precisa parecer uma **novela**, com história e
caminhos diferentes. O YouTube não monetiza conteúdo "genérico, repetitivo ou feito por modelo, com pouca variação entre
vídeos" (política de conteúdo inautêntico, atualizada em 07/2025 e esclarecida em 07/2026). Esta bíblia vale para todo
episódio novo; `cartoon/variety_check.py` confere as regras antes de cada render.

## O diagnóstico (eps 4–22)
- 16 de 19 episódios seguiram o mesmo molde: crise → porta abre → a vó decide e vira a expectativa → fala final da
  estrela. "Eu sou feijão!" apareceu em ~10 episódios.
- Sem continuidade: cada episódio começa do zero; ninguém lembra do que aconteceu antes.
- Vozes: Limão lento e grave (velocidade 0,95), Panela/Margarina/Melancia com vozes "formal/neutra/séria"; nenhuma fala
  com direção de emoção.

## O universo: a casa da vó inteira (dono, 11/12/2026)
A série não fica só dentro da geladeira: é a casa da vó. A geladeira é a "casa" principal, mas as histórias andam por
outros núcleos, cada um com seu elenco (personagens fixos, voz fixa, mesmo traço):
- **Geladeira:** Pote (é feijão), Ovo, Limão, Tomate, Refri, Pudim, Manteiga, Panela.
- **Fruteira** (mesa da cozinha): Banana (se acha a preferida, dramática), Maçã (irônica), Abacaxi (velho ranzinza de
  bigode, "o coroa").
- **Outros núcleos a criar:** armário (biscoito escondido, pote de açúcar que é sal), pia (esponja velha, panela que
  ninguém lava), varal/quintal, sala (o controle remoto da vó, o sofá com capa de plástico), mesa da ceia, sacola da feira.
- **Pessoas aparecem (dono, 11/12/2026, depois do teste 3):** a vó (coque grisalho, óculos redondos, vestido florido,
  avental, colar de pérolas) e o neto (boné vermelho virado, camiseta listrada) são personagens desenhados, com rosto e
  fala. Novos personagens (humanos ou objetos) podem ser criados à vontade, sempre no mesmo traço.
- **Kiara, a "Kiki" (personalidade aprovada pelo dono em 29/12/2026 15:55; personagem RECORRENTE, não só das férias):** 16 anos,
  filha da Tia Fofoqueira, mora na rua de trás e vive na casa da vó. Visual: rabo de cavalo castanho com mecha rosa, moletom lilás,
  jeans claro, tênis branco, celular de capinha rosa na mão. **Ideia central:** vive como se a vida fosse um vídeo: narra o próprio
  dia para uma câmera imaginária ("gente, olha isso"), dá título a tudo e acha que todo problema se resolve com filtro, hashtag ou
  "perguntar pros seguidores". **O que só ela tem:** é a ÚNICA pessoa da casa que conversa com os objetos sem estranhar (acha que é
  efeito de aplicativo); a vó não ouve a geladeira, a Kiki bate papo com o Pote e pede opinião ao Ventilador. **Jeito:** inteligência
  torta (péssima no que é de escola, gênio no que ninguém pediu: sabe quantos segundos tem cada dancinha, conserta o celular da vó em
  dois toques, e para a vó é "a neta mais inteligente"); o cérebro pula de assunto e ela inventa palavras quando esquece a certa
  ("o ventilador de comida" = micro-ondas); cada aparição traz um plano novo e absurdo de ficar rica sem esforço que dá errado de um
  jeito diferente; solta filosofia das três da manhã sobre coisas bobas que deixa os objetos em crise existencial; leal e carinhosa
  com a vó, defende os objetos quando ninguém defende. **Tom:** o riso é com ela, nunca "burra" nem humilhada. **Regra do dono
  (29/12 15:02):** a personalidade é NOSSA; nunca usar as frases de exemplo que o dono deu ao pedir a personagem (porcentagem,
  "se fosse 50%", minhoca, perguntas de geografia que ele citou). No máximo 1 episódio com ela a cada 2–3 dias. **Dono, 29/12 16:34:** "pode usar a personagem nova nas
  histórias quando for necessário": entra em qualquer história (avulsos, arcos, especiais longos) quando servir à trama.
- Núcleos se cruzam: a fruta da fruteira vai parar na geladeira, o neto mexe em tudo, a vó decide o destino de todos.

## Como nasce uma boa história (aprendido com a referência, 11/12/2026)
- Comece de uma **verdade que todo brasileiro reconhece** na casa da vó (o controle embrulhado no plástico, o pote de
  sorvete com feijão, a fruta que só enfeita) e transforme essa verdade numa **personalidade** com um defeito humano
  (o chefão folgado, a diva, o puxa-saco).
- **Escada de piadas sobre o mesmo defeito** (3–5 degraus), cada uma um plano, até um momento de pânico/grito.
- **Virada que muda o sentido de tudo** e fecha com uma fala que soa verdadeira (ex.: "Porque ele sabe quem paga a
  pilha."). Nunca um trocadilho solto no fim.
- Fala brasileira natural, gíria leve, frases curtas.
- Erros já cometidos: premissa que é só o desejo de um personagem (a banana querendo ser escolhida) e final de
  trocadilho ("não sou telefone") — sem graça para o dono.

## Emoção e reviravolta (dono, 11/12/2026: mais gritos, decepção real e enfática)
- Todo episódio tem uma virada clara (a expectativa do personagem se quebra) e um momento de emoção forte: grito,
  decepção de verdade, choro exagerado, raiva cômica, risada de vitória antes da queda.
- Direção de voz com até 2 tags por fala ("shouts, offended", "crying, disappointed", "laughs, excited"); falas intensas
  usam a estabilidade criativa do Eleven v3 automaticamente (voices.py). No texto: CAIXA ALTA na palavra que explode,
  vogal esticada no grito ("FRUTAAA!"), "?!" na indignação.
- Escada emocional: começar alto (hook), uma piada de resposta, falsa vitória, e a queda no final. Nunca a mesma energia
  do começo ao fim.

## Linguagem visual (estilo A, aprovado pelo dono: traço desenhado à mão)
- Um plano por fala, corte a cada 2–3 s, ângulo diferente a cada corte (de baixo, de cima, inclinado, close, close
  extremo, plano de reação). Só quem fala e quem reage no quadro. Fundo limpo em papel creme com chão/mesa em perspectiva.
- A frase vira imagem: o que a fala diz acontece no quadro (mão do neto passando, todo mundo espremido, a lista na porta).
- Frase-tese no topo no começo e legendas pequenas coloridas. Efeitos desenhados: "!!", suor, lágrimas, fumaça de
  raiva, linhas de velocidade nos gritos, confete na falsa vitória.
- Renderizador: `cartoon/sketch2d.py` com "shots" no roteiro (ver cartoon/tests/teste3-fruteira.json).

## O que está funcionando no mercado (pesquisa 11/12/2026)
- Microdramas de comida/fruta falante em partes numeradas: mesmo elenco, cada personagem com voz própria, gancho no
  começo, virada no meio, **final em aberto** que faz pedir a próxima parte (o caso mais conhecido passou de 300 milhões
  de views somando 22 episódios). Nós pegamos a estrutura (série, partes, ganchos), não o conteúdo: nada de romance
  adulto/sensual, nada copiado.
- No Brasil, a "novela vertical" (episódios de 1–3 min, muitos ganchos, núcleo pequeno de personagens) virou aposta da
  Globo e do SBT: o público brasileiro é noveleiro e maratona partes.

## Como a série funciona agora
1. **Arcos (minitemporadas) de 4 a 7 partes** com começo, meio e fim. Título: o POV + " | <Arco>, parte N".
   Cada parte resolve um conflito pequeno (quem chega agora entende e se diverte) e abre uma pergunta nova.
2. **Capítulo diário**: todo dia o episódio das 18:00 é o capítulo do arco da vez (como a novela das sete); os de
   12:00 e 21:00 podem ser avulsos, mas carregam pelo menos uma subtrama ou callback (nunca 3 avulsos seguidos).
   Avulso que for muito bem pode virar arco se o número mandar.
3. **Personagens mudam e lembram**: o que aconteceu num episódio vale nos próximos (callbacks: o Refri guardado pro
   Natal desde o ep8, o pote da vizinha do ep21, o Limão coach do ep19, a fama do Tomate da Porta do ep18).
4. **Subtramas que atravessam arcos** (uma fala por episódio basta): o Ovo tem medo do escuro; o Pote e a identidade
   de feijão (o bordão vira momento raro e importante, não muleta); o Limão azedo por fora e mole por dentro; o Pudim
   diva com ciúme de quem chega; o Refri esperando o Natal.
5. **A vó é força da natureza, não juíza de todo final**: ela pode causar o problema, aparecer no meio, ou nem
   aparecer. Final com veredito da vó: no máximo 1 a cada 4 episódios.
6. **O assunto dos avulsos é um objeto** (dono aprovou em 16/12/2026): 12:00 e 21:00 giram em torno de um objeto ou
   alimento com um segredo ou um posto em disputa (TV, controle, lata, leite vazio). O neto e a neta aparecem como quem
   atrapalha o objeto, não como assunto do título: ep25, ep29 e ep35 fizeram 1.273 / 1.128 / 1.022 views em 24 h.
7. **Título e 1ª fala dos capítulos de arco** (dono aprovou em 16/12/2026, a partir da parte 6 da Ceia): começam por uma
   verdade que toda família reconhece ("na ceia todo mundo só pensa no pudim"); o nome do arco e a parte vêm só no fim do
   título. Rever com os números: se as partes 6 e 7 não passarem de ~1.200 views em 9 h (partes 3 e 4: ~1.030), a revisão
   diária propõe outra mudança.

## Finais (o campo "ending" do episódio) — nunca o mesmo tipo de um dos 2 episódios anteriores
- gancho — a história continua na próxima parte (o normal dentro de um arco)
- virada_interna — alguém dentro da cena causa a virada
- plano_falha — o plano de um personagem volta contra ele
- revelacao — vem à tona algo escondido (de preferência ligado a um episódio antigo)
- confissao — alguém confessa
- final_feliz — resolução carinhosa; a graça está na reação
- loop — a última fala reencontra a primeira (bom para o replay do Short)
- inversao_papeis — o perdedor vira vencedor, ou o folgado leva a dele
- veredito_vo — a vó entra e decide (desgastado: no máximo 1 em 4)
- bordao — "Eu sou feijão!" fecha (desgastado: no máximo 1 em 5; "Eu sou feijão" em qualquer fala: 1 em 5 episódios)

## Formatos para variar (além do POV clássico)
noticiário da geladeira (o Tomate apresenta), investigação (o Limão detetive), reality/votação da geladeira (quem
sai pra ceia), flashback ("ano passado, nessa mesma prateleira..."), sonho (cena de sonho), contagem regressiva (corrida
contra o tempo antes da porta abrir), episódio-carta (um personagem lê o bilhete que a vó deixou), visita (a geladeira
de outra vó). Lugares: geladeira, congelador, forno, bancada, fruteira, sacola da feira, mesa da ceia.

## Vozes e interpretação
- Referência: o Ovo (agitado, rápido, sempre com emoção). Todo personagem tem um tom padrão em `cartoon/cast.json`
  ("tone") e velocidade mínima ("speed_min"); a vó fala mais devagar, todos os outros ≥ 1,05.
- Toda fala do roteiro leva direção de atuação: `"tone": "excited" | "whispers" | "shouts" | "sarcastic" | "nervous"
  | "crying" | "laughs" | "gasps" | "sighs" | "mischievously" | "curious" | "dramatically" | "cheerfully"` (ou a tag
  no começo do texto, ex.: "[gasps] Sumiu o pudim!"). Tag não aparece na legenda.
- Variar a energia dentro do episódio: sussurro antes do susto, grito no clímax, risada na virada. Fala plana do começo
  ao fim é o que deixa a voz "sem graça".
- Panela, Margarina e Melancia ganham voz nova (perfil animado) na próxima aparição; a escolhida vira a voz fixa.

## Arco 1 — "A Ceia da Vó" (10 capítulos, um por dia às 18:00, de 15 a 24/12)
1. O aviso — a vó anuncia que a ceia é na casa dela e "vai precisar de espaço na geladeira". Pânico. Final: gancho —
   aparece um papel colado na porta, com nomes.
2. A lista — é a lista de quem sai da geladeira pra abrir espaço; todos tentam provar que são indispensáveis. Final:
   revelacao — o primeiro nome da lista é de quem menos se espera.
3. O amigo secreto — pra acalmar os ânimos, a geladeira faz amigo secreto; o Limão tira ele mesmo. Final: gancho —
   alguém tirou "o Peru"… que ainda nem chegou.
4. Chegou o Peru — personagem novo (modelo 3D novo): ocupa a prateleira inteira e se acha a estrela. Final:
   inversao_papeis.
5. Pudim vs. Peru — a diva da casa não aceita perder o posto de estrela da ceia. Final: plano_falha.
6. O Pavê — personagem novo (modelo 3D novo), cansado de ouvir "é pavê ou é pra comer?". Final: loop.
7. As luzes de Natal — a vó pendura pisca-pisca na cozinha e a luz da geladeira "pisca": o Ovo enfrenta o medo do
   escuro. Final: final_feliz.
8. Operação Refri — o Refri, guardado "pro Natal desde o ano passado" (ep8), monta um plano pra garantir que vai ser
   servido. Final: gancho.
9. A véspera — tudo dá errado: a geladeira lota, a porta não fecha, o pote da vizinha (ep21) volta na hora errada.
   Final: confissao.
10. A Ceia (24/12) — a porta abre de vez e a casa cheia aparece (só mãos, aventais e vozes, sem rostos de pessoas
    reais); cada um tem seu momento e as subtramas se resolvem. Final: final_feliz com a última piada de quem menos se
    espera (aqui o "Eu sou feijão!" pode voltar como recompensa).

## Arco 2 — "Férias na casa da vó" (13 capítulos, 18:00, de 25/12 a 06/01; aprovado pelo dono em 21/12/2026)
Depois da ceia, os netos ficam na casa da vó até o Dia de Reis. A casa inteira (sala, cozinha, quarto e geladeira) tem
de aguentar os dois. **Pergunta do arco:** a casa sobrevive às férias, e por que ela fica triste quando acabam?
- Todo capítulo abre com DOIS personagens já em disputa ou numa ordem, e o conflito gira em volta de UM objeto da casa.
- Lugares alternados: no máximo 2 capítulos seguidos no mesmo cenário; 1 em cada 3 passa pela geladeira (o elenco dela
  comenta e se mete). Cada capítulo se entende sozinho e abre uma pergunta para o próximo.
- Título: a verdade do capítulo + " | Férias na Casa da Vó, parte N" (regra TÍTULOS E FORMATO; estrutura nunca repetida).
- Sem piada sobre corpo ou peso, bronca só falada, ninguém bate em ninguém, sem marcas.
- Os 13 capítulos e finais estão em `topics-geladeira.md`; a produção pode ajustar piadas, não a ordem dos ganchos.

## Arco 3 — "A Geladeira Nova" (adiado para fevereiro/2027; era o Arco 2)
A vó ganha uma geladeira nova: quem vai de mudança e quem fica? Promessas de Ano Novo de cada um, a geladeira nova
cheia de frescura (cena nova), o Ovo descobre que a luz da nova é automática (fim do medo do escuro?), reencontro final.

## Fora dos arcos (avulsos possíveis)
os tópicos ainda abertos em `topics-geladeira.md` (gelo em greve, gelatina que treme, o neto que só olha, lista do
mercado, pote de requeijão que virou copo, sacola de sacolas, sonho do Ovo, geladeira da outra vó) entram nos
horários de 12:00 e 21:00, sempre com uma subtrama ou callback do arco em andamento.

## Ações que acontecem de verdade (dono, 16/12/2026)
- Escreva cenas com ação física, não só falas: alguém se esconde atrás de outro e fala de lá, segura a mão no escuro,
  é flagrado e solta, a vó aparece na porta e leva alguém, um ameaça o outro e a vítima se encolhe, alguém sai de cena.
- Toda fala que diz ou pede uma ação ganha `"acao"` (lista em SHOTS.md "Ações"); a referência de movimento é o Short da
  Rafaella Tuma (youtube.com/shorts/nAzhC3dWf84): movimento rápido e inclinado, amassado ao chegar, corpo com corpo.

## Falar com o público e ideias do público (dono, 21/12/2026)
- De vez em quando (no máximo 1 em cada 3 episódios) um personagem quebra a quarta parede: para, olha para a câmera e fala
  com quem assiste, no jeito dele (o Ovo nervoso pergunta "e aí, você contaria pra vó?"; o Limão resmunga "fala aí embaixo
  o que você ia fazer"). Faz parte da cena, não é anúncio. Nunca "comenta 1 se...".
- O personagem pode pedir ideias ("me conta que comida você quer ver aqui na geladeira"). A revisão semanal escolhe a ideia
  com mais curtidas que caiba nas regras da casa e ela vira episódio com crédito ("ideia de @fulano"); no máximo 1 em cada
  4–5 episódios; o resto continua sendo as nossas histórias e arcos. Registro em ideias-publico.md.
