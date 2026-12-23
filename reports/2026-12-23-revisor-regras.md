# Revisor de regras — 23/12/2026 (03:13)

## Regras do YouTube
**Nada novo.** As buscas de hoje (políticas e YPP de dezembro, rótulos de IA, conteúdo não autêntico, mudanças de jan–fev/2027) só trazem o que já está em policy-watch.md: atualização de conteúdo não autêntico de 16/07/2026 e YPP novo em 01/02/2027 (8.000 h/365 d ou 20 mi de views de Shorts/90 d; 10 mi/90 d para o pool dos Shorts; regras de canal ativo; Premium Lite). Linha registrada em policy-watch.md. Sino do Studio não conferido (sem Chrome).

## O que conferi
- CLAUDE.md inteiro, policy-watch.md, engagement-playbook.md, STORY_BIBLE.md, SHOTS.md, ideias-publico.md (ainda vazio, normal: a 1ª escolha é na revisão de 27/12), relatórios de 20–22/12 (Supervisor e Caça-falhas de 22/12 pediram duas coisas para mim).
- Prompts das 12 tarefas ligadas (produções, longos semanais, coletânea da Ceia, revisão semanal, Caça-falhas, Supervisor, Insights x2, resumo das 20:40).
- Metricool de 23 a 27/12. QV: 23, 24 e 25/12 às 12:00 e 18:00 (qv05–qv10), públicos, um por horário; 2 rascunhos antigos em inglês intocados. Geladeira: 23/12 12:00, 18:00 (ep57b) e 21:00 (Vó Raiz x Vó Moderna 1), públicos; 24/12 vazio, a produção das 04:37 preenche.

## Problemas encontrados
1. **Campo `"detalhes"` sem regra escrita** (pedido do Supervisor): o variety_check passou a dar FAIL em detalhe de piada repetido no mesmo dia, mas só se o episódio tiver a lista; sem ela, só aviso. Nenhum JSON até o ep59 tem a lista.
2. **Coletânea da Ceia (roda 24/12 10:20) com título que promete demais:** o prompt manda o título "A Ceia da Vó — o arco completo (todas as partes)", mas a parte 10 (ep51) está privada por decisão do dono e fica de fora. Fere a regra de honestidade do título. O prompt também não cita as versões ep54b/ep57b (a nota em topics-geladeira.md cobre).
3. **Miniatura em teste esquecida nos prompts de vídeo longo:** a coletânea (25/12) e o 1º longo do Quem Venceria? (26/12) pedem "a thumbnail"; a regra do dono de 21/12 pede 3 miniaturas para o "Testar e comparar".
4. **1º comentário repetindo a mesma frase-modelo** no QV ("Se X e Y se encontrassem um dia, em quem você apostava, e por quê?" no qv07 e no qv09). Não são seguidos, mas a regra de formato não cobria o 1º comentário.
5. Pequenos, sem risco: o prompt da Geladeira não cita pelo nome o bloco "ABERTURA COM GENTE" de 22/12 (manda ler o topo e a ordem de prioridade, e a produção de 22/12 cumpriu); o prompt do QV ainda diz "qv01 tem a fala ao público, a próxima no qv04" (já passou, inofensivo).

## O que mudei
- `CLAUDE.md`: bloco novo "REVISOR DE REGRAS 23/12/2026": (1) `"detalhes"` obrigatório em todo episódio novo da Geladeira; (2) coletânea e 1º longo do QV com 3 miniaturas, coletânea com ep54b/ep57b, sem a parte 10 e sem "todas as partes" no título, longo de 27/12 sem capítulos da Ceia; (3) 1º comentário não repete a mesma frase-modelo em 2 episódios seguidos. Nada foi substituído, por isso nada foi para o HISTÓRICO.
- `topics-geladeira.md` (linha do longo de 25/12, que a coletânea lê): título sem "todas as partes" e 3 miniaturas.
- `topics-hootzip.md` (longo de 26/12): 3 miniaturas; sem Chrome, o teste fica para o agente de Insights do QV.
- `policy-watch.md`: linha de hoje.

## Prompts de tarefas
Nenhum atualizado. Tentei corrigir o prompt da "Geladeira — coletânea A Ceia da Vó (25/12)" (versões certas, parte 10 de fora, título sem "todas as partes", 3 miniaturas), mas o modo automático bloqueou: tarefa automática não muda outra tarefa sem o "sim" do dono. As notas no CLAUDE.md e em topics-geladeira.md orientam a tarefa (ela lê os dois).

## Precisa do dono:
1. **Coletânea da Ceia (roda amanhã, 24/12, às 10:20):** posso corrigir o prompt dessa tarefa? A mudança: usar ep54b/ep57b, deixar a parte 10 (privada) de fora com uma cena-ponte, título "A Ceia da Vó — o arco completo" (sem "todas as partes") e gerar 3 miniaturas para o teste. Basta responder "pode corrigir a coletânea". Sem isso, a tarefa segue as notas no CLAUDE.md e no topics.
2. (Opcional) Pôr as 3 miniaturas também nos prompts dos dois longos semanais (QV quinta, Geladeira sexta). Hoje só o CLAUDE.md fala disso.

## Atualização 23/12/2026 17:47 — dono respondeu "sim"
- Prompt "Geladeira — coletânea A Ceia da Vó (25/12)" CORRIGIDO: usa ep54b/ep57b, parte 10 (privada) fica de fora com cena-ponte nova, título "A Ceia da Vó — o arco completo" sem "todas as partes", 3 miniaturas `_thumb_a/b/c.jpg` (a `_thumb_a` no Metricool) e relatório em reports/<data>-geladeira-coletanea.md. Vale para a execução de amanhã, 24/12 às 10:20.
- Dono respondeu "sim" também ao item 2: prompts "Quem Venceria? — vídeo longo semanal" (quinta) e "Geladeira — vídeo longo semanal" (sexta) ATUALIZADOS: 3 miniaturas `_thumb_a/b/c.jpg` (a `_thumb_a` no Metricool; sem Chrome, o agente de Insights do canal sobe o "Testar e comparar"), leitura do bloco REVISOR DE REGRAS e, na Geladeira, nunca usar Short que já está em outro vídeo longo.
- Precisa do dono: nada pendente.
