# Geladeira da Vó — produção diária de 19/12/2026 (episódios de 20/12)

## Agendados (Metricool, 20/12, todos públicos, 2D v2)
- 12:00 — "Quando a novela chega na melhor parte e a vó liga o liquidificador" (ep49-novela-liquidificador; sala + cozinha; 40,4 s). O Controle bota no volume CEM, a casa inteira ouve "É A IRMÃ GÊMEA!" e ele culpa o liquidificador. Final: plano_falha. 4º teste do título "Quando...". Estreia do Liquidificador.
- 18:00 — "POV: a luz da geladeira apaga quando a porta fecha | A Ceia da Vó, parte 9" (ep48-ceia-parte9; geladeira; 38,8 s). O Ovo descobre que vive no escuro; o Pudim (diva) deixa ele no abraço, o Pavê (ainda sem leite) entra também; a porta abre com a vó ao telefone: "Vem MAIS QUANTAS pessoas, Tia?!" (abre a parte 10). Final: final_feliz.
- 21:00 — "POV: a vó achou o pão de ontem na semana do Natal" (ep50-pao-de-ontem; cozinha; 44,2 s). O pão duro jura que vai pro lixo; a vó: "perfeito pra rabanada!"; o Panetone vai de presente pra Tia (callback do ep47). Final: inversao_papeis. Estreia do Pão de Ontem.
- Nenhum 3D a substituir (slots vazios).

## Números
- Inscritos: 99 → 109 em um dia (Metricool).
- "Quando a vó procura uma sacola na sacola de sacolas": 4.257 views em 16 h — melhor começo do 2D depois da novela. "Quando..." (sofá 3.122 em 48 h + sacola) é o melhor formato de avulso até aqui.
- Ceia parte 7 (título com verdade da ceia): 1.487 em 10 h contra ~1.030 das partes 3–4. A regra do título está funcionando.
- Continuação da novela: 1.174 em 48 h (índice 0,74) — experimento "sequência" fechado como negativo.
- 2D x 3D em 48 h: ~1,4x (mediana ~1,9 mil x 1,36 mil), sem mudança.
- Retenção (API, atrasada): sofá 108%, wi-fi 138%, leva um pouquinho 118%; inscritos por mil views ~2,5 (melhor: acabou a luz 4,8).

## Decisão
Avulsos com "Quando..." + um costume da vó com um objeto da casa; capítulo com a verdade da família no início do título. Se ep46 e ep49 também passarem da mediana em 48 h, "Quando..." vira o padrão de todo avulso a partir de 22/12.

## Correção técnica
- O re-render que reaproveita o áudio ignorava mudanças de "acao" no roteiro (a timeline antiga guardava as ações velhas). Corrigido em render2d.py; o ep48 foi re-renderizado com o Ovo no centro na última fala.

## Para o dono
- Nada bloqueado. Sessão sem Chrome: "visualizaram x deslizaram" continua na leitura de 18/12; playlists da Geladeira (sem token de escrita) — conferir na próxima sessão com Chrome se os capítulos 7–9 da Ceia entraram na playlist "A Ceia da Vó" em ordem.
- Novos no elenco: Liquidificador (voz "Julio") e Pão de Ontem (voz "Alan Weslley"); a Biblioteca de personagens já mostra os dois com a fala real.
