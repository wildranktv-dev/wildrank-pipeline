# Revisor de regras — 29/12/2026 (03:13)

## Regras do YouTube
**Nada novo.** A busca dos últimos 7 dias e dos próximos 90 só traz o que já está registrado: YPP de 01/02/2027 (8.000 h ou 20 mi de
views de Shorts; 10 mi/90 d para ganhar do pool de Shorts; quem já é sócio aceita os termos novos até 31/01/2027) e a regra de música
100% IA (07/12). Nenhum dos dois canais está no YPP nem usa música de IA como conteúdo. Sino do Studio não conferido (sessão sem Chrome).

## O que conferi
- CLAUDE.md inteiro, policy-watch.md, relatórios de 28/12 (Revisor, Supervisor, Caça-falhas) e recomendacoes.md.
- Os prompts das 11 tarefas ligadas (list_triggers). Nenhum contradiz o CLAUDE.md de um jeito que mude o resultado.
- Metricool de 29/12 a 01/01: **QV** com 6 Shorts públicos (12:02/18:02 até 31/12, 68–85 caracteres) e o longo qvl02 qua 30/12 16:00;
  os 7 títulos batem letra por letra com os JSON, todos com `"language": "pt"`. **Geladeira** com 29/12 12:00/18:00/21:00 públicos
  (77–93 caracteres); 30/12 em diante é da produção de hoje. **Qui 31/12 16:00 livre nas duas marcas** para o especial de Ano Novo.
  Nenhum par de posts no mesmo minuto.
- GitHub: o `localize` agendado rodou só 3 vezes em ~30 h (28/12 05:52, 17:03 e 23:59); o resto foi disparo manual.

## Problemas encontrados
1. **Agendador do GitHub irregular:** sem `localize`, o Short do QV fica horas sem pt-BR e sem playlist. Ontem o Caça-falhas e o Supervisor
   dispararam à mão por iniciativa própria; não havia regra dizendo quem faz isso.
2. **Data do aviso dos 500 inscritos desatualizada:** o bloco de 27/12 diz ~09–15/01; o Insights de 28/12 prevê ~03–06/01.
3. **"Qual é o bicho?" em 3 dos 6 episódios agendados (qv17, qv20, qv22):** cumpre a regra (nunca 2 seguidos), mas pode virar a fórmula nova.
4. **Prompt do longo da Geladeira não cita o Ano Novo** (ele roda hoje 10:13 para qui 31/12): o CLAUDE.md e o topics-geladeira.md já têm
   tudo e o prompt manda ler os dois, então o risco é baixo.

## O que mudei
- **CLAUDE.md:** bloco "REVISOR DE REGRAS 29/12/2026": (1) Caça-falhas, Insights do QV e Supervisor conferem e disparam o `localize`
  (e o `geladeira-views`) quando o agendado não rodou depois do último post; (2) aviso dos 500 inscritos sai quando acontecer (previsão
  ~03–06/01); (3) lembrete do especial de Ano Novo (31/12 16:00 livre, relógio como ideia de partida, `"detalhes"` no topics); (4) para
  01/01 a produção do QV escolhe formatos que não sejam "qual é o bicho?" e nada de "aposta-perde" nos 3 seguintes ao qv22.
  Nada foi para o HISTÓRICO: nenhuma regra antiga foi substituída.
- **policy-watch.md:** linha da checagem de hoje.

## Prompts de tarefas
**Nenhum atualizado.** Tentei acrescentar a linha do Ano Novo no prompt "Geladeira — vídeo longo semanal", mas mudar tarefa agendada
precisa da sua aprovação numa conversa (nesta execução automática foi recusado). O CLAUDE.md cobre isso hoje.

## Precisa do dono:
1. **Prompt do Insights da Geladeira, passo 3b (pendente desde 28/12):** acrescentar a troca de "Idioma do vídeo" para Português (Brasil)
   e tirar o "Nothing else is changed in Studio". Só muda com a sua aprovação numa conversa no Dell. **Recomendo aprovar.** Sem resposta:
   o agente segue o CLAUDE.md (ontem fez a troca).
2. **Prompt do longo da Geladeira:** posso pôr nele a linha fixa do especial de Ano Novo (e, para as próximas semanas, "o CLAUDE.md vale
   mais que este prompt")? Basta responder "sim" no resumo. **Recomendo sim.** Sem resposta: nada muda; a tarefa segue o CLAUDE.md.

Fontes: [Search Engine Journal — termos do YPP e pool de Shorts (11/08/2026)](https://www.searchenginejournal.com/youtube-updates-partner-program-terms-shorts-payout-rules/585331/) ·
[Blog do YouTube — YPP 2027](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) ·
[iTechPost — música de IA (07/12/2026)](https://www.itechpost.com/articles/237976/20261207/youtube-introduces-stricter-ai-music-restrictions-under-new-monetization-policy.htm) ·
[Central de Ajuda — atualizações de políticas](https://support.google.com/youtube/answer/10008196)
