# Supervisor — 21/12/2026 (1ª execução, 19:41)

**Resumo:** o Quem Venceria? **não tem nenhum post em português para amanhã (22/12)**: os 4 posts de 22 a 24/12 no Metricool são rascunhos antigos em inglês. A produção das 09:34 precisa fazer e agendar o duelo das 12:00 em ~2h25. A Geladeira está coberta até 22/12 21:00. O prompt da produção da Geladeira ainda manda fazer o Arco 2 "A Geladeira Nova" (o dono trocou por "Férias na casa da vó"); tentei corrigir, mas mudar tarefa agendada numa execução automática precisa da aprovação do dono.

## Tarefas e agentes de hoje

| Tarefa / agente | Rodou? | Qualidade | Evidência |
|---|---|---|---|
| Agente 1 — Revisor de regras (03:13) | não (normal) | — | Criado hoje às 14:01; estreia em 22/12 03:13. Sem relatório hoje, como esperado |
| Geladeira — produção (04:37) | sim, SUCCEEDED (04:37–05:02) | ok | `2026-12-21-geladeira-producao.md`; ep54–56 agendados para 22/12 12:00/18:00/21:00, públicos (conferi no Metricool). Rodou antes das regras novas do dia: sem linha própria em policy-watch.md (só "Geladeira: ok" dentro da linha do Quem Venceria?) |
| Quem Venceria? — produção (09:34) | sim, SUCCEEDED (09:34–09:48) | parcial (regra antiga) | Rodou ainda no formato inglês (o canal virou brasileiro às 12:32): relatório saiu como `2026-12-21-hootzip-producao.md` e fez o hz16 (Mantis Shrimp vs Crab), que hoje é só rascunho. qv01 e qv02 foram feitos na conversa principal. Prompt atualizado às 17:34 para o formato brasileiro |
| Agente 2 — Caça-falhas (15:23) | sim, SUCCEEDED | ok | Relatório completo. Conferi 2 itens "ok": (1) Geladeira 22/12 com 12:00/18:00/21:00 públicos e sem duplicado — confirmado; (2) GitHub Actions sem falhas — confirmado também depois dele (duel, localize, geladeira-views: todos success desde 18:00 UTC). A correção do qv01 funcionou: publicado às 18:05, público, aparece no hootzip_velocity.csv com formato "qv" (correção dele no script) |
| Insights — Geladeira (16:47) | sim, SUCCEEDED | ok | Relatório e recomendacoes.md atualizados; dono aprovou o "Para o dono decidir" |
| Insights — Quem Venceria? (17:17) | sim, SUCCEEDED | ok | Relatório; resolveu a pendência do Caça-falhas: "Polar Bear vs Hippo" já está privado |
| Revisão semanal (domingo) | 20/12, SUCCEEDED | ok | `2026-12-20-revisao-semanal.md` |

## Consistência entre agentes
- Nenhum agente desfez o trabalho de outro. O Caça-falhas apontou o vídeo em inglês público; o Insights conferiu no Studio que está privado. O ponto fica fechado.
- **Contradição de prompt:** a tarefa "Geladeira da Vó — produzir 3 episódios por dia" (atualizada às 13:48, antes da decisão das 17:09) diz "then Arc 2 'A Geladeira Nova'" e não manda ler recomendacoes.md. O CLAUDE.md (que vence pela ordem de prioridade) e topics-geladeira.md já dizem "Férias na casa da vó, 25/12–06/01". O risco real é na rodada de 24/12, que escreve o capítulo de 25/12.
- Títulos: os de hoje e de 22/12 seguem a regra TÍTULOS E FORMATO (Quem Venceria?: "Onça vs jacaré: o jacaré achou...", "O hipopótamo não sabe nadar..."; Geladeira: o ep55 já foi variado pelo Caça-falhas). A Geladeira ainda alterna só "Quando..." e "POV:" (22/12 21:00 é "Quando..." de novo).

## O que corrigi
- Nada em posts ou arquivos. Tentei corrigir o prompt da produção da Geladeira (Arco 2 = Férias na casa da vó; ler recomendacoes.md e os relatórios dos últimos 3 dias); foi recusado porque mudar tarefa agendada numa execução automática precisa do "sim" do dono.

## Instruções para amanhã
- **Produção Quem Venceria? (22/12 09:34):** PRIMEIRO o duelo das 12:00 de 22/12 (o canal não tem nada em português agendado), agendar e só depois o das 18:00 e os de 23/12. Não tocar nos rascunhos em inglês (Lion vs Gorilla, Orca vs Great White, Mantis Shrimp vs Crab, quiz dos Vingadores). Linha própria "2026-12-22 quemvenceria: ..." em policy-watch.md. Relatório com o nome novo `*-quemvenceria-producao.md`. Seguir também as pendências do Caça-falhas (título do JSON = título publicado; playlist em português; qv01/qv02 em `playlists.json`).
- **Produção Geladeira (22/12 04:37):** vale o CLAUDE.md, não o prompt: **o Arco 2 é "Férias na casa da vó" (25/12–06/01)**; "A Geladeira Nova" fica para fevereiro. Ler recomendacoes.md e aplicar o "Aplicar já" (1ª fala em disputa entre dois, 1º quadro com dois personagens, avulsos na sala/cozinha). Escrever linha própria "2026-12-22 geladeira: ..." em policy-watch.md. Títulos: sair do par "Quando..." / "POV:".
- **Revisor de regras (22/12 03:13, 1ª execução):** conferir o prompt da produção da Geladeira (Arco 2 desatualizado, não manda ler recomendacoes.md) e o da produção do Quem Venceria?; como o servidor não deixa tarefa automática mudar tarefa agendada, listar o texto exato a trocar no relatório para o dono aprovar. Ver também: a tarefa "Geladeira — coletânea A Ceia da Vó (25/12)" agenda sexta 25/12 16:00, e a "Geladeira — vídeo longo semanal" (sexta) faz o vídeo de domingo 27/12 — conferir que não repetem o mesmo tema.
- **Caça-falhas (22/12 15:23):** confirmar que 22/12 12:00 e 18:00 do Quem Venceria? saíram públicos e que 23/12 está coberto nos dois canais.

## Precisa do dono:
1. **Quem Venceria? sem post para amanhã:** se quiser segurança, peça na conversa para eu rodar agora a tarefa "Quem Venceria? — duelos em português" (assim 22/12 12:00 e 18:00 ficam prontos hoje à noite). Se não, a rodada normal das 09:34 tenta fazer o das 12:00 a tempo.
2. **Aprovar a correção do prompt da produção da Geladeira:** trocar "then Arc 2 'A Geladeira Nova'" por "then Arc 2 'Férias na casa da vó' (25/12–06/01)" e mandar ler recomendacoes.md e os relatórios dos últimos 3 dias. Basta responder "pode corrigir o prompt da Geladeira" na conversa.
