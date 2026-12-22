# Caça-falhas — 22/12/2026 (15:23)

**Resumo:** nenhuma falha crítica. Os dois canais estão cobertos (Quem Venceria? até 25/12 18:00; Geladeira até 23/12 21:00, e a rodada das 04:37 de amanhã cobre 24/12). Corrigi uma falha média: o episódio das 12:00 de hoje da Geladeira (ep55) não entrava na tabela de velocidade. Uma falha média fica para a produção e para o dono: em 23/12, dois episódios seguidos da Geladeira giram em torno de "dois perus disputando a ceia".

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (últimas 24 h) | ok | 77 execuções desde 21/12 18:00 UTC: duel 12, episode2d 13, geladeira-views 23, localize 24 e search-terms 1, todas com sucesso. Houve 1 falha e 2 cancelamentos de episode2d às 04:43 (BRT). O log mostra `FileNotFoundError: cartoon/episodes/ep59-vo-raiz-moderna-1.json`: o render foi disparado antes do push. Refeito 50 s depois (51003167592/70885/74181, com sucesso). Nada a refazer |
| Horários, Quem Venceria? | ok | Metricool de 22 a 25/12: 12:00 e 18:00 preenchidos todos os dias, públicos, sem duplicado. Os 3 posts em inglês continuam em rascunho e privados (não ocupam horário, intocados) |
| Horários, Geladeira | ok | 22/12 e 23/12 com 12:00, 18:00 e 21:00 públicos, sem duplicado. 24/12 vazio, como é normal: a produção de 23/12 às 04:37 preenche |
| Posts já publicados hoje | ok | QV 12:00 (Onça vs sucuri) e Geladeira 12:00 (ep55) com status PUBLISHED, sem ERROR |
| Arquivos de mídia | parcial | static.metricool.com continua bloqueado pela rede desta sessão (403 do proxy). Conferi os arquivos dos releases: qv04 tem 9,9 MB, ep54b 14,7 MB e ep57b 20,9 MB, e todos abrem no ffprobe |
| Títulos (≤ 100, TÍTULOS E FORMATO) | ok | QV: 53 a 79 caracteres. A fórmula exata "A vs B: quem venceria?" aparece 1 vez em 8 (qv07, 24/12 12:00) e não há dois seguidos com a mesma estrutura. Geladeira: 54 a 86 caracteres, e de 22 a 23/12 há 6 estruturas diferentes |
| Descrições | ok | As 8 descrições do QV têm "Os fatos" com fontes e a linha das vozes de IA. As 6 da Geladeira têm a linha das vozes de IA |
| Métricas atualizadas | ok | hootzip_velocity.csv e geladeira_velocity.csv: commit às 18:20 UTC (15:20 BRT) |
| Publicados hoje nas métricas | **corrigido** | QV 12:00 (qB9lrJGAeyA) aparece como público, 37 views em 3,2 h. A Geladeira 12:00 (ep55, rMWZblRGNb8) **não aparecia** (ver falha 1); agora aparece com 776 views em 3,3 h |
| QA, Quem Venceria? (qv04, sai hoje às 18:00) | ok, com 1 detalhe | Grade e quadros inteiros conferidos: leão, tigre e leoas certos, textos em português e inteiros, sem tela preta. Duração 49,0 s, áudio -16,3 dB. Detalhe: falha 3 |
| QA, Geladeira (ep54b, sai hoje às 18:00, e ep57b, sai em 23/12 18:00) | ok | Grades conferidas: vó, netos e Tia no 1º quadro e nas 2 primeiras falas, legendas inteiras, sem tela preta. ep54b tem 39,7 s e -16,6 dB; ep57b tem 50,4 s e -16,5 dB. O "CONTINUA..." está no fim do ep54b |
| Tarefas agendadas | ok | Rodaram com SUCCEEDED nas últimas 24 h: Revisor (03:13), Geladeira (04:37), Quem Venceria? (09:34), Insights Geladeira e QV (21/12), Supervisor (21/12 19:41). Revisão semanal em 20/12. Coletânea da Ceia (24/12 10:20) e longos semanais (qui/sex) estão ligados. "Áudio em português" está desligada e o lembrete de exclusão também, ambos por decisão do dono |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **ABERTURA COM GENTE (dono, 22/12 13:43):** ok nos 4 episódios novos (ep54b, ep57b, ep58, ep59). Vó, neto, neta ou Tia aparecem nas 2 primeiras falas, há no máximo 4 personagens falando, nenhum usa `abertura_sem_gente` e o `variety_check` deu OK em todos (o ep57b tem só um aviso: o personagem que abre é o mesmo do episódio anterior). **Mas o item (4) da mesma regra falhou: falha 2.**
2. **Onça no máximo 1 por dia e nunca em 2 seguidos (QV):** ok. A ordem de 22 a 25/12 é onça-sucuri, leão-tigre, orca, hipo-rino, leão-gorila, guarda-costas (onça), kodiak-tigre e tamanduá-onça.
3. **Fala ao público em no máximo 1 de cada 3, e nada de "Zica":** ok. No QV só o qv08 pergunta direto a quem assiste (o qv05 pergunta pela descrição/comentário). Na Geladeira, só o ep59 em 23/12. Nenhum "Zica" nos qv*.json.

## Falhas encontradas

1. **Média, corrigida: o ep55 (22/12 12:00) ficava fora de geladeira_velocity.csv.** O script `metrics/geladeira_views.py` só reconhece um vídeo como episódio se o título for igual ao `title` do JSON. Ontem o Caça-falhas trocou o título no Metricool e não no JSON, por isso o episódio sumia da velocidade e da leitura de 48 h do `exp: dois-na-disputa`.
2. **Média, pendente: em 23/12, dois episódios seguidos com "dois perus disputando a ceia".** O 18:00 é o ep57b (o peru da Tia contra o peru da vó; título "A Tia trouxe outro peru pra ceia") e o 21:00 é o ep59 (o peru de aplicativo da Vó Moderna contra o peru temperado da Vó Raiz). A regra do dono de hoje, item (4), diz que o mesmo detalhe de piada nunca aparece em dois episódios do mesmo dia. O `variety_check` não pegou, porque compara final, protagonista e abertura, não o tema. Não mexi: trocar horário mudaria o capítulo das 18:00 ou a série de quarta às 21:00 (os dois são decisão do dono), e reescrever custa voz nova.
3. **Baixa, pendente: no cartão final dos duelos, o texto fica por cima da placa "QUEM VENCERIA? / com Prof. Corujão e Zeca".** Nos quadros finais do qv04 (por exemplo "NA NATUREZA, QUASE NUNCA SE ENCONTRAM" e "UM CONTRA UM: TIGRE"), a faixa clara cobre metade da placa e as letras dela aparecem por trás. Dá para ler, mas fica sujo. O mais provável é que venha de `powers_common.py` e apareça em todos os qv.
4. **Baixa, aviso: a tarefa única "Geladeira — coletânea A Ceia da Vó (25/12)" (roda em 24/12 10:20)** manda juntar "as partes 1 a 13" pelos JSONs. Hoje existem duas versões das partes 11 e 12 (ep54/ep54b, ep57/ep57b), e a parte 10 (ep51) foi tirada do ar hoje por ter poucas views. A tarefa pode pegar a versão errada (ep54/ep57, que nunca foram ao ar) ou usar a parte 10 sem perceber que ela está privada. Eu não posso mudar o prompt de outra tarefa.

## O que corrigi
- `metrics/geladeira_views.py` agora também lê `metrics/geladeira_title_aliases.txt` (títulos publicados que diferem do JSON, um por linha), onde pus o título atual do ep55. Disparei o workflow geladeira-views (18:26 UTC, sucesso): o ep55 aparece na tabela (776 views em 3,3 h). Para desfazer, basta apagar a linha do arquivo. Os JSONs dos episódios não foram tocados.

## Pendente e com quem
- **Produção Geladeira (23/12 04:37):** (a) quando trocar o título de um post no Metricool, acrescentar a linha em `metrics/geladeira_title_aliases.txt`, senão o episódio some das métricas; (b) para 24/12 e os próximos dias, conferir à mão a regra (4), "mesmo detalhe de piada nunca no mesmo dia", porque o `variety_check` não pega tema repetido; (c) não usar peru de novo em 24/12 fora do capítulo 13, se for possível.
- **Dono (só se quiser):** 23/12 tem dois episódios de "peru contra peru" seguidos (18:00 Ceia parte 12 e 21:00 Vó Raiz x Vó Moderna parte 1). Opções: deixar assim, porque os dois são bons e o ângulo muda (Tia/frangão contra tradição/aplicativo), ou pedir para a produção trocar o tema da parte 1 da série (custa voz nova).
- **Revisor de regras (23/12 03:13):** acrescentar ao `variety_check.py` (ou à regra) um aviso de tema/objeto repetido entre episódios do mesmo dia. Conferir também o prompt da coletânea da Ceia (falha 4): ela deve usar ep54b/ep57b e decidir o que fazer com a parte 10 privada. Se for preciso mudar o prompt, pedir o "sim" do dono.
- **Produção Quem Venceria? (23/12 09:34):** ver se o cartão final do `powers_common.py` pode ficar acima da placa ou escondê-la (falha 3) nos próximos renders. Não refazer os já agendados só por isso.
