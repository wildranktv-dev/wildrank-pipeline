# Caça-falhas — 30/12/2026 (15:23)

**Resumo:** nenhuma falha crítica aberta.
- O post da Geladeira de 29/12 21:00 (ep77, semente de romã) tinha falhado por cota DIÁRIA de envios do Metricool no YouTube. A produção das 04:37 reagendou para hoje 15:00, e **confirmei: saiu PUBLISHED** (K9Dx8ECriPQ, público desde 15:05).
- O agendador do GitHub continua irregular pelo 3º dia: em 24 h, só 4 execuções agendadas do `localize` e 4 do `geladeira-views`. Mesmo assim, nada ficou para trás hoje: o qv19 (12:02) já tem pt-BR e playlist. Disparei o `geladeira-views` à mão às 15:24 para pôr o ep77 das 15:00 nas planilhas.
- Todos os horários estão preenchidos. QV: até sáb 02/01 18:02. Geladeira: até sex 01/01 12:00, mais a estreia da Kiki (sáb 02/01 12:00). Sex 01/01 18:00 e 21:00 ficam para a produção de amanhã, como manda o Revisor 30/12 item 1.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (últimas 24 h) | ok, com 1 falha antiga já resolvida | 39 execuções desde 29/12 15:00. Só uma falhou: `episode2d` 52590948419 (29/12 15:56), do ep82b (Kiki), com `KeyError: 'characters'` em voices.py, antes de pagar qualquer voz. Foi corrigido e re-disparado 3 min depois (52591296578, success). Hoje: duel ×2 (qv25/qv26), episode2d ×6 (ep83–85 e re-renders), comments, reply-comments e search-terms, todos com success |
| Agendador do GitHub (Revisor 29/12 item 1; Revisor 30/12 item 5) | **média, segue irregular** | Execuções `schedule` em 24 h: `localize` 4 (29/12 15:52, 21:43, 30/12 04:22 e 12:35), quando deveriam ser ~48; `geladeira-views` 4 (18:34, 23:14, 06:53 e 15:03), quando deveriam ser ~24. 3º dia seguido. A alternativa vai ao dono pelo Supervisor de hoje (Revisor 30/12 item 5) |
| `localize` depois do último post do QV | ok | O qv19 foi publicado às 12:02 (15:02 UTC). A run `schedule` 52782168815 (12:35) registra no log "qv19-peixe-limpador-do-tubarao idioma pt-BR: 200" e "add 624evHdliZo to playlist 'Quem venceria? Duelos de animais…': 200". Não precisei disparar. Próximos: o longo qvl02 (16:00) fica com o Insights do QV e o qv20 (18:02) com o Supervisor |
| Publicados, QV | ok | 29/12 12:02 orca (d3uU9EtU1w0), 29/12 18:02 capivara (_Db_Cf8HHS0) e 30/12 12:02 peixe-limpador (624evHdliZo): os três PUBLISHED, públicos e no hootzip_velocity |
| Publicados, Geladeira | ok, depois da correção da produção | 29/12 12:00 peru (Dz4b_QegkBA), 29/12 18:00 Férias parte 5 (9HN3nED5koI), 30/12 12:00 lentilha (LnYdpOqXvqE) e 30/12 15:00 romã (K9Dx8ECriPQ, o post de 29/12 21:00 reagendado): os quatro PUBLISHED. Nenhum outro ERROR ou FAILED nos dois canais |
| Horários futuros, QV | ok | 30/12 18:02 até 02/01 18:02: 7 Shorts, um por horário, todos públicos, FILM_ANIMATION e madeForKids false. O longo qvl02 sai hoje às 16:00 (público, `video`). Próximo horário livre: dom 03/01 12:02 (é da produção de amanhã) |
| Horários futuros, Geladeira | ok | 30/12 18:00 (parte 6) e 21:00 (Vó Raiz x Vó Moderna parte 2); 31/12 12:00 (ep81), 16:00 (especial), 18:00 (parte 7) e 21:00 (12 uvas); 01/01 12:00 (dia 1º, a "coisa de vó"). Em 02/01 12:00 há 2 posts: o ep82 é **rascunho** (decisão do dono) e o ep82b não é rascunho. Portanto há só 1 post ativo no horário, o que está certo |
| Mesmo minuto nos dois canais | ok | Geladeira em :00, QV em :02. O ep77 ficou às 15:00, longe de tudo; os longos (qua 16:00 QV, qui 16:00 Geladeira) estão sozinhos no minuto |
| Títulos (≤ 100 caracteres com " #shorts") | ok | QV de 54 a 85 caracteres; Geladeira de 65 a 96; longos com 84 e 71. Nenhum usa a fórmula exata "A vs B: quem venceria?". Nenhum par seguido tem a mesma estrutura. Os títulos curtos do qv25/qv26 são o teste `exp: titulo-curto` (recomendacoes.md) |
| 1ºs comentários | ok | Nenhum molde se repete em 2 episódios seguidos, nos dois canais |
| Descrições | ok | QV: "Os fatos" com fontes e a linha das vozes de IA em todos. Geladeira: a linha das vozes de IA em todos os Shorts e no especial |
| Mídia no Metricool | parcial | static.metricool.com está bloqueado pelo proxy desta sessão (403, como nos outros dias). Conferi os arquivos dos releases: qv20_pt.mp4 (6,9 MB) e ep80_2d.mp4 (18,0 MB) baixaram inteiros, com 200 |
| Planilhas de métricas | ok | hootzip/geladeira_velocity gravadas às 15:03 (`schedule`) e de novo às 15:25 (o meu disparo, run 52812526652, success). O ep77 das 15:00 já aparece como público. Todos os publicados desde ontem 12:00 estão nas planilhas |
| QA QV: qv20 coral (hoje 18:02) | ok | 46,6 s (dentro de 45–55); áudio −16,5 dB (pico −0,5); blackdetect sem nada. Grade: as duas corais, Corujão e Zeca certos; cartões em português e inteiros ("MENOS DE 1%" com fonte J. Venom. Anim. Toxins 2018; "A FALSA IMITA" com Instituto Butantan); a pergunta do início ("qual é a venenosa?") é respondida no fim; mensagem de segurança "na dúvida, não toque". Continua o detalhe cosmético antigo: a cabeça do Corujão tapa parte de "Corujão" na placa (baixa) |
| QA Geladeira: ep80 Vó Raiz x Vó Moderna parte 2 (hoje 21:00) | ok | 44,4 s; áudio −16,1 dB; sem tela preta. Grade: neto, Vó Raiz, Vó Moderna e neta certos; quem fala aparece em cada fala; legendas inteiras e sem [tags]; abre com gente (neto + Vó Raiz) |
| Tarefas agendadas | ok | Com SUCCEEDED nas últimas 24 h: Insights Geladeira (29/12 16:48), Insights QV (17:18), Supervisor (19:41), Comentários (29/12 22:12 e 30/12 14:12), Revisor (30/12 03:13), Geladeira produção (04:37) e QV produção (09:34). O resumo das 20:40 está agendado para hoje. Nada suspenso. "Morning brief" e "Heartbeat" estão desligados (owner_idle), mas não são dos canais |

## Regras x prática (rodízio de hoje: 3 regras novas, diferentes das de ontem)
1. **"acao" nas falas de ação e variety_check sem FAIL** (regra ACTIONS; bloco de 22/12 item 5): **ok**. ep77 a ep85 têm "acao" (2 a 7 falas por episódio). O `variety_check.py` dá OK em ep80, ep81, ep82b, ep83, ep84 e ep85.
2. **Fala ao público no máximo 1 em 3** (PÚBLICO NA HISTÓRIA; Revisor 26/12 item 2): **ok**.
   - QV: de qv17 a qv26 só o qv20 é "escolhe-o-publico".
   - Também ok o "nunca formato + papel do Zeca iguais em 2 seguidos" e o "qual é o bicho" nunca 2 seguidos (qv20, qv21 duelo, qv22).
   - Geladeira: nenhuma fala ao público em ep77–ep85.
3. **Kiki (bloco de 29/12) e respostas sem travessão (dono, 29/12 20:09)**: **ok**.
   - Só 1 Short ativo com a Kiki (ep82b, 02/01 12:00); o ep82 continua rascunho.
   - O ep82b não usa nenhuma das frases de exemplo do dono (busquei porcentagem, %, minhoca, capital, geografia, 50: nada).
   - comments/replies.json: 21 respostas e nenhuma com "—", "–" ou " - ".

## Falhas encontradas
| Severidade | Falha | Situação |
|---|---|---|
| crítica (já resolvida pela produção) | Post da Geladeira de 29/12 21:00 (ep77) com ERROR "Quota exceeded ... Video Uploads per day" | **resolvida.** A produção reagendou para 30/12 15:00 e conferi que está PUBLISHED e público |
| média | Agendador do GitHub irregular pelo 3º dia (`localize` e `geladeira-views` com ~4 execuções `schedule` por dia) | contornada hoje: o localize das 12:35 cobriu o qv19, e disparei o geladeira-views às 15:24. A alternativa vai ao dono pelo Supervisor |
| média (risco) | Ninguém confere o post das 21:00 da Geladeira no mesmo dia (lição da produção de hoje). Hoje é a "Vó Raiz x Vó Moderna parte 2", de Ano Novo, que perde o sentido depois de 01/01 | pendente. A cota é DIÁRIA e hoje sobem 7 envios pelos dois canais (5 Shorts, o ep77 extra e o longo das 16:00) |
| baixa | ep82b: 1º render falhou com `KeyError: 'characters'` (29/12) | resolvida 3 min depois, sem voz paga |
| baixa | Placa "QUEM VENCERIA? com Prof. Corujão e Zeca": a cabeça do Corujão tapa parte do nome | pendente desde ontem; é cosmético |

## O que corrigi
- Disparei `geladeira-views` (run 52812526652, success) às 15:24, para o ep77 das 15:00 entrar nas planilhas. Ele já aparece como público.
- Nada mais precisou de correção: o localize agendado das 12:35 já tinha coberto o qv19.

## Pendências e quem faz
- **Supervisor (19:41):** conferir o `localize` depois do qv20 (18:02) e, se faltar, disparar. Hoje é o 3º dia irregular, então escrever ao dono a alternativa em "Precisa do dono" (Revisor 30/12 item 5).
- **Produção da Geladeira (31/12 04:37), passo 1a:** conferir primeiro se o post de **hoje 21:00 (Vó Raiz x Vó Moderna parte 2)** saiu PUBLISHED. Se deu ERROR de cota, reagendar para **31/12, num minuto livre antes do fim do dia** (ex.: 31/12 15:00; é de Ano Novo, então depois de 01/01 não serve), nunca no mesmo minuto de outro post.
- **Resumo das 20:40 / dono (sugestão, sem pressa):** a cota diária do Metricool já derrubou 1 post. Se voltar a acontecer, vale pensar num agente curto às ~21:30 que confira só o post das 21:00. Não proponho mudar nada agora.
- **Insights do QV (17:17):** conferir o `localize` depois do longo qvl02 (16:00), antes do passo 3b.
- **Insights da Geladeira:** o ep77 saiu às 15:00, fora dos horários normais. Ao comparar o índice de velocidade, não tratar 15:00 como teste de horário.
- **Produção do QV:** ajuste cosmético da placa do estúdio (baixa).
- **Dono:** nada.
