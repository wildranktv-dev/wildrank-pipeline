# 2026-12-24 — Geladeira da Vó: vídeo longo "A Ceia da Vó — o arco completo"

## Resultado
- **Agendado no Metricool** (marca 8422245, id 484237052): **25/12/2026 16:00**, YouTube, vídeo, público, COMEDY,
  madeForKids false. Título: **"A Ceia da Vó — o arco completo, com cenas novas e final extra"** (sem "todas as partes").
  Miniatura = `_thumb_a`. Descrição com o que é novo, 15 capítulos com tempo (1º em 00:00), "Personagens e animação
  originais; vozes geradas por IA." e #geladeiradavo #humor #natal. 1º comentário: pergunta ao público (quem é o Pavê, o
  Peru e a Tia da sua ceia).
- Conferido antes: 25/12 tem Geladeira 12:00/18:00/21:00 e Quem Venceria? 12:02/18:02; 16:00 estava livre nos dois canais.
- **Release `ceia-arco-completo`:** `ceia-arco-completo.mp4` (1920x1080, 24 fps, **11:40**), `_chapters.txt`, `_grid.jpg`,
  `_thumb_a/b/c.jpg` (1280x720).

## O que tem de novo em relação aos Shorts (não é colagem)
- Os capítulos verticais ficam numa moldura sobre uma **cozinha desenhada** no mesmo traço (sem tarjas pretas): à esquerda a
  lista da vó na parede com o capítulo da vez circulado e os anteriores ticados; à direita a janela, o pisca-pisca que pisca e o
  calendário; embaixo a mesa de Natal.
- **Abertura nova** (26 s): a neta pede "Vó, conta de novo!", o neto resume, a vó: "a ceia... é AQUI!".
- **Cartão "PARTE N — título"** antes de cada capítulo, com o personagem do capítulo desenhado.
- **10 cenas-ponte novas** (5–9 s cada): reações dos netos/vó na mesa e dos moradores da geladeira ao que acabou de acontecer.
- **Parte 10 refeita como cena nova** "Vem mais gente" (~20 s): a vó ao telefone com a Tia (25 pessoas, "traz o SEU peru"),
  o Peru e o Pudim reagem.
- **Final extra** que só existe no longo (36 s): o pavê finalmente ganhou leite; "é pavê ou pacomê?"; foto da família.
- Cartão final "CONTINUA... Férias na casa da vó" (6 s, serve para a tela final do YouTube).
- Os cartões finais próprios de cada Short ("CONTINUA...", "AMANHÃ: ...", a lista da porta) foram cortados.
- 33 falas novas, vozes do cast.json (ElevenLabs v3); nenhuma fala antiga foi paga de novo (a abertura foi re-renderizada
  com reuse_audio para a neta aparecer na 1ª fala).

## Capítulos usados (versões que foram ao ar)
1 ep24, 2 ep27, 3 ep30, 4 ep33, 5 ep36, 6 ep39, 7 ep42, 8 ep45, 9 ep48, 11 **ep54b**, 12 **ep57b**, 13 ep61 = 12 capítulos.
**A parte 10 (ep51) ficou de fora** porque o dono a deixou PRIVADA em 22/12 (508 views, abaixo de 1 mil); o buraco é coberto
pela cena nova "Vem mais gente", marcada como "cena nova" no cartão e na descrição.

## QA
- Grade a cada 10 s olhada; quadros cheios conferidos (abertura, parte 10 nova, final, cartão final): quem fala aparece,
  legendas inteiras, sem quadro preto (blackdetect: 0), áudio contínuo (silencedetect -50 dB/1 s: nenhum trecho), 11:40 dentro
  de 8–12 min. Grades de todas as cenas novas conferidas; 1 correção (abertura: a neta ficava atrás da mesa na 1ª fala).
- Observação: no final extra, em 2 planos o cabelo do neto (em primeiro plano) cobre um canto do quadro; o Pavê e quem fala
  continuam visíveis. Não refiz.
- Miniaturas: A = vó em destaque + "A CEIA DA VÓ"; B = muda só o destaque (o Peru); C = muda só o texto ("OUTRO PERU?!",
  fala que está no vídeo, parte 10). Pupilas visíveis, legíveis pequenas.

## Pendente (precisa do Chrome do dono)
- **"Testar e comparar" das 3 miniaturas no Studio**: esta tarefa rodou na nuvem, sem o Chrome. Fica para o agente de
  Insights da Geladeira (16:47) subir `_thumb_b` e `_thumb_c` junto com a `_thumb_a` depois que o vídeo sair (25/12 16:00):
  https://github.com/wildranktv-dev/wildrank-pipeline/releases/download/ceia-arco-completo/ceia-arco-completo_thumb_b.jpg e `_thumb_c.jpg`.
- PONTE SHORTS -> LONGO: depois de 25/12 16:00, os Shorts novos ganham este vídeo como "Vídeo relacionado"; e o longo vai para o
  topo da página do canal e numa playlist "A Ceia da Vó" (Chrome).
- Painel (dashboard): não reexportei studio/events nesta tarefa; a próxima produção faz (evento nº 84 já está em events.csv).

## Ferramenta nova (reutilizável)
`cartoon/longform.py` (moldura, lista, cartões, cortes, capítulos, miniaturas) + `.github/workflows/longform2d.yml`
(entrada: manifesto JSON, ex. `cartoon/longform/ceia.json`). Cenas novas: `cartoon/longform/ceia/*.json`, renderizadas pelo
`episode2d.yml`; ficam fora de `cartoon/episodes/` para não entrarem no variety_check dos Shorts. As pontes de geladeira usam
`abertura_sem_gente` (são reações de 5–9 s dentro do longo; o longo abre com a vó e os netos). O longo semanal de domingo pode
usar o mesmo caminho.
