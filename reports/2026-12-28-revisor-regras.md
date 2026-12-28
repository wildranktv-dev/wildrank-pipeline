# Revisor de regras — 28/12/2026 (03:13)

## Regras do YouTube
**Nada que mude regra nossa.** Anotei 3 itens em policy-watch.md, todos de risco baixo:
- **16/12: proteção a adolescentes** (13–17 anos: menos exposição repetida a temas sensíveis, mais controle dos pais). Não há data
  de vigor nem efeito no Brasil citado. Nossos dois canais são limpos; nada a mudar.
- **Colab nas abas do canal, confirmado para jan/2027:** vídeos colab aceitos aparecem por padrão nas abas de quem participou
  (dá para desligar no Studio). Não fazemos colab: sem efeito.
- **YPP 2027:** o blog do YouTube diz que as exigências do Fan Funding e do Shopping **não mudam** em 01/02/2027. A meta de
  500 inscritos que você aprovou ontem continua valendo depois de fevereiro.
Sino do Studio não conferido (sessão sem Chrome).

## O que conferi
- CLAUDE.md inteiro, policy-watch.md, relatórios de 27/12 (Supervisor, Caça-falhas, Revisor) e recomendacoes.md.
- Os prompts das 11 tarefas ligadas (list_triggers). As correções que você aprovou ontem (evento 103) já estão nos prompts da produção
  da Geladeira e da revisão semanal; o Insights do QV já diz quarta 16:00.
- Metricool de 28 a 31/12: **QV** com 6 Shorts públicos, 1 por horário (12:02/18:02 até 30/12), títulos de 68 a 81 caracteres;
  quarta 30/12 16:00 livre para o longo (a tarefa roda hoje 10:13). **Geladeira** com 28/12 12:00/18:00/21:00 públicos (77–85
  caracteres); 29/12 em diante é a produção de hoje (04:37). Nenhum par de posts no mesmo minuto.
- `localize.py`: confere o idioma pt-BR do QV, mas acha cada vídeo pelo título exato do JSON.

## Problemas encontrados
1. **Prompt do Insights da Geladeira contra a sua decisão de ontem (idioma):** ele diz que nada mais muda no Studio além das 2 ações
   (miniaturas e vídeo relacionado); a troca para "Português (Brasil)" ficou de fora. O CLAUDE.md já diz que vale, mas o texto
   contrário no prompt pode fazer o agente pular essa etapa. A tarefa está ligada ao seu computador, então eu não posso mudar.
2. **Título do JSON precisa bater com o do Metricool (QV):** se a produção de hoje trocar o título do qv18 só no Metricool, o
   `localize.py` não acha o vídeo e ele fica sem idioma pt-BR e sem playlist. A regra não estava escrita.
3. **Título do "Brasil contra o mundo" (hoje 18:02) conta o placar ("Deu empate")**, contra a regra nova de não anunciar o resultado.
   É de antes da regra e fica como está (Revisor 26/12); só registrei para episódios novos não repetirem.

## O que mudei
- **CLAUDE.md:** bloco novo "REVISOR DE REGRAS 28/12/2026" com 4 esclarecimentos: (1) a troca de idioma é a 3ª ação aprovada no
  Studio para o Insights da Geladeira; o especial de 31/12 também ganha "Idioma do título e da descrição"; (2) título do JSON = título
  no Metricool, letra por letra; `qvlNN` com `"language": "pt"`; troca de título nos dois juntos; (3) meta de 500 inscritos continua
  igual depois de 01/02/2027; (4) leitura de 48 h do "Brasil contra o mundo" na quarta 30/12, e virar série só com o seu "sim".
  Nada foi para o HISTÓRICO: nenhuma regra antiga foi substituída.
- **policy-watch.md:** entrada no Registro e linha da checagem de hoje.

## Prompts de tarefas
**Nenhum atualizado.** O único que diverge (Insights da Geladeira) está ligado ao seu computador.

## Precisa do dono:
1. **Prompt do Insights da Geladeira, passo 3b:** posso acrescentar a troca de "Idioma do vídeo" para Português (Brasil) nos Shorts
   publicados desde a última execução (e o idioma do título e da descrição nos especiais novos), e tirar o "Nothing else is changed in
   Studio" que contradiz isso? Só muda com a sua aprovação numa conversa no Dell. **Recomendo aprovar** (é o que você decidiu ontem).
   **Se não fizer:** o agente deve seguir o CLAUDE.md, mas pode pular a etapa por causa do texto do prompt; a revisão semanal confere.

Fontes: [Blog do YouTube — YPP 2027](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) ·
[Tubefilter — colab nas abas do canal (21/12/2026)](https://www.tubefilter.com/2026/12/21/youtube-collaboration-visibility-default-setting/) ·
[NewsBytes — proteção a adolescentes (18/12/2026)](https://www.newsbytesapp.com/news/science/youtube-unveils-teen-safety-measures-affecting-viewing-and-creator-earnings/tldr) ·
[Central de Ajuda — Mudanças no YPP](https://support.google.com/youtube/answer/12843009?hl=en-IN)
