# Quem Venceria? — produção — 28/12/2026 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir hoje.**
- Créditos da ElevenLabs: **saldo não lido** (o log do duel não mostra). Hoje foram pagas as vozes de 2 Shorts (~1,3 mil caracteres). O plano renovou ontem (27).
- Só para você saber (sem ação agora):
  - **O 1º pré-histórico (qv14, Titanoboa x sucuri, ontem 18:02) tem só 32 views em 15 h.** Os outros Shorts tinham 900–1.100 no mesmo tempo. O próximo pré-histórico fica parado até a leitura de 48 h (amanhã) e do Studio. Se fechar abaixo de 300 views, a pergunta "continua a fila de pré-históricos?" vai para você no resumo.
  - **A planilha horária ainda lista 50 vídeos antigos em inglês como "privados"** ("Who Would Win?", "Real-Life Thor vs Doom"...). Eles aparecem na lista de envios do canal pela API, o que não bate com a exclusão de 21/12. Fica para o Caça-falhas de hoje conferir no Studio se foram mesmo excluídos. Nenhum agente apaga nada sem você.

## Posts de ontem (passo 1a)
- 27/12 12:02, qv13 (onça x queixadas): PUBLISHED.
- 27/12 18:02, qv14 (Titanoboa x sucuri): PUBLISHED.
- Nenhum ERROR ou FAILED.

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. Só aparecem o YPP de 01/02/2027 e a política de conteúdo não autêntico de jul/2026, já registrados. Bate com o Revisor das 03:13.
- **Do nosso lado:**
  - **Corrigido: título do qv18 (amanhã 18:02).** Ele repetia a estrutura do qv17, que sai antes no mesmo dia: pergunta + frase sobre o Corujão (pedido do Supervisor de 27/12).
    - Antes: "A capivara aguenta 5 minutos sem respirar? O Corujão disse que era mito".
    - Agora: "Capivara: 5 minutos debaixo d'água sem respirar. Mito ou verdade?" (74 caracteres com " #shorts").
    - Trocado no JSON e no Metricool juntos, para o `localize.py` achar o vídeo (Revisor 28/12, item 2).
  - **Os 10 últimos títulos (qv13–qv22):**
    - nenhum usa a fórmula "A vs B: quem venceria?";
    - nenhuma estrutura se repete em sequência;
    - os títulos novos não contam o resultado.
  - **qv21 e qv22:**
    - sem lanche e sem fala ao público (a última foi no qv20);
    - `duel_variety_check.py` OK nos dois;
    - descrições com fontes e a linha das vozes de IA;
    - os 1ºs comentários usam moldes diferentes do anterior.
  - Linha registrada em policy-watch.md.

## Agendados (públicos, FILM_ANIMATION, não é para crianças)
| Episódio | Título | Horário | Duração | Formato, papel do Zeca e final |
|---|---|---|---|---|
| qv21 Ariranha x jacaré | Ariranha vs jacaré-do-pantanal: 30 quilos, 22 sons e um grito de alarme | qui 31/12 12:02 | 54,2 s | Duelo. O Zeca aposta nas ariranhas na 3ª fala e **acerta**; o Corujão duvida e é quem se surpreende. Abre com ameaça + som: a ariranha de pé grita "HAH! HAH!" para o jacaré, com a pergunta grande na tela. Final: veredito com ressalva (contra jacaré jovem, que foi o que filmaram; adulto grande sem registro). Loop: "HAH! Agora sai VOCÊ, professor!" |
| qv22 Que bicho fica meses sem comer | Come o dia todo e depois passa meses sem comer. Que bicho da Amazônia é esse? | qui 31/12 18:02 | 51,6 s | "Qual é o bicho?" com o bicho em **silhueta** até a revelação. O Zeca aposta que é peixe e perde. Abre com som em ação (a silhueta mastigando, "Nhac, nhac"). Três pistas: respira ar (o pirarucu também), o filhote mama, parente do elefante. Revelação: o peixe-boi-da-amazônia. Loop: "Nhac... só mais UMA." |

- **Horários cobertos até qui 31/12 18:02**, com um post por horário. Nada no mesmo minuto da Geladeira: ela publica às 12:00/18:00/21:00, e o especial dela é na quinta às 16:00. Nada às 16:00 de quarta (é do longo do QV).
- **Variedade:** sem onça; os dois são bichos brasileiros de rio. O par não é estrangeiro e nenhum é pré-histórico. Formatos e papéis do Zeca são diferentes do episódio anterior, e os tipos de final não repetem os dois anteriores.
- **Desenho novo:** peixe-boi-da-amazônia em `design_duel.py`, conferido na folha sheet17 (corpo cinza, mancha clara na barriga, nadadeiras sem unha, lábio com bigodes, narinas no alto). A boca abre com a voz. A ariranha e o jacaré já existiam.
- **Teste local antes da voz** (tempo estimado): corrigi textos cortados nas bordas do qv22 (pergunta e nome do bicho) e um "?" que aparecia no filhote.
- **Duração do qv22:** saiu com 57,7 s, acima da faixa. Não paguei voz de novo:
  - cortei do áudio já pago a fala do Zeca depois da revelação ("Perdi. Mas agora entendi...");
  - o cartão da seca passou para a própria revelação;
  - re-renderizei com `audio_from=repo:` e ficou em **51,6 s**.
  - O 1º render do qv22 travou 15 min na instalação, antes das vozes: cancelei e disparei de novo, sem custo de voz.
- **QA do release** (grade, quadros inteiros e 6 quadros seguidos de 2 falas no qv21):
  - O 1º quadro tem bicho em ação e a pergunta grande.
  - As ações aparecem na tela:
    - qv21: os "HAH!" com ondas de som, as cabeças da família surgindo, o contador de 3 a 9, o jacaré recuando com suor;
    - qv22: a silhueta subindo para respirar ("PSSSH!"), o filhote, o balão do elefante, a silhueta que vira o peixe-boi colorido.
  - A boca abre e fecha. Textos em português e inteiros. Sem tela preta. Áudio a −16,6 dB e −16,1 dB.
  - A pergunta é respondida no fim nos dois.

## Fatos e fontes
- **qv21:**
  - Ariranha até ~34 kg, grupos de 3 a 9, 22 sons nos adultos, o "hah" é aviso (Mumm e Knörnschild, PLOS ONE 2014, via Science News).
  - Jacaré-do-pantanal macho com corpo de ~1,3 m sem a cauda (Embrapa Pantanal 2022).
  - Ariranhas filmadas caçando jacarés jovens no Pantanal na seca de 2009 (Studies on Neotropical Fauna and Environment 2012).
  - Nada gráfico: a caçada só aparece num cartão.
- **qv22:**
  - ~8% do peso por dia, 2,75 m e 420 kg, o filhote mama ~2 anos, espécie vulnerável (National Geographic Brasil; WWF).
  - O parente vivo mais próximo é o elefante (Smithsonian Magazine).
  - Na seca, meses quase sem comer, vivendo da gordura (FAO, "Manatees"; Best, Biotropica 1983).
  - Usei "meses", sem número exato: uma fonte de divulgação fala em "até 7 meses", mas não consegui conferir o número no artigo original.

## Números (hootzip_velocity.csv, 09:28 de 28/12)
| Episódio | Views | Tempo | Leitura |
|---|---|---|---|
| qv13 onça x queixadas | **1.123** | 21 h | 52,6 por hora, o melhor ritmo do canal; 56,7% continuaram a ver (Studio de ontem) |
| qv12 orca x cachalote | 1.014 | 39 h | 923 em 24 h |
| qv11 sucuri x jacaré | 1.044 | 45 h | parou: zero de crescimento de 24 h para 45 h |
| qv14 Titanoboa x sucuri | **32** | 15 h | **alerta** (ver acima) |
| Longo qvl01 | 10 | 38 h | — |

- **Decisão (insights.md):**
  - qv21 e qv22 repetem o que o qv13 tem de diferente: 1ª fala de bicho com som e ação, pergunta grande no 1º quadro, bicho brasileiro.
  - O qv22 testa a silhueta no "qual é o bicho?".
  - O próximo pré-histórico fica parado até ler o qv14.
- **Leitura em 02/01:** views em 24 h e 48 h e "continuaram a ver" de qv21/qv22, comparados com qv13 e qv19/qv20.
- Próximos roteiros com voz lenta (jacaré, peixe-boi): ~95 palavras.

## Outras checagens
- **recomendacoes.md:** itens 1 (1ª fala com som e ação) e 2 (peixe-boi da fila "insights 27/12") marcados "aplicado em 28/12".
  - O título do qv22 não usa a estrutura "não é peixe nem boi", para não entregar a resposta. A frase vai na revelação.
- **topics-hootzip.md:**
  - qv21 e qv22 registrados em "Duelos (português)" e o tema do peixe-boi marcado;
  - o título novo do qv18 também está anotado.
- **ideias-publico.md:** nenhuma ideia escolhida ainda.
- **Playlist:** qv21 e qv22 entram sozinhos em "Quem venceria? Duelos de animais" (prefixo `_qv`).
- **Sem Chrome nesta rodada:** o sino do Studio e o "Vídeo relacionado" não foram conferidos, e o painel (dashboard) não foi atualizado.
- **Métricas:**
  - 15 linhas em video_snapshots e 1 em channel_snapshots;
  - evento 107;
  - entrada do dia no JOURNEY.md.
- **Prompt x CLAUDE.md:** sem diferença que mude o trabalho. O CLAUDE.md acrescenta a regra "título do JSON = título no Metricool" (Revisor 28/12), cumprida na troca do qv18.
