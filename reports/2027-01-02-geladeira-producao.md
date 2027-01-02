# Geladeira da Vó — produção diária de 02/01/2027 (episódios de 03/01 e 04/01)

## Primeiro o mais importante
- Nada crítico. Enchi os próximos 3 horários livres em ordem (CLAUDE.md, Revisor 02/01 item 1): **dom 03/01 21:00, seg 04/01 12:00 e seg 04/01 18:00**.
  Fica para a produção de amanhã: **ter 05/01 12:00, 18:00 (Férias parte 12, "a mala"; o cartão do ep94 promete "AMANHÃ: A MALA!") e 21:00**.
- Posts de ontem: 01/01 12:00 e 18:00 saíram PUBLISHED. O 21:00 ("Arroz queimado no dia 1º?") falhou por cota diária e já estava republicado pelo Supervisor
  para hoje 09:00 (PENDING, conferido às 04:40). Não mexi (regra do Revisor 02/01 item 2).
- Kiki: não usei hoje (pode entrar em 1 dos dois de 04/01, mas nenhuma das 3 histórias precisava dela; a estreia ainda não tem números). A próxima produção pode usá-la a partir de 05/01.
- Vigia conferido às 07:40 UTC: run 53267167103 in_progress. Nada disparado à mão.

## Conformidade (checagem diária)
- Regras do YouTube: nada novo nos últimos 7 dias (os resultados repetem a política de jul/2026 e o YPP de 01/02/2027). Sino do Studio não conferido (sem Chrome).
- O que fazemos: títulos com estruturas diferentes entre si e do anterior (74, 69 e 89 caracteres com " #shorts"); nenhum conta o final. Pares de abertura neto+vó,
  neta+neto, neto+vó (nenhum igual ao do episódio anterior). Finais confissao, plano_falha, inversao_papeis (nenhum igual aos 2 anteriores; sem veredito da vó nem bordão).
  Estrelas Pote, Pão, Ventilador. Sem fala ao público. Linha das vozes de IA nas 3 descrições; 1ºs comentários com moldes diferentes; sem marcas nem pessoas reais
  (carnê do IPTU sem valor, governo ou político). Linha em policy-watch.md.

## Agendados (Metricool, públicos, 2D v2, COMEDY, sem "feito para crianças")
- **03/01 21:00** — "A vó embrulhou o carnê do IPTU no alumínio e guardou no congelador" (ep92-carne-no-congelador; cozinha; 37,4 s; id 499048876). Em alta de 01/01
  ("imposto", carnês de janeiro) + "coisa de vó". Abre com o neto achando o "bife" no congelador e a vó tomando o pacote. O Pote de sorvete (que é feijão) acha enfim
  "alguém igual a ele". No outro pacote de alumínio está o Controle: a vó confessa, "longe da TV, a conta de luz baixa".
- **04/01 12:00** — "Um pão fresquinho, dois netos e uma gaveta de pão velho da vó" (ep93-gaveta-de-pao-velho; cozinha; 41,0 s; id 499046584). "Coisa de vó" do dia.
  Neta e neto disputam o único pão fresco; o Pão de ontem lembra que já foi rabanada (ep50); os netos misturam o fresco no meio dos velhos para protegê-lo e a vó leva
  tudo pra farinha (plano_falha).
- **04/01 18:00** — "O ventilador e o celular da vó entraram em greve | Férias na Casa da Vó, parte 11" (ep94-ferias-parte11; sala; 39,6 s; id 499046627). O neto quer
  o ventilador só pra ele; o Ventilador e o Celular (sem tomada desde a trovoada, ep89) pedem férias das férias; a vó aceita a greve e põe o neto para abanar o ventilador.
  Cartão "AMANHÃ: A MALA!".
- Nenhum no mesmo minuto de outro post (QV 03/01 e 04/01 às 12:02 e 18:02).

## QA
- 1º render: no ep92 o Controle aparecia pequeno atrás da cabeça do neto na fala dele; no ep93 a 2ª linha da tese ("NA CASA DA VÓ NÃO SE JOGA FORA") saía cortada e
  o Pão ficava pequeno na última fala; no ep94 os planos "close" do Ventilador saíam abertos. Corrigi com close + zoom (o ep81 já usava zoom 0,45 no Ventilador) e tese
  mais curta ("PÃO VELHO / NÃO VAI PRO LIXO"). 2 rodadas de re-render com reuse_audio=true (nenhuma voz paga de novo). Conferi nas grades finais e num quadro da fala do Controle.
- Finais: quem fala aparece em todas as falas, legendas inteiras e sem [tags], sem tela preta, áudio −16,0 a −16,7 dB, 37–41 s.

## Números (geladeira_velocity ~07:30 UTC, Metricool YTEV01)
- Inscritos 338 -> **343** (+5).
- Fecharam 24 h: gripada/ventilador 1.752 (índice 1,27, parado), Vó Raiz x Vó Moderna 2 2.291 (1,41), Férias 7 1.779 (1,01), 12 uvas 1.267 (0,72).
  Férias 8 (abre com dois netos e uma ameaça) já tem 1.815 em 10 h: melhor começo desde a Férias 5.
- Decisão em insights.md: continua a 1ª fala com alguém pegando/disputando um objeto, situação do ano inteiro, 35–42 s. Hipóteses para 48 h: ep92 passa do índice 1,0;
  ep93 fica acima de 60% de "continuaram a ver".

## Mercado
A onda de objetos e alimentos falantes feitos por IA continua, e a imprensa e checadores criticam os que dão "dicas" falsas e as novelas de frutas com violência.
Adotado: objeto falante como reação dentro de uma situação de família; a lógica da vó é a piada, nunca conselho. Evitado: dica de casa, saúde ou alimento dita como fato.

## Créditos ElevenLabs
Saldo não lido (o log não mostra). 3 episódios, ~1,1 mil caracteres; os re-renders não pagaram voz. Vozes iguais às do cast.json (Pote, Controle, Pão "BR Alan Weslley",
Ventilador "BR Dantas", Celular "BR Bunty"): nada novo a gravar.

## Outros
- "Aplicar já" 1, 2 e 3 de recomendacoes.md (Geladeira) marcados como aplicados em 02/01.
- 3 ideias novas na fila "Coisa de vó" (sacola dobrada em triângulo, vidro de conserva que vira copo, plástico no controle novo); 7 abertas nessa fila e mais de 9 temas no total.
- Playlists e painel: sem Chrome e sem as ferramentas de dados do painel nesta rodada; continuam pendentes.

## Precisa do dono:
Nada novo. (A pergunta do horário das 21:00, que falhou por cota diária em 3 das últimas 4 noites, está no relatório do Revisor de 02/01. O ep92 vai ao ar às 21:00 de 03/01: se falhar, o Supervisor republica na manhã de 04/01, como manda a regra.)
