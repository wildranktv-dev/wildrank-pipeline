# Geladeira da Vó — fila de episódios (POV, 30–45 s, humor limpo para a família)
Elenco fixo: Pote de Sorvete (é feijão), Ovo (medroso), Refri (agitado), Limão (ranzinza), Pudim (diva), Tomate,
Manteiga; a Vó só aparece pela voz. Bordão: "Eu sou feijão!".


> 11/12/2026 (dono): episódios repetitivos (o final era sempre a mesma regra) e vozes sem graça. A série vira novela:
> capítulo diário às 18:00 de um arco + 2 avulsos ligados por subtramas. Regras e arcos em cartoon/STORY_BIBLE.md;
> rodar `python cartoon/variety_check.py <episódio>` antes de cada render.

### Fruteira e outros núcleos da casa (avulsos 12:00/21:00; universo ampliado pelo dono em 11/12/2026)
- [ ] POV: o neto chegou e a banana tem certeza que é a preferida (teste 3 pronto: cartoon/tests/teste3-fruteira.json)
- [ ] POV: a maçã descobriu que a vó só compra ela pra enfeitar a mesa (decepção; final: revelacao)
- [ ] POV: o abacaxi coroa acha que ninguém tem coragem de descascar ele (falsa vitória e queda; final: plano_falha)
- [ ] POV: o pote de açúcar do armário que, na verdade, é sal (núcleo armário; final: confissao)
- [ ] POV: a esponja da pia que a vó não troca desde 2019 (núcleo pia; final: inversao_papeis)
- [ ] POV: o controle remoto da vó com fita adesiva (núcleo sala; o neto tenta usar; final: loop)

### Arco 1 — A Ceia da Vó (capítulo das 18:00, um por dia; título: "POV: ... | A Ceia da Vó, parte N")
- [ ] parte 1 (15/12) — O aviso: a ceia vai ser aqui e vai precisar de espaço (final: gancho)
- [ ] parte 2 (16/12) — A lista de quem sai da geladeira (final: revelacao)
- [ ] parte 3 (17/12) — O amigo secreto: o Limão tirou ele mesmo; alguém tirou o Peru (final: gancho)
- [ ] parte 4 (18/12) — Chegou o Peru (personagem e modelo 3D novos) (final: inversao_papeis)
- [ ] parte 5 (19/12) — Pudim vs. Peru (final: plano_falha)
- [ ] parte 6 (20/12) — O Pavê, cansado do "é pavê ou é pra comer?" (personagem e modelo 3D novos) (final: loop)
- [ ] parte 7 (21/12) — As luzes de Natal e o medo do escuro do Ovo (final: final_feliz)
- [ ] parte 8 (22/12) — Operação Refri: guardado pro Natal desde o ano passado (ep8) (final: gancho)
- [ ] parte 9 (23/12) — A véspera: tudo dá errado, o pote da vizinha volta (ep21) (final: confissao)
- [ ] parte 10 (24/12) — A Ceia (final: final_feliz)

### Avulsos (12:00 e 21:00; cada um com uma subtrama ou callback do arco)

> 10/12/2026 (dados do Studio): o ep4 "3 da manhã" fez 5,3 mil em 48 h, 4x os outros. Hipótese: verdade universal da
> casa brasileira + começo já na ação + elenco reagindo junto + título com momento concreto. Os primeiros temas abaixo
> testam isso (exp: verdade-universal) e a duração curta (exp: curto, ≤ 300 caracteres).
- [x] POV: o pote de margarina que guarda tudo, menos margarina (ep20-pote-margarina; 14/12 12:00; exp: verdade-universal + abertura; novo personagem Margarina)
- [x] POV: o pote da vizinha que nunca foi devolvido (ep21-pote-vizinha; 14/12 18:00; exp: curto 268 caracteres + abertura; sem porta/vó)
- [x] POV: a vó guardou o pão dentro do forno desligado (ep22-pao-forno; 14/12 21:00; exp: abertura; 1º cenário novo: forno; novo personagem Pão)
- [ ] POV: a sacola de sacolas atrás da porta da cozinha (exp: verdade-universal; cenário novo bancada; curto)
- [ ] POV: as formas da vó moram no forno e alguém quer assar um bolo (cenário forno reaproveitado; Pão e Panela voltam; mudança de casa das formas)
- [ ] POV: o Ovo sonhou que virou bolo de aniversário (cenário de sonho; formato sem a vó)
- [ ] POV: a geladeira da vó visitou a geladeira da outra vó (cenário: geladeira rival da vizinha)
- [x] POV: a geladeira da vó às 3 da manhã (ep4-geladeira-da-vo; agendado 08/12/2026 18:00)
- [x] POV: o tomate descobriu que é fruta (ep5-tomate-fruta; renderizado 08/12, publicação 09/12 18:00)
- [x] POV: a vó vai levar o pudim pra festa (ep6-pudim-festa; 10/12 18:00)
- [x] POV: a vó resolveu fazer faxina na geladeira (ep7-faxina; 10/12 12:00)
- [x] POV: chegou visita e o refri do fundo se achou (ep8-refri-visita; 11/12 12:00)
- [x] POV: o limão finalmente foi escolhido (ep9-limao-suco; 09/12 12:00)
- [x] POV: acabou a luz e a geladeira desligou (ep10-acabou-luz; 10/12 21:00)
- [x] POV: a vó voltou da feira com ovos novos (ep14-feira-ovos; 12/12 12:00)
- [x] POV: Natal na geladeira da vó (virou o Arco 1 "A Ceia da Vó", parte 6 = o Pavê)
- [x] POV: alguém guardou a melancia inteira na geladeira (ep15-melancia; 12/12 18:00)
- [x] POV: segunda-feira a casa começou a dieta (ep11-dieta; 11/12 18:00)
- [x] POV: esqueceram a tampa do refri aberta (ep12-refri-gas; 11/12 21:00)
- [x] POV: chegou um sorvete novo no congelador (ep13-sorvete-novo; 09/12 21:00)
- [x] POV: alguém comeu o último pedaço do pudim (ep16-pudim-sumiu; 12/12 21:00; o Limão virou o detetive)
- [x] POV: a vó guardou a panela de pressão na geladeira (ep17-panela-pressao; 13/12 12:00; 1º episódio da Panela, novo builder)
- [x] POV: a geladeira ganhou um ímã novo (ep18-ima-novo; 13/12 18:00; sem porta/vó, reviravolta pelo Ovo)
- [x] POV: o limão virou coach de autoestima (ep19-limao-coach; 13/12 21:00; sem porta/vó)
- [ ] POV: a vó fez a lista do mercado (ninguém da geladeira foi lembrado... ou foi?)
- [ ] POV: Ano Novo na geladeira, as promessas de cada um (publicar até 31/12)
- [ ] POV: o pote de requeijão virou copo (o novo primo do Pote; sem a vó no final: a reviravolta vem do próprio copo)
- [ ] POV: o Ovo tem medo do escuro (a luz só acende quando abre a porta; formato sem a vó)
- [x] POV: a geladeira fez amigo secreto (virou o Arco 1, parte 3)
- [ ] POV: o gelo do congelador fez greve (a forminha de gelo vazia; a culpa é de quem bebeu e não encheu)
- [ ] POV: a gelatina chegou e não para de tremer (o Ovo finalmente acha alguém mais nervoso que ele)
- [ ] POV: o neto abriu a geladeira e ficou só olhando (todo mundo faz pose pra ser escolhido; ele fecha sem pegar nada)
- [ ] POV: a vó ganhou uma geladeira nova (vira o Arco 2 "A Geladeira Nova", capítulos diários de 25/12 a 06/01)
> 09/12/2026: ep14–16 ocupam 12/12 12:00/18:00/21:00. Pulei o Natal (publicar perto de 20–24/12) e o pote de margarina
> (mesma premissa do ep13 "sorvete novo", 3 dias antes; fica para a semana que vem).
> 10/12/2026: ep17–19 ocupam 13/12 12:00/18:00/21:00. Pulei de novo o Natal (perto de 20–24/12) e o pote de margarina
> (premissa parecida com o ep13; entra na semana de 14/12). Dois dos três episódios de hoje não usam porta/vó.
> 11/12/2026: ep20–22 ocupam 14/12 12:00/18:00/21:00. Sem dados novos por episódio (Metricool atrasado, sem Studio novo);
> mantida a regra da 1ª fala com alarme e as verdades universais. 1º cenário novo (forno) existe: daqui em diante
> pelo menos 1 de cada 3 episódios fora da geladeira. Natal fica para 20–24/12.
