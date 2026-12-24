# Revisor de regras — 24/12/2026 (03:13)

## Regras do YouTube
**Nada novo.** As buscas de hoje (atualizações de dezembro/2026, YPP 2027, Shorts, IA) só trazem o que já está em policy-watch.md:
conteúdo não autêntico (16/07/2026), música 100% IA fora da receita de assinaturas (desde 04/12) e o YPP novo em 01/02/2027.
A lei australiana para menores de 16 anos não atinge nossos canais. Linha registrada em policy-watch.md. Sino do Studio não conferido (sem Chrome).

## O que conferi
- CLAUDE.md inteiro (com o bloco novo de 24/12, horários 12:02/18:02), policy-watch.md, engagement-playbook.md, STORY_BIBLE.md, SHOTS.md,
  ideias-publico.md (vazio, normal: 1ª escolha na revisão de 27/12), relatórios de 21–23/12.
- Prompts das 12 tarefas ligadas (as 2 produções, os 2 longos semanais, a coletânea da Ceia, a revisão semanal, Caça-falhas, Supervisor,
  Insights x2, resumo das 20:40) e os JSONs mais recentes (ep54b–ep62, qv01–qv12).
- Metricool de 23 a 27/12. QV: 24, 25 e 26/12 às 12:02 e 18:02, públicos, um por horário; o qv06 saiu às 20:15 de 23/12 (PUBLISHED);
  2 rascunhos antigos em inglês intocados. Geladeira: 24/12 12:00/18:00/21:00 públicos; 25/12 vazio (a produção das 04:37 preenche; 16:00 é da coletânea).

## Problemas encontrados
1. **A regra "nunca dois envios no mesmo minuto" só existia para os Shorts do QV.** O erro de cota de 23/12 pode voltar com um vídeo longo,
   um episódio extra ou uma republicação colocada no mesmo minuto de outro post. Os prompts do Caça-falhas e do Supervisor já dizem isso; o CLAUDE.md não dizia.
2. **Geladeira, os 3 episódios de 24/12 (ep60, ep61, ep62) abrem com o mesmo par, neto + neta** (o ep58 também). Cumprem a regra
   "abrir com gente", mas ferem "abertura nunca igual em 2 episódios seguidos" (TÍTULOS E FORMATO, item 5). O variety_check só olhava quem fala primeiro, e eles se alternavam.
3. **recomendacoes.md (QV, item 6) diz "Horários 12:00 e 18:00: não mexer"**, escrito antes da decisão de 24/12. Uma produção poderia entender que é para voltar a 12:00.
4. Pequenos, só registro (vale o CLAUDE.md):
   - o prompt do Insights do QV ainda diz "12:00 e 18:00"; ele está ligado ao seu computador, então não mexo;
   - o prompt da revisão semanal diz que os vídeos antigos em inglês estão "privados", mas eles foram excluídos;
   - o prompt da Geladeira não cita pelo nome o campo "detalhes" nem o bloco ABERTURA COM GENTE (a produção de 23/12 cumpriu os dois).

## O que mudei
- `CLAUDE.md`: novo bloco "REVISOR DE REGRAS 24/12/2026" no topo: (1) nenhum post novo ou reagendado no mesmo minuto de outro post dos dois canais (2 min ou mais de distância);
  (2) o mesmo par de abertura não abre 2 episódios seguidos na Geladeira; (3) nota sobre o item 6 de recomendacoes.md. Nada foi substituído, por isso nada foi para o HISTÓRICO.
- `cartoon/variety_check.py`: novo AVISO (WARN, não FAIL) quando as 2 primeiras falas têm o mesmo par de personagens do episódio anterior. Testado no ep62: dá o aviso.
- `recomendacoes.md` (QV, item 6): nota de que vale 12:02/18:02 e de que "não mexer" quer dizer "não trocar a hora do dia".
- `policy-watch.md`: linha de hoje.

## Prompts de tarefas
Nenhum atualizado. As diferenças do item 4 são pequenas e o CLAUDE.md já manda nelas. Uma tarefa automática não muda o prompt de outra sem o seu "sim".

## Precisa do dono:
1. (Opcional) Pode atualizar o prompt da revisão semanal, trocando "vídeos antigos em inglês privados" por "excluídos"? O prompt do Insights do QV, ainda com "12:00 e 18:00", precisa de aprovação no Dell. Os dois são só texto: hoje vale o CLAUDE.md.
