# 2026-12-25 — Geladeira da Vó: especial novo "A Ceia da Vó" (vídeo longo, sem trechos de Shorts)

## Resultado
- **Agendado no Metricool** (marca 8422245, id 486080624): **sábado 26/12/2026 19:30**, YouTube, vídeo, público, COMEDY,
  madeForKids false, isAiGeneratedContent false. Título: **"A Ceia da Vó: o peru sumiu uma hora antes da meia-noite (especial de
  Natal)"** (75 caracteres). Miniatura = `_thumb_a`. Descrição: diz que é história NOVA, que não saiu nos Shorts, 8 capítulos
  (1º em 00:00), "Personagens e animação originais; vozes geradas por IA.", #geladeiradavo #humor #natal. 1º comentário: "Na ceia
  da sua família, qual é a coisa que não pode faltar de jeito nenhum na mesa?" (diferente da pergunta do Ovo no fim do vídeo).
- Conferido antes: 26/12 18:30–20:30 sem nenhum post nas duas marcas (a Geladeira só tem o Short das 21:00; o Quem Venceria? nada
  nessa janela). O rascunho de 27/12 16:00 ("Natal na casa da vó", uuid 591704065165052451) **continua rascunho**.
- **Release `especial-ceia-da-vo`:** `_pt.mp4` (1920x1080, **8:38**), `_grid.jpg`, `_thumb_a/b/c.jpg`, `_chapters.txt`,
  `_timeline.json`, `_mix.wav`.

## A história (toda nova; nenhum trecho, cena ou fala de Short)
- **Gancho (0–15 s):** 23:00, a vó e a neta abrem a geladeira para esquentar o peru: a travessa está vazia. "CADÊ O MEU PERUUU?!"
  aos 11 s.
- **Investigação:** a neta vira detetive ("ninguém sai desta cozinha"); dentro da geladeira o Pote desconfia do Pudim (que quer ser a
  estrela) e o Pavê viu alguém pingando molho. Suspeitos: o neto (molho na camiseta: lambeu a colher), a Tia (sacola com 15 potes
  da vó "pra levar a sobra"), o Frangão. A trilha de molho leva à sala; o pisca-pisca é testemunha; o Frangão está escondido atrás do
  presente, sentado na travessa do peru.
- **Reviravolta 1:** ninguém roubou o peru: ele saiu andando sozinho ("guarda o meu lugar"). Todos acham que ele fugiu do forno.
- **Reviravolta 2:** a trilha acaba no guarda-roupa da vó (que mente muito mal). Lá dentro, o peru enrolado na **toalha bordada do
  primeiro Natal da vó com o vô**, que ela tinha perdido: "a senhora disse que sem ela não parecia Natal. Então eu vim buscar."
- **Clímax:** faltam 3 minutos, corrida pela casa, a toalha na mesa, o suco de uva "escondido da Tia" chega à mesa, 12 badaladas,
  fogos na janela e todos dão Feliz Natal (família e geladeira). Fecha levando à parte 13 ("e a coxa do peru?") e o Ovo pergunta a
  quem assiste "desconfiou de quem?" (PÚBLICO NA HISTÓRIA, 1 vez). Cartão final "CONTINUA NOS SHORTS — Férias na casa da vó".
- Callbacks como lembrança (quem não viu entende): o Frangão vestido de peru, o suco "ESCONDER DA TIA", o Ovo com medo do escuro, o
  Pavê sem leite, o celular com 2%, o peru que "chegou achando que era convidado". Humor limpo, sem marcas nem pessoas reais.

## Animação (renderizador novo)
- `cartoon/especial16.py` desenha a Geladeira direto em 16:9 com o elenco v2 aprovado e os cenários dos Shorts (cozinha com mesa
  de Natal, sala com árvore e pisca-pisca, quarto da vó, geladeira alargada), janela de noite com fogos, relógio da contagem no canto,
  cartões de capítulo, várias pessoas se mexendo no mesmo quadro (entram, saem correndo, apontam, abraçam, tremem, porta do guarda-roupa
  abre). Roteiro como dado: `cartoon/especial/build_ceia.py` -> `especial-ceia-da-vo.json`. Workflow `especial16.yml` (vozes 1 vez,
  8 partes em paralelo). Documentado na seção da Geladeira do CLAUDE.md. `design_cast.guarda` ganhou "|2" (portas abertas sem o bilhete).

## QA
- Antes de pagar voz: tempo estimado + quadros de TODAS as falas olhados em folhas de contato; corrigi enquadramentos (planos a dois
  em que um sumia, cabeças na frente do close, netos atrás da mesa, toalha cobrindo o rosto do peru, saídas durante a própria fala).
  `check`: quem fala aparece em todas as falas.
- Vídeo final: grade a cada 10 s; quadros cheios do gancho, das 2 reviravoltas, da meia-noite e do fim; blackdetect 0, silencedetect
  (-50 dB/1,5 s) 0; 8:38.
- **1 correção depois do 1º render:** a boca abria pouco nas falas com pausas (Frangão); troquei a normalização do lip-sync e
  re-renderizei com as vozes já pagas (`audio_from`, nenhuma voz paga de novo). Conferido em 6 quadros a 0,1 s (vó e Frangão abrem e
  fecham).
- variety_check no roteiro inteiro: só o FAIL da regra de Shorts "máx. 4 vozes" (o especial tem 15; por capítulo são 4–6) e 4 avisos
  de verbo sem ação que não são ação na tela ("segura a porta" como pedido, "escondido", "levou" negado).

## Miniaturas (MINIATURA EM TESTE)
A = a vó grande, assustada na porta da geladeira, travessa vazia ao lado + "CADÊ O PERU?!"; B = muda só o rosto (a neta em vez da
vó); C = muda só o texto ("O PERU SUMIU!"). Tudo o que aparece está no vídeo (é o gancho). Pupilas visíveis.
O "Testar e comparar" precisa do Chrome do dono: fica para o agente de Insights da Geladeira no sábado à noite/domingo
(B e C: .../releases/download/especial-ceia-da-vo/especial-ceia-da-vo_thumb_b.jpg e `_thumb_c.jpg`).

## Créditos ElevenLabs
Saldo não lido (o log não mostra). O especial usou ~5,1 mil caracteres de fala (+ tags de emoção), ~6–7 mil créditos, uma vez só.
A renovação do plano é em 27/12.

## Pendente
- PONTE SHORTS -> LONGO: depois de 26/12 19:30, "Vídeo relacionado" dos Shorts novos = este especial; playlist "A Ceia da Vó" e
  seção na página do canal (Chrome do dono: Insights/revisão semanal).
- Painel: não reexportei studio/events nesta tarefa (evento nº 92 está em events.csv).

## Precisa do dono:
- **O domingo 27/12 16:00 (vaga do longo semanal) fica vazio?** O rascunho "Natal na casa da vó" é coletânea de Shorts e não pode
  mais sair (regra de 25/12). Recomendo deixar 27/12 sem longo e voltar no domingo 03/01 com outro especial novo, feito do mesmo
  jeito (já há renderizador). Se não responder: nada sai em 27/12 16:00 e o rascunho continua rascunho.
