# Quem Venceria? — vídeo longo semanal — 24/12/2026

## Resumo para o dono
- **BLOQUEADO: os créditos da ElevenLabs acabaram** ("quota of 131000, 0 credits remaining") no meio das vozes do vídeo
  longo. Nada foi publicado; sábado 26/12 16:00 continua livre nas duas marcas (conferido no Metricool).
- **Afeta os dois canais:** as produções de amanhã (Geladeira e Quem Venceria?) também precisam de voz. Os Shorts já
  agendados (até 27/12) não dependem disso.
- **O que o dono precisa fazer:** recarregar ou ampliar o plano da ElevenLabs. O vídeo longo precisa de ~7 mil créditos;
  os Shorts do dia, ~3 a 4 mil (estimativa). A chave atual não tem permissão para ler a cota, então não consegui ver a
  data de renovação (workflow `elevenlabs-quota.yml` criado para isso).
- **Retomada automática:** uma tarefa volta a esta sessão em **25/12 às 10:00** e dispara o render de novo. Com créditos,
  o vídeo fica pronto em ~40 min e vai para sábado 26/12 16:00. Para caber no sábado, os créditos precisam voltar até
  ~sábado 13:00.

## O que ficou pronto
- **Tema:** "Os animais que fazem a onça fugir" (1º da fila "Vídeo longo semanal" de topics-hootzip.md).
- **Roteiro** `cartoon/duels/qvl01-animais-que-fazem-a-onca-fugir.json`: 89 falas, 1.067 palavras, ~10 min estimados
  (8–12 min pedidos). Gancho nos primeiros segundos (a onça presa na árvore pelas queixadas: "Já faz quase DEZ horas"),
  5 capítulos em contagem regressiva + veredito; Corujão traz os fatos, Zeca aposta errado (elefante "escondido",
  o lanche perdido); os bichos falam e FAZEM as ações (andam, pulam, nadam, cercam, sobem na árvore); cartões com números e
  fonte na tela; veredito claro (entre os bichos: o bando de queixadas; reviravolta: quem mais faz a onça mudar de caminho
  somos nós); 1 fala ao público no fim (Zeca pergunta que bicho brasileiro a pessoa poria no torneio da semana que vem,
  o próximo da fila; a última fala ao público foi no qv08).
- **Desenho novo:** ariranha (`design_duel.otter`: nadando, de pé em alerta, respingos, boca que mexe com a voz), conferida
  em folha PNG; checagem de boca (TALK) ok para todos os bichos e os apresentadores usados.
- **Renderizador horizontal** `cartoon/long2d.py` + `.github/workflows/longvideo.yml` (1920x1080, 24 fps): estúdio largo,
  habitats do Pantanal (campo, rio, árvore, mata, noite com armadilha fotográfica), cartões laterais, capítulos,
  minutagem do YouTube (`_chapters.txt`), grade de 10 em 10 s e as 3 miniaturas. Documentado na seção do Quem Venceria?
  do CLAUDE.md. QA local com timeline estimada: os 95 planos conferidos em folhas (corrigidos: textos dos telões cortados
  nos closes, placa cortada no plano dos dois, cartão em cima da placa, bichos sobrepostos, risco do sol).
  Falta o QA do vídeo final (com vozes reais): grade, quadros inteiros, boca, duração, áudio.
- **Vozes que retomam:** `voices.py` agora pula a fala que já tem MP3 e o workflow guarda as falas pagas em
  `<slug>_voices_partial.tgz` quando para (nesta 1ª tentativa as falas pagas antes do erro se perderam: o recurso foi
  criado depois).
- **3 miniaturas** (1280x720, legíveis pequenas, pupilas visíveis): A = onça com medo na árvore + bando, "ONÇA COM MEDO?";
  B = muda só o bicho em destaque (uma queixada grande); C = muda só o texto ("QUASE 10H NA ÁRVORE").
  O "Testar e comparar" precisa do Chrome do dono: esta sessão não tem Chrome; fica para o agente de Insights do QV no dia
  em que o vídeo sair.

## Fatos e fontes (todos no JSON, campo "sources")
- Onça: maior felino das Américas; mordida mais forte dos felinos para o tamanho; sumiu de quase 50% da área histórica;
  quase ameaçada (UICN); Brasil com a maior população (Panthera).
- Marca território com xixi, cheiro do rosto e arranhões (San Diego Zoo Wildlife Alliance).
- 13 anos no Pantanal: 167 encontros entre onças; 24,5% conflito, 36,5% neutros, 38,9% amigáveis; amizades sobretudo
  entre parentes machos (Boron et al., Animal Behaviour, via BBC Discover Wildlife).
- Tamanduá-bandeira: 1,8–2,4 m com o rabo, 27–45 kg, fica de pé e usa as garras (Smithsonian); até 30 mil formigas e
  cupins/dia, língua ~50 cm, pode afastar pumas e onças (BBC Wildlife); onça macho do Pantanal ~100 kg (ADW); Aquidauana
  2017, a onça deitou atrás do tamanduá e não atacou, especialistas discordam do porquê (Nat Geo Brasil).
- Ariranha: até ~1,8 m (BBC Wildlife); famílias de 5 a 8 (ADW); "onça d'água" para alguns povos indígenas, uma ariranha
  fez duas onças jovens recuarem em ~15 min (out/2017), fora d'água é vulnerável, uma onça caçou ariranha em terra na
  Amazônia (Panthera, 2018); uma família expulsou outra onça no rio São Lourenço (National Geographic, 2018).
- Queixadas: 25–40 kg, frutos e sementes (Ultimate Ungulate); bandos de 10 a mais de 300; 3 cercos a onças no Refúgio
  Ecológico Caiman; onça e filhote quase 10 h na árvore; presa largada ~22 h (Rampim et al. 2020, Acta Ethologica).
- Pessoas: 87 câmeras, 8.717 noites, só 13% de horários em comum onde há muita gente (Figel et al. 2021, Journal of
  Mammalogy, Colômbia).

## Pronto para agendar (quando o vídeo existir)
- Metricool blogId 8409914, **26/12/2026 16:00** America/Sao_Paulo (livre nas duas marcas em 24/12; conferir de novo),
  youtube, type video, privacy public, FILM_ANIMATION, madeForKids false, isAiGeneratedContent false,
  videoThumbnailUrl = `.../releases/download/qvl01-animais-que-fazem-a-onca-fugir/qvl01-animais-que-fazem-a-onca-fugir_thumb_a.jpg`.
- **Título (93 caracteres):** Os 5 animais que fazem a onça-pintada fugir (um deles deixou a onça quase 10 horas na árvore)
  (estrutura nova, não é "A vs B: quem venceria?"; o "quase 10 horas" é o que o estudo diz).
- **Descrição:**
  > O que faz a onça-pintada, o maior felino das Américas, mudar de caminho? O Prof. Corujão e o Zeca contam 5 casos com o que a ciência registrou no Pantanal e além.
  >
  > (capítulos do `_chapters.txt`, começando em 00:00)
  >
  > Fontes: Rampim et al. (2020), Acta Ethologica 23:45–48; Figel et al. (2021), Journal of Mammalogy 102(1):333–345; Boron et al., Animal Behaviour (estudo de 13 anos no Pantanal, via BBC Discover Wildlife); Panthera (About Jaguars; blog "Otters gang up on a jaguar", 2018); National Geographic (2018) e National Geographic Brasil (2018); Smithsonian's National Zoo; BBC Wildlife; Animal Diversity Web; Ultimate Ungulate; San Diego Zoo Wildlife Alliance.
  >
  > Personagens e animação originais; vozes geradas por IA.
  >
  > #quemvenceria #animais #oncapintada
- **1º comentário:** "Você já tinha ouvido falar de ariranha encarando onça? Dos cinco, qual mais te surpreendeu, e por quê?"
- Tags: onça-pintada, quem venceria, animais do pantanal, queixada, ariranha, tamanduá-bandeira.

## Conformidade
- Título único, promete só o que o vídeo mostra; sem marcas, sem pessoas reais (a "pessoa" do capítulo 1 aparece só como
  armadilha fotográfica e dados); sem sangue nem bicho machucado (os cercos são mostrados como ameaça e recuo); a frase
  "na natureza, às vezes um ganha, às vezes ganha o outro" evita apresentar a onça como vilã.
- Sem Chrome nesta sessão: sem "Testar e comparar", sem "Vídeo relacionado" nos Shorts (PONTE SHORTS -> LONGO, depois que
  o longo sair) e sem sino do Studio.

## Atualização do Supervisor (24/12 19:50) — LEIA ANTES DE DISPARAR QUALQUER COISA
- O vídeo **já foi renderizado**: o `longvideo` run 51644799289 (24/12 15:34–15:41, disparado da conversa principal depois da recarga
  da ElevenLabs) terminou com sucesso, com vozes, 8 partes e montagem. O release já tem `_pt.mp4` (120 MB), `_grid.jpg`, `_thumb_a/b/c.jpg`,
  `_chapters.txt`, `_timeline.json`, `_mix.wav` e `_voices.txt`. O `_voices_partial.tgz` **não existe mais**.
- **NÃO disparar o `longvideo` de novo sem `audio_from`**: sem o tgz parcial, ele pagaria TODAS as vozes outra vez (nunca pagar TTS duas
  vezes). Se precisar de re-render, use `-f "inputs[audio_from]=qvl01-animais-que-fazem-a-onca-fugir/qvl01-animais-que-fazem-a-onca-fugir"`.
- QA do Supervisor: 1920x1080, áudio −16,4 dB, sem tela preta (blackdetect 0), grade ok (Corujão, Zeca, onças, tamanduá, ariranhas,
  queixadas, cartões com números, textos em português), miniatura A legível ("ONÇA COM MEDO?"). **Único problema: duração de 7:57
  (477 s), abaixo da faixa de 8–12 min.** Capítulos: 00:00 Abertura · 00:44 Nº 5 · 01:47 Nº 4 · 03:13 Nº 3 · 04:46 Nº 2 · 06:19 Nº 1 · 07:14 Veredito.
- Ainda **não está agendado** (26/12 16:00 continua livre nas duas marcas). A decisão sobre os 7:57 foi para o resumo das 20:40.

## Atualização 25/12/2026 10:35 (retomada automática) — AGENDADO
- **Agendado no Metricool para sábado 26/12/2026 às 16:00** (post 485542113, vídeo público, FILM_ANIMATION, madeForKids false,
  isAiGeneratedContent false, miniatura A, título/descrição/1º comentário deste relatório, capítulos do `_chapters.txt`).
  26/12 15:00–17:00 estava vazio nas duas marcas.
- **Duração: 8:04 (484,6 s).** Sem resposta do dono à escolha (a)/(b), segui a opção (b) recomendada pelo Supervisor, porque dava
  tempo com folga e não custa voz: tela final de 12 s ("Obrigado por assistir! Fontes de cada fato na descrição") com a trilha por
  baixo. Ela também dá espaço para os elementos da tela final do YouTube. Re-render com `audio_from` (0 créditos da ElevenLabs).
- **Incidente e correção:** no 1º re-render, o `_voices.txt` vazio fez o `gh release upload --clobber` falhar depois de apagar o
  `_pt.mp4` e o `_mix.wav` do release. O mix pago foi recuperado do artefato `aud` do workflow (`audio_from=run:<id>`, nova opção)
  e o release está completo de novo. O `longvideo.yml` agora: sobe só arquivos não vazios, guarda o vídeo final também como
  artefato, e PARA (em vez de pagar voz) quando o release tem a timeline mas não o mix. Uma parte do render travou (runner preso)
  e foi cancelada e refeita só ela.
- **QA (vídeo final baixado):** 1920x1080, h264 + aac, 8:04, áudio médio −16,4 dB, 0 trechos pretos, grade de 10 em 10 s ok (Corujão,
  Zeca, onças, tamanduá, ariranhas, queixadas, cartões com fonte, tudo em português), 6 quadros seguidos de uma fala do Corujão em
  close com o bico abrindo e fechando, tela final inteira, 3 miniaturas legíveis pequenas.
- **Pendente (precisa do Chrome do dono):** "Testar e comparar" com as 3 miniaturas e o "Vídeo relacionado" nos Shorts novos
  (PONTE SHORTS -> LONGO) a partir de sábado; ficam para o agente de Insights do QV. Créditos da ElevenLabs: nenhum gasto nesta
  retomada (saldo não lido).
