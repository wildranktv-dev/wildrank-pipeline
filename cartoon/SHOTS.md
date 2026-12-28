# Geladeira da Vó — estilo 2D v2: como um episódio vira vídeo

Aprovado pelo dono em 11/12/2026 ("Pode seguir assim! Tudo novo segue nesse estilo agora"). Todo episódio novo é
renderizado por `cartoon/render2d.py` via o workflow `episode2d.yml`. O 3D (`fridge3d.py`, `episode3d.yml`) está
aposentado para episódios novos.

Referências aprovadas: `ep23-controle-remoto` (sala) e `ep24-ceia-parte1` (geladeira + cozinha), ambos dirigidos à mão
(`episode_v2.py`, `episode_fridge.py`). O `render2d.py` faz a mesma linguagem automaticamente.

## O JSON do episódio (cartoon/episodes/<slug>.json)
Campos de sempre (slug, title, arc, part, ending, scene, star, characters, lines com tone), mais:
- `thesis`: 2 linhas curtas na tela nos primeiros 6 s (a verdade universal / o gancho), ex.
  `["TODO NETO QUE ABRE", "A GELADEIRA FAZ ISSO:"]`.
- `looks` (28/12/2026, opcional): `{"garrafa": "refri"}` desenha um personagem com outro desenho aprovado só neste episódio (mantém a voz e a timeline; ex.: a Garrafa, que é o suco de uva, como a garrafa de refri sem marca).
- `scene`: `fridge` (geladeira por dentro), `sala` (sala da vó), `quarto` (quarto da vó, 22/12/2026: lugares `c l r front cama`) ou `cozinha` (cozinha, vista de fora da geladeira).
- `cast`: onde cada um fica. Lugares:
  - fridge: `top_l top_c top_r` (prateleira de cima), `mid_l mid_c mid_r` (meio), `bot_l bot_c bot_r` (de baixo);
  - sala: `sofa_l sofa_c sofa_r floor_l floor_c floor_r back`;
  - cozinha: `c l r front`.
  Um personagem pode morar em outra cena com prefixo, ex. `"vo": {"at": "cozinha:c"}`: quando ele fala, a câmera
  corta para lá. Vó/neto numa cena de geladeira com a porta aberta aparecem como o rosto gigante na porta (POV).
  `size` opcional (padrão ~0.47 alimentos, 0.75 vó, 0.72 neto).
- `card` (opcional, finais `gancho` de capítulo): `{"title": "CEIA DA VÓ", "sub": "...", "items": ["", "????"]}`
  mostra uma lista colada na porta com o 1º nome escondido; sem `card`, o `gancho` termina com "CONTINUA...".
- Eventos: `{"event": "door", "dur": 1.2, "stay_open": true}` (luz invade, rosto na porta, todos congelam),
  `{"event": "close", "dur": 1.0}` (escuro), `{"event": "turn", "target": "x"}` (todos se viram para x), outros
  eventos viram um plano de reação com "whoosh".

## Decupagem automática (um plano por fala)
O renderer escolhe a câmera de cada fala pelo `tone`:
- 1ª fala: plano geral com aproximação; gritos/sustos (shouts, screaming, gasps, offended): close extremo com
  tremor e impacto; `dramatically`: contra-plongée com raios e brilho; `whispers`/`mischievously`: close com
  aproximação; `excited`: o personagem pula, confete e "boing"; os demais alternam close / médio / plongée e, a
  cada 3 falas, um plano a dois com quem falou antes.
- Boca abre com a voz, corpo estica e encolhe, sombra no chão/prateleira, cenário "fervendo" (traço a mão).
- Sons: zumbido da geladeira / relógio da sala / ambiente da cozinha, whoosh nos cortes, porta, batida no escuro,
  coração (fx `heart`), e um final sonoro pelo tipo de final (gancho = "tan tan TAAAN", plano_falha/confissão =
  trombone triste, os outros = "plim").

## Sobrescrever um plano
Qualquer fala ou evento aceita `"shot": {...}`:
- `cam`: `wide`, `group`, `medium`, `close`, `xclose`, `low`, `high`, `two` (com `on2`), `pov`;
- `on`: em quem a câmera foca; `move`: `push`, `pull`, `pan`, `still`;
- `fx`: lista com `shake`, `rays`, `confetti`, `heart`, `phone` (vó/neto ao telefone), `light`, `dark`, `whoosh`;
- `react`: humor de quem não fala, ex. `{"tomate": "scared"}` (humores: neutral, happy, excited, sad, scared, shout,
  sneaky, sarcastic, nervous, dramatic, love, dead);
- `anim`: `{"nome": "jump" | "run_in" | "shake" | "fall"}`; `scene`: forçar outra cena.
Use poucas sobrescritas: a decupagem automática já alterna os planos. Use-as para a reviravolta e o final.

## Ações: o desenho faz o que a fala diz (dono, 16/12/2026)
Referência: o Short da Rafaella Tuma que o dono mandou (youtube.com/shorts/nAzhC3dWf84). Lá, cada frase vira uma ação:
o personagem entra deslizando e encosta no outro, sai andando, a ameaça entra pela lateral e se debruça, a vítima grita e
recua, há abraço e braço no ombro. Toda fala que descreve ou pede uma ação ganha `"acao"` (um objeto ou uma lista);
`quem` é quem fala, se omitido. A posição continua nas falas seguintes até outra ação mudar (quem se escondeu fica
escondido; a mão continua dada até `soltar`/`flagra`).
- `{"tipo": "esconder", "quem": "garrafa", "atras": "pote"}`: pula para trás do outro; quando fala, espia pelo lado e
  fala de lá. Se quem o escondia for levado ou sair, ele fica exposto (e assustado).
- `aparecer` / `voltar`: sai do esconderijo, volta ao lugar.
- `{"tipo": "segurar_mao", "quem": "tomate", "com": "ovo"}`: anda até o outro, os braços se encontram e as mãos se
  apertam. `abracar` (com `com`): abraço. `soltar`: os dois pulam para longe.
- `{"tipo": "ameacar", "quem": "x", "alvo": "y"}`: desliza até o outro e se debruça; o alvo recua assustado.
- `ir_ate` (alvo = personagem ou lugar da cena), `apontar` (alvo = personagem: o braço aponta).
- `entrar` (`de`: esquerda/direita; fica invisível até essa fala), `sair` (`para`), `levar` (a mão da vó desce e leva).
- `pular`, `tremer`, `cair`: ação do corpo só naquela fala.
- `{"tipo": "diminuir", "quem": "bolo", "por": "neto"}`: `por` (vo ou neto) se debruça no canto, estica o braço e leva um pedaço; o `bolo` fica menor
  (inteiro, metade, tira, migalha) até o fim. Elenco: `"hang": true` = pendurado (sem sombra no chão); `"shot": {"zoom": 0.8}` aproxima a câmera.
- `abrir` / `fechar` (`quem`: `guarda`): abre as portas do guarda-roupa (casacos e bilhete da vó dentro) até `fechar`; na `sacola`, mostra o presente escondido em cima.
- `luz` (clarão), `flagra` (clarão + todo mundo se solta assustado, ex.: estavam de mãos dadas e a porta abriu), `apagar`.
Ações entre dois personagens colocam a câmera num plano a dois automaticamente (se a fala não tiver `"shot"` com `cam`).
O `variety_check.py` avisa quando uma fala tem verbo de ação ("esconde", "atrás de", "segura", "mão", "sai", "pega"...)
sem `acao`, e reprova tipos desconhecidos. QA: na grade, conferir que a ação aparece (a mão dada, o escondido espiando).

## Personagem novo (regra do dono: toda voz tem corpo)
1. Desenhe a função em `cartoon/design_b.py` no estilo v2 (olhos saltados com pálpebra pesada e pupila pequena,
   boca extrema, corpo que entorta, braços de macarrão com dedinhos, sombreado a grafite), com 3 expressões
   (uma calma, uma de grito/susto, uma do jeito dele). Assinatura `nome(c, x, yb, s, expr, seed)`; use
   `face(...)` para os rostos padrão.
2. Registre em `episode_v2.FN`/`NAMES` e o mapa de humores em `render2d.MOODS`.
3. Teste numa folha (PNG) antes de renderizar, olhe a folha, e só então use no episódio.
4. Depois do 1º render, grave a voz escolhida em `cartoon/cast.json` (`voice_name`, do `<slug>_voices.txt`).

## Render e QA
- `python cartoon/variety_check.py cartoon/episodes/<slug>.json` (nunca renderizar um FAIL).
- Dispatch: `gh api -X POST repos/wildranktv-dev/wildrank-pipeline/actions/workflows/episode2d.yml/dispatches
  -f ref=main -f inputs[episode]=cartoon/episodes/<slug>.json -f inputs[release]=<slug>` (~5–8 min).
  Re-render sem pagar voz de novo: `-f inputs[reuse_audio]=true`.
- Release: `<slug>_2d.mp4` e `<slug>_grid.jpg` (um quadro a cada 2 s). QA: baixe e olhe a grade E alguns quadros em
  tamanho cheio: cada fala mostra quem fala, nada cortado, legenda inteira, sem tela vazia, áudio presente, ≤ 60 s.
  Se um plano ficar ruim, corrija com `"shot"` naquela fala e re-renderize com `reuse_audio=true`.
- Teste local rápido: `python cartoon/render2d.py <ep.json> <timeline.json> <mix.wav> /tmp/out.mp4` (~1 min).
