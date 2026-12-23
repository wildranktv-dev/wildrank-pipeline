# Supervisor — 22/12/2026 (19:41)

**Resumo:** todas as tarefas do dia rodaram com SUCCEEDED e deixaram relatório. Nenhum problema crítico. Os dois canais têm
amanhã (23/12) coberto e público. Corrigi dois buracos: o `variety_check.py` não checava a regra (4) do dono de hoje
("mesmo detalhe de piada nunca no mesmo dia"), e a coletânea da Ceia (roda em 24/12) poderia pegar as versões erradas das
partes 11 e 12 e a parte 10, que está privada.

## Tarefas de hoje

| Agente / tarefa | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1, Revisor de regras (03:13) | sim, SUCCEEDED (03:13–03:16) | ok | Buscou novidades do YouTube ("nada novo", com fontes em policy-watch.md) e leu os prompts das 10 tarefas. Commit `dbb358e` criou o bloco datado "REVISOR DE REGRAS 22/12/2026" e levou as frases trocadas para o HISTÓRICO. Às 10:39, depois do "pode seguir com tudo" do dono, corrigiu os prompts da Geladeira e da revisão semanal (`updated_at` 13:38 e 13:39 UTC no list_triggers). Nenhuma decisão do dono mudou |
| Geladeira, produção (04:37) | sim, SUCCEEDED (04:37–04:59) | ok | ep57–59 renderizados, com QA e re-render por reuse_audio. Linha "2026-12-22 geladeira" em policy-watch.md. 3 estruturas de título diferentes. À tarde, por ordem do dono (13:43), as partes 11 e 12 foram refeitas (ep54b, ep57b) e trocadas no Metricool. A falha de render das 04:43 foi um disparo antes do push, refeito 50 s depois |
| Quem Venceria?, produção (09:34) | sim, SUCCEEDED (09:34–09:55, mais a rodada das ~10:50) | ok | qv06–qv10 agendados até 25/12 18:00. Linha "2026-12-22 quemvenceria" em policy-watch.md. A fórmula "A vs B: quem venceria?" aparece só no qv07 (1 em 10 títulos). A onça respeita "1 por dia e nunca seguida" |
| Agente 2, Caça-falhas (15:23) | sim, SUCCEEDED (15:23–15:28) | ok | Achou e corrigiu o ep55 que estava fora de geladeira_velocity.csv (`435abc4`, arquivo de aliases). Apontou "peru x peru" em 23/12 e o risco da coletânea |
| Insights Geladeira (16:47) e Quem Venceria? (17:17) | sim, SUCCEEDED | ok | Commits `d574e36` e `454287a`, relatórios de hoje |
| Revisão semanal | não era dia (domingo) | — | Última em 20/12, SUCCEEDED |

## Conferências por amostra (refeitas por mim)
- **Horários (Metricool, agora):** a Geladeira tem 22/12 21:00 e 23/12 12:00, 18:00 (parte 12 = ep57b, título "A Tia trouxe outro peru pra ceia...") e 21:00 (Vó Raiz x Vó Moderna, parte 1), todos públicos, sem duplicado. 24/12 está vazio, o que é normal: a rodada de 23/12 às 04:37 preenche. O Quem Venceria? tem 23, 24 e 25/12 às 12:00 e 18:00, todos públicos, um post por horário. Os 2 rascunhos antigos em inglês seguem como rascunho privado e intocados. "ok" do Caça-falhas confirmado.
- **Workflows (GitHub, 22/12 UTC):** duel 7/7, localize 22/22, geladeira-views 21/21, search-terms 1/1. No episode2d foram 13 com sucesso, mais as 1 falha e 2 cancelados das 04:43, já explicados e refeitos. "ok" do Caça-falhas confirmado.
- **Publicados hoje:** na Geladeira saíram as 12:00 (ep55, 1.112 views em 7,2 h) e as 18:00 (parte 11 ep54b, 213 views em 1,3 h). No QV saíram as 12:00 (Onça vs sucuri, 154 views em 7,2 h) e as 18:00 (qv04 "O tigre é maior...", público, 0 views em 1,3 h na última leitura das 19:20). Pode ser só atraso de contagem. A produção de amanhã olha esse número.
- **Consistência:** nenhum agente desfez o trabalho de outro. Uma só contradição, já resolvida: o relatório da produção da Geladeira (04:37) lista o ep57 às 18:00 de 23/12, mas depois da regra do dono das 13:43 quem está lá é o ep57b (Metricool confirma). topics-geladeira.md registra as duas versões.

## O que corrigi
1. `cartoon/variety_check.py`: a regra ABERTURA COM GENTE (dono, 22/12) diz que o variety_check dá FAIL quando o mesmo detalhe de piada aparece no mesmo dia, mas essa checagem não existia (foi por isso que passou "peru x peru" em 23/12). Agora cada episódio lista `"detalhes"` (ex.: `["peru", "etiqueta"]`), e dá FAIL quando algum se repete em um dos 2 episódios anteriores (o lote do dia). Sem a lista sai só um aviso. Testei no ep59 (OK, com aviso). Os JSONs dos episódios não foram tocados.
2. `topics-geladeira.md`, linha do vídeo longo de 25/12, que a tarefa da coletânea lê: deixei escrito que vão as versões ep54b e ep57b (não as ep54 e ep57) e que a parte 10 (ep51, privada por decisão do dono) fica de fora, coberta por uma cena-ponte nova. Ficam 12 capítulos, o mínimo que o prompt pede. Tentei pôr o mesmo aviso no prompt da tarefa, mas o modo automático bloqueou a alteração (tarefa automática não muda outra tarefa sem o dono). A nota no topics cobre isso.

## Instruções para amanhã
- **Produção Geladeira (23/12 04:37):** (a) pôr `"detalhes": [...]` em todo episódio novo (os objetos e detalhes de piada da premissa) e rodar o variety_check. **Para 24/12, a parte 13 é a ceia (peru/Frangão), então os avulsos das 12:00 e 21:00 não usam peru, frango nem a foto da família.** (b) Se trocar um título no Metricool, acrescentar a linha em `metrics/geladeira_title_aliases.txt`. (c) Parte 13: seguir a linha "FINAL QUE FUNCIONA SOZINHO" de topics-geladeira.md. (d) Reexportar o painel (studio.json/events.json), que ficou pendente hoje.
- **Produção Quem Venceria? (23/12 09:34):** começar por 26/12 12:00, sem onça. Olhar as views do qv04 (18:00 de hoje, 0 às 19:20) e avisar no relatório se continuar travado. Ver se o cartão final do `powers_common.py` pode cobrir ou ficar acima da placa "QUEM VENCERIA?" nos próximos renders (sem refazer os já agendados).
- **Revisor de regras (23/12 03:13):** registrar no CLAUDE.md (bloco ABERTURA COM GENTE, item 5) que a checagem usa o campo `"detalhes"`, e ver se o prompt da coletânea da Ceia precisa do "sim" do dono (o texto proposto está no item 2 acima).
- **Caça-falhas (23/12 15:23):** confirmar que 24/12 ficou coberto nos dois canais, que o qv04 aparece com views e que os episódios de 24/12 têm `"detalhes"` sem repetição.
- **Tarefa da coletânea (24/12 10:20):** ler a nota de "Versões certas" em topics-geladeira.md.

## Precisa do dono:
1. (Opcional) Autorizar a correção do prompt da tarefa "Geladeira — coletânea A Ceia da Vó (25/12)", que roda amanhã às 10:20, para usar as partes 11 e 12 refeitas (ep54b e ep57b) e deixar de fora a parte 10, que está privada. O modo automático bloqueou a alteração feita por mim. A nota em topics-geladeira.md já orienta a tarefa, então isso é só reforço.
2. (Opcional, já apontado pelo Caça-falhas) Amanhã, 23/12, saem dois episódios seguidos com "peru contra peru" (18:00 Ceia parte 12 e 21:00 Vó Raiz x Vó Moderna parte 1). Deixar assim ou trocar? Trocar custa voz nova.

## Atualização 23/12/2026 — o dono respondeu "pode seguir"
- Prompt da tarefa "Geladeira — coletânea A Ceia da Vó (25/12)" CORRIGIDO (update_trigger, 23/12 17:41 BRT): usa ep54b
  (parte 11) e ep57b (parte 12); a parte 10 (ep51, privada) fica de fora e é coberta por uma cena-ponte nova; 12 capítulos
  bastam; lê a nota "Versões certas" em topics-geladeira.md e os relatórios dos últimos 3 dias; gera também as 3 miniaturas
  do teste (MINIATURA EM TESTE) e escreve reports/<data>-geladeira-longo.md. Roda em 24/12 10:20, sem outra mudança.
- Item 1 de "Precisa do dono" resolvido. Continua opcional só o item 2 ("peru x peru" em 23/12).
- 23/12/2026: o dono decidiu MANTER os dois episódios de "peru contra peru" de 23/12 (18:00 Ceia parte 12 e 21:00 Vó Raiz x
  Vó Moderna parte 1): "pode seguir e manter". Nada a trocar. Precisa do dono: nada pendente.
