# Revisor de regras — 25/12/2026 (03:13)

## Regras do YouTube
**Nada novo de dezembro.** A página oficial "YouTube policy updates" não tem nenhuma entrada de dezembro (a última é de nov/2026), e as
notícias da semana só repetem o que já está em policy-watch.md: conteúdo não autêntico (jul/2026), música 100% IA fora da receita de
assinaturas e o YPP novo em 01/02/2027. Registrei 3 itens antigos que ainda não estavam no arquivo, todos de risco baixo:
- **Desde 16/11/2026, as views públicas incluem uma estimativa de quem assiste junto na TV.** A Geladeira tem 47% do tempo de exibição na TV,
  então views de antes e de depois de 16/11 não se comparam direto; para decidir, vale mais o "continuaram a ver".
- **Set/2026: a "Paid Product Placements" virou "Branded Content Policy"**, com detecção automática de promoção não declarada. Não fazemos
  publicidade, e a regra de "sem marcas e sem produtos do dono" já protege os dois canais.
- **Jan/2027, não confirmado (só um blog):** vídeos colab aceitos passam a aparecer na página do canal por padrão. Não usamos colab.

Sino do Studio não conferido (esta sessão não tem Chrome).

## O que conferi
- O CLAUDE.md inteiro, policy-watch.md, recomendacoes.md e os relatórios de 22 a 24/12 (Supervisor, Caça-falhas, longo do QV, Insights).
- Os prompts das 13 tarefas ligadas: as 2 produções, os 2 longos semanais, a revisão semanal, o Caça-falhas, o Supervisor, os 2 Insights,
  o resumo das 20:40, a retomada do longo do QV e as 2 tarefas que não são dos canais. Também o release do qvl01.
- Metricool de 25 a 28/12, só com posts ainda não publicados:
  - **QV:** 25, 26 e 27/12 às 12:02 e 18:02, todos públicos, um por horário. Onça nunca em 2 Shorts seguidos. Nenhum par seguido de títulos
    com a mesma estrutura.
  - **Geladeira:** 25/12 às 12:00, 18:00 e 21:00, mais a coletânea às 16:00. Nenhum post no mesmo minuto de outro. Os dias 26/12 da
    Geladeira e 28/12 do QV saem nas produções de hoje (é o normal).
- variety_check do ep63 ao ep65: sem FAIL; só um aviso no ep63, o 3º episódio seguido na cozinha.

## Problemas encontrados
1. **Risco de pagar as vozes do longo do QV duas vezes (o mais importante).** O lembrete "Vídeo longo QV: tentar as vozes de novo" (hoje
   às 10:00) manda, no passo 1, disparar o `longvideo` de novo. Mas o vídeo já está pronto: conferi no release, que tem o `_pt.mp4`
   (120 MB), a grade, as 3 miniaturas, os capítulos e o `_mix.wav`. O arquivo parcial de vozes não existe mais, então esse disparo pagaria
   todas as falas outra vez (~7 mil créditos). Isso fere a regra "nunca pagar TTS duas vezes".
2. **A lição dos créditos da ElevenLabs (24/12) estava só nos relatórios.** Faltavam no CLAUDE.md: você não quer recarga automática, o
   plano renova no dia 27, o que fazer quando a voz falha por cota (não tentar em loop, não tapar horário com episódio antigo) e quando
   avisar que o saldo está baixo.
3. **Duração do "Brasil contra o mundo" (28/12) e do "Quem você escolheria?" sem regra.** A faixa de 45–55 s fala de "duelos"; com 5
   rodadas, a produção podia entender que o episódio de teste pode ser mais longo.
4. Pequenos:
   - recomendacoes.md ainda dizia "Brasil contra o mundo em 28/12 18:00" (desde 24/12 vale 18:02);
   - o prompt do Insights do QV ainda diz "12:00 e 18:00" (pendente de antes, tarefa ligada ao seu computador).

## O que mudei
- **`CLAUDE.md`:** novo bloco "REVISOR DE REGRAS 25/12/2026" no topo. (1) Créditos da ElevenLabs: o saldo vai em todo relatório; abaixo de
  ~15 mil créditos, entra em "Precisa do dono"; voz falhou por cota = não tentar em loop, nunca republicar episódio antigo, preencher
  primeiro os horários vazios; canal sem post no dia seguinte = falha crítica. (2) Vídeo longo já renderizado nunca é disparado de novo sem
  `audio_from`. (3) Os formatos extras do QV seguem 45–55 s (~9–10 s por rodada), e "Brasil contra o mundo" é às 18:02. São
  esclarecimentos, nenhuma regra substituída, por isso nada foi para o HISTÓRICO.
- **`.github/workflows/longvideo.yml`:** uma trava. Se o release já tem `<slug>_mix.wav`, o workflow reutiliza as vozes sozinho, em vez de
  pagar de novo. Se o roteiro tiver mudado, ele falha de propósito; vozes novas só com outra tag de release. Isso protege a retomada das
  10:00 mesmo com o prompt antigo. O YAML foi validado.
- **`policy-watch.md`:** a entrada de hoje e a linha da checagem diária.
- **`recomendacoes.md`:** nota no item "Brasil contra o mundo": 18:02, 45–55 s.

## Prompts de tarefas
**Nenhum atualizado.** Tentei corrigir o passo 1 do lembrete das 10:00 (retomada do longo do QV) para "não disparar de novo; seguir a sua
resposta ou as instruções do Supervisor". O sistema recusou: numa execução automática, mudar outra tarefa precisa do seu "sim" numa
mensagem. A trava no workflow cobre o risco de qualquer forma.

## Precisa do dono:
1. **Vídeo longo do QV com 7:57 (continua do Supervisor de 24/12, item 1).** As opções são (a) publicar assim no sáb 26/12 16:00 ou
   (b) re-render sem pagar voz, esticando o final para passar de 8:00. O Supervisor recomenda (b), se der tempo com segurança. Sem resposta,
   a retomada de hoje às 10:00 agenda como está. Agora o re-render não paga voz de novo, por causa da trava.
2. (Opcional) **Posso ajustar o texto do lembrete das 10:00?** O passo 1 dele ainda manda disparar o render. A trava já impede o gasto,
   mas o texto engana. Recomendo "sim"; sem resposta, nada muda e a trava protege.
3. (Opcional, continua de antes) No Dell, aprovar a troca de "12:00 e 18:00" por "12:02 e 18:02" no prompt do Insights do QV. É só texto,
   e o CLAUDE.md já vale.

Fontes: [Central de Ajuda — YouTube policy updates](https://support.google.com/youtube/answer/10008196?hl=en) ·
[reaction9 — YouTube Updates December 2026](https://reaction9.com/blog/en/youtube-updates-december-2026) ·
[Peggy KTC — Creator Weekly (05/12/2026)](https://www.peggyktc.com/2026/12/creator-weekly-youtube-2026-recap.html) ·
[Blog do YouTube — YPP 2027](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)
