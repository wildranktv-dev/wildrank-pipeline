# Revisor de regras — 26/12/2026 (03:13)

## Regras do YouTube
**Nada novo** nos últimos 7 dias, e nenhum anúncio novo para os próximos 90 dias. Continuam valendo os itens já registrados:
conteúdo não autêntico (jul/2026), música 100% IA fora da receita (07/12) e o YPP novo em 01/02/2027.
Anotei em policy-watch.md 1 item antigo que ainda não estava lá, de risco baixo:
- **Desde 02/10/2026 os Shorts originais pesam mais nas recomendações** e os re-enviados de outros canais perdem alcance (9to5Google).
  Tudo o que fazemos é original. O risco que sobra é os nossos episódios parecerem feitos a partir de um modelo, e isso já está
  coberto por TÍTULOS E FORMATO e pelas regras "SEM FÓRMULA" do QV de ontem.

Sino do Studio não conferido (esta sessão não tem Chrome).

## O que conferi
- O CLAUDE.md inteiro e policy-watch.md.
- Os relatórios de 25/12 (Supervisor, Caça-falhas, Revisor).
- Os prompts das 13 tarefas ligadas.
- O Metricool de 26 a 29/12 nas duas marcas:
  - **QV:** 6 Shorts públicos, um por horário (12:02/18:02 de 26 a 28/12). O longo qvl01 está como **rascunho**, como você decidiu.
  - **Geladeira:** 26/12 às 12:00, 18:00 e 21:00, mais o especial às 19:30. O "Natal na casa da vó" de 27/12 está como **rascunho**.
  - Nenhum post no mesmo minuto de outro. Todos os títulos têm ≤ 99 caracteres.
- `duel_variety_check.py` no qv15 e no qv16.

## Problemas encontrados
1. **O qv15 e o qv16 (28/12) dão FAIL no `duel_variety_check.py`.** Os dois foram feitos antes da regra nova, então não têm os campos
   `"zeca"` e `"curiosidade"`. O bloco de ontem só deixava de fora o qv13 e o qv14. Sem esclarecimento, a produção de hoje podia
   tentar refazer os dois e pagar a voz de novo. Conferi os roteiros: nenhum dos dois tem a piada do lanche ou da aposta, então no
   espírito eles já seguem a regra.
2. **O CLAUDE.md ainda chamava o Zeca de "a lagartixa zoeira que sempre aposta errado"** (bloco CANAL BRASILEIRO). Isso contradiz a sua
   decisão de 25/12 23:36.
3. **Três prompts de tarefas contradizem o CLAUDE.md.** O sistema não deixa uma tarefa automática mudar outra tarefa, então isso
   ficou para você (item 1 de "Precisa do dono"):
   - **QV, vídeo longo semanal:** pede "investigação do Corujão com o **Zeca apostando errado**" e não cita as regras SEM FÓRMULA.
     É essa tarefa que faz o 1º especial no formato novo, na quinta 31/12.
   - **Geladeira, produção:** o passo 10 manda sempre uma mensagem direta ao dono, mas a sua regra de 24/12 diz que mensagem direta é
     só para falha crítica. O prompt também não diz que o " #shorts" conta nos 100 caracteres do título.
   - **Revisão semanal:** fala em "Short reutilizado em mais de um vídeo longo". Desde 25/12 nenhum trecho de Short pode entrar em
     vídeo longo nenhum.
4. **Coisas pequenas, pedidas pelo Supervisor e pelo Caça-falhas:**
   - o limite de 100 caracteres do título conta o " #shorts" (um título de 103 quase falhou no upload);
   - o nº 89 aparece duas vezes em `events.csv`.
5. **Duas regras novas podiam ser lidas errado:**
   - não estava claro se o papel "escolhe-o-publico" do Zeca conta como a fala ao público (limite de 1 em 3);
   - não estava claro se o "loop" no fim do episódio deixa todos os finais iguais.
6. **topics-hootzip.md e topics-geladeira.md ainda davam os longos de 26/12 (QV) e 27/12 (Geladeira) como agendados.** Os dois são
   rascunhos agora.

## O que mudei
- **`CLAUDE.md`:**
  - Bloco novo "REVISOR DE REGRAS 26/12/2026", com 5 esclarecimentos:
    1. qv11 a qv16 ficam como estão: o FAIL nesses episódios é esperado, nunca refazer a voz para passar na checagem, e trocar um
       deles só com o seu "sim".
    2. "escolhe-o-publico" conta como a fala ao público (1 em 3). O loop é só a última fala; o tipo de final continua mudando.
    3. Título ≤ 100 caracteres contando o " #shorts". Um capítulo de arco deixa ~60 caracteres livres.
    4. `events.csv`: não renumerar; o próximo `n` é o maior + 1.
    5. Quando um prompt mandar mensagem direta, vale a regra de 24/12 (só para falha crítica).
  - No bloco CANAL BRASILEIRO, "que sempre aposta errado" virou uma referência ao bloco SEM FÓRMULA. O texto antigo foi para o
    HISTÓRICO no mesmo commit.
- **`policy-watch.md`:** a entrada de hoje (o item de 02/10/2026) e a linha da checagem diária.
- **`topics-hootzip.md`:**
  - o qvl01 aparece como rascunho que não deve ser reagendado;
  - nota no especial de 02/01, que essa tarefa lê: história nova, Zeca sem o papel de apostador que perde o lanche, pergunta
    respondida só no fim, nenhum caso, cena ou fala de Short.
- **`topics-geladeira.md`:**
  - 27/12 fica sem longo, e o post é rascunho;
  - linha nova para o especial de domingo 03/01 16:00, feito pela tarefa de sexta 01/01.

## Prompts de tarefas
**Nenhum atualizado.** Tentei corrigir o prompt do longo do QV, e o sistema recusou: numa execução automática, mudar outra tarefa
precisa do seu "sim" numa mensagem. Enquanto isso, o CLAUDE.md vale mais que o prompt (ordem de prioridade), e as notas nos arquivos
de temas avisam as tarefas.

## Precisa do dono:
1. **Posso corrigir 3 prompts de tarefas?** São só textos; nenhuma decisão sua muda.
   - **(a) QV, vídeo longo semanal:** tirar "Zeca apostando errado", pôr as regras SEM FÓRMULA e a data 02/01 do 1º especial.
   - **(b) Geladeira, produção:** mensagem direta só para falha crítica; título ≤ 100 caracteres contando o " #shorts"; duração
     30–45 s, como no CLAUDE.md (hoje o prompt diz 25–45 s).
   - **(c) Revisão semanal:** "nenhum trecho de Short em vídeo longo", no lugar de "Short em mais de um longo".

   **Recomendo "sim".** O mais urgente é o (a), antes de quinta 31/12. Basta responder "sim" no resumo das 20:40, e a sessão do resumo
   aplica. **Se não responder:** nada muda nos prompts; o CLAUDE.md e as notas em topics-hootzip.md continuam valendo mais.

Fontes: [Central de Ajuda — YouTube policy updates](https://support.google.com/youtube/answer/10008196?hl=en) ·
[9to5Google — YouTube won't recommend unoriginal Shorts (02/10/2026)](https://9to5google.com/2026/10/02/youtube-wont-recommend-unoriginal-shorts/) ·
[Tubefilter — regras de anúncios do YPP para Shorts (10/08/2026)](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/) ·
[Blog do YouTube — YPP 2027](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) ·
[iTechPost — música com IA (07/12/2026)](https://www.itechpost.com/articles/237976/20261207/youtube-introduces-stricter-ai-music-restrictions-under-new-monetization-policy.htm)
