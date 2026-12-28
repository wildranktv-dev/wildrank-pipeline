# Quem Venceria? — vídeo longo semanal — 28/12/2026 (rodada das 10:13)

## Precisa do dono:
- **Nada para decidir hoje.** O especial de quarta está pronto, conferido e agendado.
- Créditos da ElevenLabs: **saldo não lido** (o log não mostra). Esta rodada pagou uma vez as vozes do especial: 105 falas, ~6,4 mil caracteres. Nenhuma voz foi paga duas vezes.
- Só para você saber, sem ação: o "Testar e comparar" das 3 miniaturas e o "Vídeo relacionado" dos Shorts novos ficam com o agente de Insights do QV na quarta 30/12, dia em que o vídeo sai (esta tarefa não tem o Chrome).

## O que saiu
| | |
|---|---|
| Episódio | qvl02-torneio-dos-bichos-brasileiros |
| Título | Torneio dos bichos brasileiros: 8 bichos, uma roleta de provas e um envelope lacrado (84 caracteres) |
| Quando | **quarta 30/12 às 16:00**, público, FILM_ANIMATION, não é para crianças, sem marcação de IA realista |
| Metricool | id 490014057, uuid 6804417434270516439. Miniatura = `_thumb_a` |
| Duração | **9:03**, com 8 capítulos e a minutagem na descrição |
| Release | `qvl02-torneio-dos-bichos-brasileiros`: `_pt.mp4`, `_grid.jpg`, `_thumb_a/b/c.jpg`, `_chapters.txt`, `_mix.wav`, `_timeline.json` |
| 1º comentário | "Se você montasse o próximo torneio: que prova colocaria na roleta, e qual bicho brasileiro você inscrevia? 🏆" |

**Horário livre:** conferi as duas marcas.
- Quem Venceria? na quarta 30/12: só os Shorts das 12:02 e 18:02.
- Geladeira: nada agendado na quarta 30/12 até agora (a produção dela publica 12:00/18:00/21:00).
- Às 16:00 não há outro post, e nenhum fica a menos de 2 minutos.

## A história (regras de 25/12 18:16 e "SEM FÓRMULA")
- **Gancho (0–15 s):**
  - a ema passa correndo pela arena ("FIUUU!");
  - o Zeca diz que já sabe quem vai ganhar e mostra o **envelope lacrado**: "um nome científico entrega o campeão";
  - a dica dele: "**o campeão não tem nenhuma unha**".
- **Regras do torneio:**
  - ninguém briga;
  - a prova de cada disputa sai numa **roleta**;
  - cada prova compara um número medido, com a fonte na tela, e o maior número passa.
  - O Corujão aposta na onça.
- **Reviravoltas:**
  1. A favorita cai nas quartas: a onça perde da sucuri na prova de tamanho.
  2. O Corujão cai na **pista falsa**: "sucuri não tem unha, então é ela!". Na semifinal, a sucuri perde do peixe-boi na prova de peso.
  3. A ema abre 1 x 0 na final, que é melhor de três. O peixe-boi empata no tamanho e vence na prova de espera (12 meses de gestação x ~6 semanas de choco).
- **Resposta só no fim:**
  - o envelope diz "PEIXE-BOI | inunguis";
  - *Trichechus inunguis* quer dizer "sem unhas" em latim, e ele é o único peixe-boi sem unha nas nadadeiras;
  - o Corujão é quem se surpreende (papel do Zeca: `sabe-o-fato`).
- **Fecho:**
  - cada bicho leva um recorde para casa;
  - um aviso de que o peixe-boi-da-amazônia está ameaçado;
  - a pergunta honesta ao público (que prova e que bicho no próximo torneio);
  - o loop: "Ninguém sabe o campeão antes do torneio, Zeca", a mesma frase do Corujão no começo.
- **Mais animação que os Shorts:**
  - 10 bichos falando, a arena com lagoa, a roleta girando, o troféu, a chave do torneio com quem sai riscado;
  - corrida, mergulho, a harpia pousando, a ariranha saltando.
- **Nada de Short:**
  - nenhuma cena, fala ou roteiro dos qv01–qv22;
  - fatos que já apareceram em Shorts (8% do peso do peixe-boi, ariranha) voltam com fonte e em cena nova.

## O que mudou no código
`cartoon/long2d.py` ganhou adereços que os próximos longos podem usar:
- a cena "arena" (Pantanal com lagoa);
- a faixa do torneio;
- o troféu;
- a roleta que gira e para na prova certa;
- o envelope que abre com um cartão;
- a chave do torneio;
- ovos.

Também corrigi o painel do estúdio, que cortava títulos de capítulo com mais de 16 letras. O roteiro é gerado por `cartoon/duels/build_qvl02.py`.

## Fatos e fontes (todos na descrição)
- **Ema** (Animal Diversity Web; National Geographic):
  - até 60 km/h e ~1,2 m de altura;
  - um ninho costuma ter de 13 a 30 ovos de várias fêmeas;
  - o macho choca por ~6 semanas e cuida dos filhotes.
- **Capivara** (San Diego Zoo; National Geographic Brasil): 35 a 65 kg, o maior roedor do mundo.
- **Harpia** (San Diego Zoo): garra traseira de 13 cm, fêmea de 6,3 a 9 kg, ninho a 27–43 m de altura.
- **Tamanduá-bandeira:** 27 a 45 kg (Smithsonian); um filhote por vez, nas costas de 6 a 9 meses (ADW).
- **Onça** (San Diego Zoo): corpo de 1,12 a 1,85 m e rabo de 0,45 a 0,75 m.
- **Sucuri-verde:**
  - "pode chegar a 9 m" e 250 kg, com olhos e narinas no alto da cabeça (Smithsonian, citado pelo nome na fala);
  - a cobra mais pesada do mundo, que fica semanas ou meses sem comer (National Geographic).
- **Ariranha** (National Geographic): até 1,8 m, 2,7 a 4 kg de comida por dia.
- **Peixe-boi-da-amazônia** (National Geographic Brasil):
  - ~420 kg e 2,75 m, come ~8% do peso por dia;
  - sem unhas, gestação de 12 meses;
  - o filhote mama por 2 anos, e as glândulas ficam nas axilas;
  - espécie vulnerável.
  - "Inunguis" = "sem unhas" (etimologia em latim).
- **Ressalvas honestas:**
  - os ~33 kg de comida por dia são uma conta (8% de ~420 kg), e o cartão diz isso;
  - a descrição explica que cada prova compara só aquele número, não quem ganharia uma briga.
- **Ficaram de fora** por falta de fonte boa:
  - fôlego do peixe-boi-da-amazônia (só há um recorde em cativeiro);
  - velocidade da capivara;
  - tamanho da garra do tamanduá.

## QA
- **Antes da voz:** quadros parados de todas as falas, com tempo estimado. Corrigi:
  - a faixa coberta pelo título da abertura;
  - a ema "correndo" para dentro da lagoa;
  - a harpia em cima do tamanduá;
  - os bichos pequenos demais nos habitats;
  - o filhote do tamanduá fora das costas da mãe;
  - os nomes de capítulo cortados no estúdio.
- **Depois do render:**
  - grade de 1 quadro a cada 10 s, sem tela preta e sem texto cortado;
  - tudo em português;
  - cartões com fonte e números iguais aos das fontes;
  - 6 quadros seguidos (0,1 s) de uma fala da ema e de uma do Corujão: o bico abre e fecha com a voz;
  - áudio a −16,4 dB de média (pico −1,1 dB);
  - duração 9:03, dentro da faixa de 8–12 min.
- **Ritmo:** 6 falas curtas saíram com ritmo fora do comum ("Ih... deu PESO", "Devagar... e grande"). São pausas dramáticas: nada a refazer.
- **Miniaturas** (Testar e comparar): as 3 têm a ema, o troféu e o fundo da arena, e mudam uma coisa de cada vez:
  - A: "QUEM LEVA O TROFÉU?" com a onça assustada;
  - B: igual, com a sucuri no lugar da onça;
  - C: igual à A, com o texto "8 BICHOS 1 TROFÉU".
  - Pupilas visíveis. O campeão não aparece em nenhuma, para não estragar a surpresa.

## Registros
- topics-hootzip.md: item marcado, com os detalhes que os Shorts da semana não devem repetir (roleta, envelope, inunguis, axilas, pai ema chocando), e a vaga de quarta 06/01 aberta.
- JOURNEY.md: linha de 28/12.
- metrics/events.csv: nº 108.
- Playlist: automática pelo `localize.py` (`_qvl`); o título do JSON é igual ao do Metricool, letra por letra.
