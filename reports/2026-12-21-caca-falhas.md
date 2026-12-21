# Caça-falhas — 21/12/2026 (1ª execução, 15:23)

**Resumo:** nenhuma falha crítica em aberto. Achei texto cortado no duelo das 18:00 (Onça vs Jacaré) e corrigi antes de publicar. Falta uma coisa que só dá para fazer no Studio: um vídeo antigo em inglês continua público.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions | ok | Últimas 100 execuções (desde 20/12 00:04 UTC): todas com sucesso, nenhuma presa. Logs do último localize e do último geladeira-views lidos, sem erro |
| Horários, Geladeira | ok até 22/12 | 21/12 e 22/12 completos (12:00, 18:00, 21:00), públicos, sem duplicados. 23/12 e 24/12 vazios: a produção das 04:37 preenche o dia seguinte |
| Horários, Quem Venceria? | atenção | Hoje 18:00 e 21:00 (exceção do dia da estreia). **22/12, 23/12 e 24/12 vazios** (ver falha 3) |
| Posts privados ou duplicados | ok | Os 6 posts em inglês pendentes estão em rascunho; nenhum post futuro ativo está privado |
| Status dos posts de hoje | ok | Pisca-pisca (12:00) publicado. Gorila vs Sucuri e Falcão vs Guepardo aparecem como "ERROR", mas só porque o 1º comentário não entra em vídeo privado |
| Arquivos de vídeo | parcial | Os 7 arquivos nos releases abrem (200, 9 a 17 MB). As cópias em static.metricool.com não puderam ser testadas: a rede desta sessão bloqueia o site |
| Títulos e descrições | 1 corrigido | Todos com até 88 caracteres; linha das vozes de IA em todos; fontes nos 2 duelos. Dois "Quando..." seguidos (falha 2) |
| Métricas | ok | Os dois CSVs foram atualizados às 15:16. O pisca-pisca aparece com 1.063 views em 3,1 h |
| Falcão vs Guepardo (inglês) | ok | O relatório do áudio dizia "agendado para 16:00". Às 15:16 a API mostrava privado e sem data de publicação: o agendamento foi retirado |
| Qualidade, Quem Venceria? | corrigido | qv01: quadros, áudio (média -16,6 dB) e duração (65,8 s) conferidos; texto cortado (falha 1). qv02: grade conferida, 76,5 s, sem corte |
| Qualidade, Geladeira | ok | ep51 (18:00) e ep53 (21:00) conferidos em quadros; ep54, ep55 e ep56 por amostra. Legendas inteiras, sem tela preta, com áudio, de 36 a 51 s |
| Tarefas agendadas | ok | Geladeira 04:37 e Quem Venceria? 09:34 rodaram com sucesso hoje; revisão semanal em 20/12. Áudio em português desligada por decisão do dono |
| Agentes novos | ainda sem 1ª execução | Criados hoje à tarde. O Revisor estreia em 22/12 às 03:13, por isso não há relatório dele hoje. Insights (16:47 e 17:17) e Supervisor (19:41) ainda vão rodar |

**Regras conferidas hoje (3):**
1. Ações na tela: ok no `variety_check` de ep51 e ep53 a ep56 (nenhum FAIL). Avisos em ep54, ep55 e ep56 são de falas que só citam a ação.
2. Fala ao público em no máximo 1 de cada 3: ok nas falas de ep48 a ep56 (nenhuma) e nos duelos (só o qv01 tem, em 2 episódios; vale manter fora dos próximos 2).
3. Vozes e nome do Zeca: ok. qv01 e qv02 usam as vozes fixadas do Corujão e do Zeca; nenhum "Zica" nos roteiros.

## Falhas encontradas

1. **Média, corrigida: texto cortado no qv01 (sai hoje às 18:00).** "Répteis aquáticos (jacarés, tartarugas)" passava da borda do cartão e da tela. "TODO o lanche do Zeca" saía dos dois lados da conta. "DENTES" e "ELA MORDE AQUI" encostavam na borda.
2. **Baixa, corrigida: dois títulos "Quando..." seguidos na Geladeira** (21/12 21:00 e 22/12 12:00).
3. **Média, pendente: Quem Venceria? sem nada para 22/12 em diante.** A produção começa às 09:34 e o primeiro horário é 12:00, então sobram cerca de 2h25. O cartão final do qv02 ainda promete "próximo duelo: amanhã!".
4. **Média, pendente: "Polar Bear vs Hippo: Who Would Win?" (sDCRZnVnoPg) continua PÚBLICO.** A regra diz que todos os vídeos em inglês ficaram privados. Hoje às 21:00 sai o mesmo duelo em português, e os dois ficariam no ar juntos. Não mexi: pode ter sido de propósito (era o mais visto dos duelos) e só dá para mudar no Studio.
5. **Baixa, pendente: qv01 e qv02 não vão entrar em playlist sozinhos.** O localize procura o título que está no JSON, e o título publicado é outro.
6. **Baixa, corrigida: duelos em português entrariam nas métricas como "old"**, porque o script só reconhecia "Who Would Win".
7. **Baixa: `hootzip_velocity.csv` mostra 24 vídeos antigos como "public".** São linhas congeladas (o script só atualiza os últimos 14 dias). Não provam que estejam públicos; só o Studio confirma.

## O que corrigi
- qv01: textos ajustados em `cartoon/duels/qv01-onca-vs-jacare.py`, renderizado de novo com o mesmo áudio (sem pagar voz), quadros conferidos e vídeo trocado no post das 18:00. Título, texto, comentário e horário iguais.
- ep55 (22/12 12:00): título agora é "Os netos acharam o esconderijo dos presentes da vó. Só tinha um bilhete #shorts". Só o título mudou. Na leitura do teste `dois-na-disputa`, lembrar que este não usa "Quando...".
- `metrics/hootzip_views.py`: vídeos enviados a partir de 21/12 17:00 aparecem com o formato "qv".

## Pendente e com quem
- **Produção Quem Venceria? (22/12 09:34):**
  - fazer primeiro o duelo das 12:00 e agendá-lo antes de começar os outros; depois 18:00 e 23/12;
  - pôr no campo `title` do JSON exatamente o título publicado;
  - criar a playlist em português e ligar qv01 e qv02 a ela pelos títulos publicados, em `_titles` do `playlists.json`;
  - conferir em tela cheia os textos dos cartões (o texto das linhas com barra não encolhe sozinho).
- **Produção Geladeira (22/12 04:37):** os títulos alternam só entre "Quando..." e "POV:". Variar mais a estrutura a partir de 23/12.
- **Insights Quem Venceria? (17:17, no Chrome, só leitura):** confirmar no Studio a visibilidade de sDCRZnVnoPg e dos 24 antigos.
- **Dono:** o vídeo em inglês "Polar Bear vs Hippo" deve ficar privado como os outros? Se sim, é em Studio > Conteúdo > Visibilidade > Privado, de preferência antes das 21:00 de hoje.
