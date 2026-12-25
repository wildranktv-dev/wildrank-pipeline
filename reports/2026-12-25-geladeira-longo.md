# 2026-12-25 — Geladeira da Vó: vídeo longo semanal "Natal na casa da vó"

## Resultado
- **Agendado no Metricool** (marca 8422245, id 485550427): **domingo 27/12/2026 16:00**, YouTube, vídeo, público, COMEDY,
  madeForKids false. Título: **"Natal na casa da vó: 47 fotos, um pisca-pisca meio aceso e 10 histórias da família"** (83 caracteres;
  estrutura diferente da coletânea da Ceia; "natal na casa da vó" no começo para a busca). Miniatura = `_thumb_a`. Descrição com o que é
  novo, 12 capítulos (1º em 00:00), "Personagens e animação originais; vozes geradas por IA." e #geladeiradavo #humor #natal.
  1º comentário: pergunta ao público (qual das situações aconteceu no Natal da família), diferente da pergunta do final do vídeo.
- Conferido antes: 27/12 16:00 livre na Geladeira (só Shorts 12:00/18:00/21:00) e no Quem Venceria? (nenhum post entre 15:00 e 17:00).
- **Release `natal-na-casa-da-vo`:** `natal-na-casa-da-vo.mp4` (1920x1080, **10:48**), `_chapters.txt`, `_grid.jpg`, `_thumb_a/b/c.jpg`.

## Episódios usados (nenhum está em outro longo; nenhum capítulo da Ceia)
Em ordem de dias (o calendário da cena muda de 20 a 26/12): ep52 pisca-pisca, ep47 panetone repassado, ep50 pão de ontem,
ep55 esconderijo dos presentes, ep58 foto da família, ep59 Vó Raiz x Vó Moderna parte 1, ep62 pudim antes da meia-noite,
ep60 papel de presente, ep63 último pedaço de pavê (sai hoje 12:00), ep66 tribunal da uva-passa (sai 26/12 12:00). Todos
públicos (ou agendados) antes de domingo.

## O que tem de novo em relação aos Shorts (não é colagem)
- Fio da história novo: a vó, a neta e o neto passam **as fotos do Natal no celular da vó** e cada foto vira um episódio.
- **Abertura nova** (28 s, sala; abre com a vó e a neta), **9 cenas-ponte** (5–9 s; a família e o Celular reagem à foto e chamam a
  próxima), **cartões "FOTO N"** com o personagem do episódio, e **final extra** só do longo (~42 s): a foto nova da família no
  temporizador, o pisca-pisca virado pro lado errado, a vó de olho fechado; o Celular faz UMA pergunta ao público dentro da história
  (PÚBLICO NA HISTÓRIA). Cartão final "CONTINUA... Férias na casa da vó" (6 s, para a tela final do YouTube).
- Moldura na cozinha desenhada (sem tarjas pretas): lista "NATAL DA VÓ" na parede com a história da vez circulada e as anteriores
  ticadas; o calendário mostra o dia de cada história (novo no `longform.py`: campo `day` por trecho).
- Cartões finais próprios dos Shorts cortados. 31 falas novas (vozes do cast.json); nenhuma fala antiga paga de novo.

## QA
- Grades das 11 cenas novas olhadas. **1 correção:** na abertura e no final a ação `ir_ate` levava a neta para trás do neto e ela
  sumia nas próprias falas; tirei a ação e re-renderizei as 2 cenas com `reuse_audio=true` (sem voz nova). Conferido em quadro cheio.
- Vídeo final: grade a cada 10 s e 6 quadros cheios (abertura, cartão, episódio, ponte, final, cartão final); blackdetect: 0 quadros
  pretos; silencedetect (-50 dB/1 s): nenhum silêncio; 10:48, dentro de 8–15 min.
- Miniaturas (MINIATURA EM TESTE), cada uma muda UMA coisa em relação à A: **A** = vó brava em destaque + presente pequeno + "NÃO
  RASGA!"; **B** = muda só o destaque (o presente assustado grande, vó pequena); **C** = muda só o texto ("NATAL DA VÓ"). Pupilas
  visíveis, legíveis em 320 px. "Não rasga" é fala real do vídeo (Foto 8).
- variety_check nas cenas novas: nenhum FAIL (só avisos de série de Shorts: "sala" seguida, vó com a última fala nas pontes).

## Ferramenta
- `cartoon/longform.py`: calendário por trecho (`day`) e miniatura genérica (`main`/`side` com qualquer personagem). Cenas novas em
  `cartoon/longform/natal/*.json`; manifesto `cartoon/longform/natal.json`. O `longform2d.yml` rodou sem mudança.

## Créditos ElevenLabs
Saldo não lido (o log do render não mostra). As 31 falas novas custaram ~2 mil caracteres. Ontem havia ~55 mil livres até a
renovação de 27/12; com o gasto de hoje dos dois canais deve continuar bem acima de 15 mil.

## Pendente (precisa do Chrome do dono)
- **"Testar e comparar" das 3 miniaturas**: esta tarefa rodou na nuvem, sem o Chrome. Fica para o agente de Insights da Geladeira
  subir `_thumb_b` e `_thumb_c` no domingo 27/12, depois que o vídeo sair:
  https://github.com/wildranktv-dev/wildrank-pipeline/releases/download/natal-na-casa-da-vo/natal-na-casa-da-vo_thumb_b.jpg e `_thumb_c.jpg`.
- PONTE SHORTS -> LONGO: a partir de 27/12 16:00 o "Vídeo relacionado" dos Shorts novos pode ser este longo (ou o da Ceia, até lá);
  playlist "Natal na casa da vó" e seção na página do canal (Chrome).
- Painel (dashboard): não reexportei studio/events nesta tarefa (evento nº 89 já está em events.csv).

## Precisa do dono:
- Nada para decidir. (Se não responder, nada muda: o vídeo sai domingo 16:00 e o teste de miniaturas fica com o agente de Insights.)
