# Geladeira da Vó — produção diária de 30/12/2026 (episódios de 31/12 e 01/01)

## Primeiro o mais importante: o post de 29/12 21:00 não subiu (corrigido)
- O "A vó guardou a semente de romã na carteira. Agora ninguém acha a carteira" (ep77) ficou com **ERROR** no Metricool: "Quota exceeded ...
  Video Uploads per day" (é a cota diária do projeto do Metricool no YouTube, não um limite do nosso canal). O horário de 29/12 21:00 ficou sem vídeo.
  O Supervisor (19:41) o viu ainda PENDING, que é o normal antes das 21:00.
- **Corrigido às 04:47:** o mesmo post (mesmo vídeo, título e texto) foi reagendado para **hoje, 30/12, às 15:00**. Nenhum post de nenhum dos dois canais
  está nesse minuto (QV 12:02, longo às 16:00, 18:02). A romã é tema da virada e não usa nenhum detalhe dos Shorts de hoje.
- Os outros posts de 27–29/12 dos dois canais saíram normalmente. **Para o Caça-falhas (15:23):** conferir se o das 15:00 saiu PUBLISHED. Se a cota
  do Metricool voltar a falhar, não insistir em loop: anotar e reagendar para o próximo minuto livre.
- Lição: o 21:00 não tem nenhum agente conferindo no mesmo dia (o Caça-falhas é às 15:23 e o Supervisor às 19:41). Quem confere é a produção das 04:37 do
  dia seguinte, o que eu fiz hoje. Fica registrado em events.csv (nº 123).

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (bate com o Revisor das 03:13). Sino do Studio não conferido (sem Chrome).
- O que nós fazemos: os 3 títulos com estruturas diferentes entre si e do anterior ("Quando a vó fica gripada..."), todos ≤ 100 caracteres com " #shorts"
  (89, 65, 80), nenhum conta o final, palavras buscadas ("virada", "12 uvas", "dia 1º"). Finais loop / plano_falha / inversao_papeis (nenhum igual aos
  2 anteriores: ep80 final_feliz, ep81 inversao_papeis vem 2 antes do ep85). Pares de abertura neta+vó, neto+neta, vó+neto. Nenhuma fala ao público.
  Linha das vozes de IA nas 3 descrições; 1ºs comentários com moldes diferentes; sem marcas nem pessoas reais.
- `"detalhes"` nos 3 JSONs, sem repetir o especial (relógio, hora certa, pilha, controle, celular adiantado, pudim mole, contagem feita pela vó, esmalte)
  nem os Shorts da semana. Sem contagem regressiva, sem fogos (Revisor 30/12, item 2).

## Agendados (Metricool, públicos, 2D v2, COMEDY, sem "feito para crianças")
- **31/12 18:00** — "Na virada, a vó jura que só tá descansando o olho | Férias na Casa da Vó, parte 7" (ep83-ferias-parte7; sala de noite + Ovo na
  geladeira; 41,3 s; id 493642499). A neta decreta "ninguém DORME antes da virada", a vó só está "descansando o olho", todos dormem. O Ovo ouve a
  rua gritando Feliz Ano Novo e acorda a casa tarde demais. A vó: "Eu não dormi. Tava descansando o olho." Final loop. Cartão "AMANHÃ: SILÊNCIO!"
  (parte 8). Aplica o "Aplicar já" nº 1 de 29/12 (abrir com o meme, com prazo).
- **31/12 21:00** — "As 12 uvas da virada viraram uma briga pelos meses do ano" (ep84-doze-uvas; cozinha; 40,0 s; id 493646243). 12 uvas para a
  família inteira; os netos dividem os meses, o neto deixa setembro para a neta e depois troca os outros 11 meses por setembro (aniversário da vó,
  tem bolo). Fica com a Uva-passa (ep66): "a uva do mês TREZE". Final plano_falha.
- **01/01 12:00** — "Quando é dia 1º e a vó acorda todo mundo: o que faz hoje, faz o ano todo" (ep85-dia-primeiro-faxina; sala; 47,2 s; id 493642534).
  É a **"coisa de vó" do dia** (decisão do dono de 29/12, item 2) no horário que mais rende. O neto quer "dormir o ano inteiro"; a neta vira a
  simpatia contra a vó ("a senhora vai TRABALHAR o ano inteiro"); a vó senta e os netos percebem que vão varrer o ano todo. Final inversao_papeis.
- Horários enchidos em ordem (Revisor 30/12, item 1). Fica para a produção de amanhã: **01/01 18:00 (Férias parte 8) e 21:00**.
- Nada no mesmo minuto de outro post (QV 31/12 e 01/01 às 12:02 e 18:02; especial 31/12 16:00).

## QA
- 1º render: (1) ep83: nas 3 falas do Ovo aparecia a sala, sem o Ovo (faltou `"scene": "fridge"` no plano); (2) ep84: netos longe um do outro no
  1º quadro e a Uva-passa pequena na última fala; depois, um quadro de cozinha vazia na entrada da vó.
- Correções re-renderizadas com reuse_audio=true (nenhuma voz paga de novo): ep83 1 vez, ep84 2 vezes.
- Conferido nos renders finais: quem fala aparece em todas as falas (o Ovo inteiro na geladeira), legendas inteiras e sem [tags], sem tela preta,
  áudio −16,5 a −16,6 dB, boca da vó abre e fecha em 6 quadros seguidos (ep83). O "apagar" deixa a sala escura só na fala em que a neta adormece.
- **ep85 tem 47,2 s**, acima dos 30–45 s (as vozes saíram lentas; o texto tem 399 caracteres). Está bem abaixo dos 60 s. Não refiz para não pagar
  voz duas vezes. Próximo roteiro com vó e neto: ~350 caracteres.
- Nenhum personagem novo (Ovo, Uva-passa e Almofada já tinham voz).

## Números (geladeira_velocity ~04:40, Metricool YTEV01)
- Inscritos 302 -> **327** (+25). Peru que volta 4.862 em 16,5 h. Férias 5 (garrafa) 3.566 em 10,7 h: o melhor começo de capítulo desde a parte 1.
  Áudio de 5 minutos 7.075 em 40,6 h (índice 4,75). Férias 4 1.912 (1,21). Camiseta branca 1.265 (0,76).
- `exp: disputa-as-21` FECHADO: a disputa de dois netos às 21:00 (0,76) não melhora o horário. O que decide continua sendo a "coisa de vó".

## Decisão (insights.md)
A "coisa de vó" de 01/01 vai às 12:00, que é o horário que estoura. O capítulo abre com o meme da vó que cochila e jura que não. O 21:00 é a simpatia
das 12 uvas com uma graça nova (os meses do ano).
**Em alta:** o 31/12 já tem um tema (ep81, a onda de calor, pedido do dono). Para 01/01 nenhum coube:
- o pavê repetiria o ep63 (último pedaço de pavê, 25/12);
- o bilhete do bolão repete a estrutura do ep77 (a vó esconde e esquece) e no dia 1º puxaria para o resultado da loteria;
- a tempestade do sol é para 02–03/01.

## Mercado
Nada novo: momentos reais de avós e listas genéricas de vídeos de IA. Adotado: verdades da virada que toda família vive, com gente no 1º quadro.

## Créditos ElevenLabs
Saldo não lido. Hoje: 3 episódios, ~1,17 mil caracteres. Os 3 re-renders não pagaram voz.

## Outros
- Fila do Réveillon que não sai até 01/01 (sazonal): metas na geladeira, fogos, abraço da meia-noite. A produção de amanhã pode usar um deles no
  01/01 21:00. 4 ideias novas na fila "Coisa de vó"; 55 temas abertos.
- Playlists e painel: sem Chrome e sem as ferramentas do painel nesta rodada; continuam pendentes como ontem.
- `geladeira-views` disparado à mão às 04:43 (o agendador do GitHub segue irregular); rodou e gravou.

## Precisa do dono:
Nada. A falha de 29/12 21:00 já está corrigida: o post foi reagendado para hoje às 15:00, e o Caça-falhas confere.
