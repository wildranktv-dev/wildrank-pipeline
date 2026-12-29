# 2026-12-29 — Geladeira da Vó: especial de Ano Novo (vídeo longo semanal)

## Resultado
- **Agendado no Metricool** (marca 8422245, id 492113628): **quinta 31/12/2026 16:00**. YouTube, vídeo, público, COMEDY,
  madeForKids false, isAiGeneratedContent false.
- **Título** (71 caracteres): **"Ano Novo na casa da vó: o relógio parou e ninguém sabe a hora da virada"**. Tem "ano novo" e "virada".
  A descrição tem "réveillon". Não começa por "especial" (recomendação de 28/12).
- **Miniatura** = `_thumb_a`.
- **Descrição:** 2 linhas sobre a história nova ("não saiu nos Shorts", "humor de família"), 7 capítulos (o 1º em 00:00),
  "A história continua nos Shorts: Férias na casa da vó", "Personagens e animação originais; vozes geradas por IA.",
  #geladeiradavo #humor #anonovo.
- **1º comentário:** "Na sua casa, qual relógio manda na hora da virada: o da parede, o celular ou o da TV?" É diferente da fala do Ovo
  no fim do vídeo.
- **Horário conferido antes:** 31/12 14:00–18:30 nas duas marcas. A Geladeira não tinha nada. O Quem Venceria? só tem o post das 18:02.
- **Release `especial-virada-da-vo`:** `_pt.mp4` (1920x1080, **10:15**), `_grid.jpg`, `_thumb_a/b/c.jpg`, `_chapters.txt`,
  `_timeline.json`, `_mix.wav`.
- Render: 1 execução (run 52531035014), vozes pagas uma vez só.

## A história (toda nova; nenhum trecho, cena ou fala de Short)
- **Gancho (0–15 s):** a cena abre na sala, com o neto e a neta na frente do relógio de pêndulo da vó.
  - "Ainda são DEZ E QUINZE!" contra "O celular da vó diz onze e TRINTA E SETE!"
  - A Tia entra perguntando "que horas são AFINAL?". A vó, nervosa, defende o relógio "desde 1974".
  - A neta percebe que o pêndulo está parado.
  - O cartão do título só aparece aos 47 s.
- **Investigação:**
  - O neto é o "investigador" e a neta, a "cientista".
  - O selo do relógio fica "??:??" até a hora certa ser descoberta.
  - Na geladeira, o Pote "ouviu o tic e não ouviu o TAC" e um chinelo arrastando.
  - Suspeitos:
    - o neto (o relógio dele é desenhado de caneta);
    - a Tia (o pudim dela está mole e precisa de 2 horas);
    - o controle remoto, que voltou a funcionar escondido atrás da almofada.
- **Reviravolta 1:** a Pilha conta que morava no relógio e foi posta no controle por "uma mão com esmalte cor-de-rosa". Foi a VÓ.
- **Reviravolta 2 (momento emocional):** a vó parou o relógio porque, quando o ano acaba, as férias acabam e os netos vão embora.
  - Lembranças das Férias: colchão na sala, briga pela tomada, mala que não fechava.
  - A neta responde: "o ano acaba, mas a gente não acaba".
- **Reviravolta 3:** o celular grita "FELIZ ANO NOVO!" e todos acham que perderam a virada. Mas a vó tinha adiantado o celular
  15 minutos.
- **Clímax:** a Pilha volta para o relógio e o pêndulo volta a balançar. A vó faz a contagem com a família. "Feliz Ano Novo" da
  família e da geladeira, com confete.
- **Final:** a vó diz que vai adiantar o celular "só uns cinco minutinhos" (volta ao começo). O Ovo fala com quem assiste: "percebeu
  que a vó tava estranha desde o comecinho?" (PÚBLICO NA HISTÓRIA, 1 vez). Cartão "CONTINUA NOS SHORTS — Férias na casa da vó".
- **Regra "um nunca copia o outro":** nada de lentilha, uvas, romã, sobra do peru, roupa branca, metas, fogos (nem na janela),
  almoço do dia 1º, abraço da meia-noite, garrafa de água, joelho/chuva, gente dormindo, louça/silêncio ou simpatias.
  - Os detalhes que o especial usou estão escritos em topics-geladeira.md ("Vídeo longo semanal") para as produções de 30 e 31/12
    não repetirem.
  - A produção de hoje (ep78–80, 30/12) já tinha saído e não usa nenhum deles.

## Mudanças no renderizador
- `episode_v2.draw_room`: o relógio de pêndulo da sala pode mostrar uma hora e ficar parado (`"set": {"relogio": "22:15",
  "relogio_anda": false}`). Os Shorts continuam iguais (o padrão é `None`).
- `especial16.py`:
  - selo "??:??" quando ninguém sabe a hora;
  - `"talk"` nas miniaturas, para mostrar a boca aberta;
  - o 1º capítulo vem do campo `"first_chapter"` do JSON (antes era fixo "O peru sumiu").

## QA
- **Antes de pagar voz:**
  - `faketl` + `check` (quem fala aparece em todas as falas) + folhas de contato com os quadros de TODAS as falas.
  - Corrigido: 2 falas por cima do close do relógio (viraram um momento sem fala + close de quem fala); a Pilha e o controle
    escondidos atrás das pessoas (as pessoas foram para os lados do sofá); o Pudim cortado no topo da geladeira; títulos de
    capítulo que não cabiam no cartão.
- **Vídeo final:**
  - grade a cada 10 s;
  - quadros cheios do gancho, da reviravolta 1 ("...Tá bom. Fui eu."), da reviravolta 3 (celular), do "ONZE E QUARENTA E CINCO",
    da meia-noite e do cartão final;
  - blackdetect 0, silencedetect (-50 dB/1,5 s) 0;
  - lip-sync em 6 quadros a 0,1 s (a vó abre e fecha a boca).
- **variety_check:** só o FAIL de Shorts "máx. 4 vozes" (são 12 no especial; 4 a 6 por capítulo, regra da seção da Geladeira) e
  avisos de verbo sem ação ("pulso", "mão", que são falas e não ações na tela).
- **Pequeno defeito já corrigido no código:** o `_chapters.txt` do release ainda diz "00:00 O peru sumiu". A descrição no
  Metricool está certa ("00:00 O relógio parou"). O próximo render já sai certo.

## Miniaturas (MINIATURA EM TESTE)
- **A** = a vó grande gritando na sala, com o relógio de pêndulo parado (10:15) atrás + "QUE HORAS SÃO?!".
- **B** = muda só o rosto (a neta).
- **C** = muda só o texto ("O RELÓGIO PAROU!").
- Tudo o que aparece está no vídeo. Pupilas visíveis.
- O "Testar e comparar", o "Vídeo relacionado" dos Shorts novos e os idiomas "Português (Brasil)" (vídeo + título/descrição) ficam
  para o agente de Insights da Geladeira, quinta 31/12 às 16:47.
  - B: https://github.com/wildranktv-dev/wildrank-pipeline/releases/download/especial-virada-da-vo/especial-virada-da-vo_thumb_b.jpg
  - C: .../especial-virada-da-vo_thumb_c.jpg

## Créditos ElevenLabs
- Saldo não lido (o log não mostra).
- O especial usou ~6,2 mil caracteres de fala (+ tags de emoção), ~7–8 mil créditos, uma vez só.

## Pendente
- Painel: studio/events não foram exportados nesta tarefa (o evento nº 113 está em events.csv).

## Precisa do dono:
- Nada a decidir. Se não houver resposta, o especial sai na quinta 31/12 às 16:00.
