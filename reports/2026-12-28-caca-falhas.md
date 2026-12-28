# Caça-falhas — 28/12/2026 (15:23)

**Resumo:** nenhuma falha crítica. Achei uma falha **média** e já corrigi: o GitHub parou de disparar sozinho os workflows
agendados. O `localize` não rodava desde 05:52 (horário de Brasília) e o `geladeira-views` desde 09:28. Por isso o Short do QV
das 12:02 (qv15, aves do acampamento) estava sem o idioma pt-BR e sem playlist, e as planilhas de views estavam paradas havia
~6 h. Disparei os dois à mão às 15:24 e os dois terminaram com sucesso: o qv15 ganhou pt-BR e entrou na playlist, e as planilhas
voltaram a ficar em dia. Todos os posts de ontem 12:00 até hoje 12:02 saíram PUBLISHED, e todos os horários até 31/12 (QV) e
29/12 (Geladeira) estão preenchidos.

## Verificações

| Verificado | Resultado | Evidência |
|---|---|---|
| GitHub Actions (desde 27/12 15:20) | **falha média, corrigida** | 33 execuções; nenhuma falhou. 2 canceladas de propósito pelas produções (duplicatas: episode2d 04:48 e duel 09:52, cada uma com uma irmã igual que deu sucesso). **Mas os agendados pararam:** `localize` (cron :17/:47) rodou pela última vez às 08:52 UTC (05:52) e `geladeira-views` (cron :41) às 12:28 UTC (09:28). Os workflows estão "active" e o repositório recebe commits todo dia, então a causa parece ser atraso/falha do agendador do GitHub, não nossa configuração. Os disparos manuais (`workflow_dispatch`) funcionaram o dia todo |
| Correção do item acima | ok | Disparei `localize` (run 52357484373) e `geladeira-views` (run 52357488293) às 18:24 UTC: os dois com sucesso. Log do localize: "qv15-aves-do-acampamento idioma pt-BR: 200" e "add WGLsb5G1ZVI to playlist 'Quem venceria? Duelos de animais…': 200" |
| Publicados, QV | ok | 27/12 12:02 queixadas (7nGff1aNqu4), 18:02 Titanoboa (yHvgus7hKhA), 28/12 12:02 aves do acampamento (WGLsb5G1ZVI): todos PUBLISHED |
| Publicados, Geladeira | ok | 27/12 12:00 pote de feijão (fbMqu2uJQ3E), 18:00 Férias parte 3 (ggEsQf01HA0), 21:00 flores de bom dia (zftb6SJ46XE), 28/12 12:00 áudio da vó (yd6xAL8sqPM): todos PUBLISHED. "Natal na casa da vó" (27/12 16:00) continua rascunho (decisão do dono) |
| Horários futuros, QV | ok | 28/12 18:02 até 31/12 18:02: 7 Shorts, 1 por horário, públicos, FILM_ANIMATION, madeForKids false; longo qvl02 qua 30/12 16:00 (público, video) |
| Horários futuros, Geladeira | ok | 28/12 18:00/21:00 e 29/12 12:00/18:00/21:00 preenchidos, públicos, COMEDY. 30/12 e 31/12 ficam para as produções de amanhã e depois (normal); qui 31/12 16:00 livre para o especial (tarefa de amanhã 10:13) |
| Mesmo minuto nos dois canais | ok | Geladeira :00, QV :02, longo QV 16:00 sozinho |
| Títulos (≤ 100 com " #shorts") | ok | QV 68–85; Geladeira 77–93. Nenhum "A vs B: quem venceria?" exato; nenhuma estrutura repetida em sequência (o qv18 já foi trocado pela produção hoje) |
| Título do JSON = título no Metricool (Revisor 28/12, item 2) | ok | qv15 a qv22 e qvl02: os 9 iguais letra por letra, todos com `"language": "pt"` |
| 1ºs comentários | ok | Nenhum molde igual em 2 seguidos nos dois canais |
| Descrições | ok | QV: "Fontes" e a linha das vozes de IA nos 11; Geladeira: a linha das vozes de IA nos 10 |
| Mídia no Metricool | parcial | static.metricool.com bloqueado pelo proxy desta sessão (403, como nos outros dias). Arquivos dos releases conferidos: qv16 8,1 MB, ep73 12,5 MB |
| Métricas | ok (depois da correção) | hootzip_velocity.csv e geladeira_velocity.csv atualizados às 15:24. Todos os publicados desde ontem 12:00 aparecem como públicos. Destaque: pote de feijão 10.950 views em 24 h (índice 7,9). Titanoboa (qv14): **65 views em 21 h** (os outros duelos fazem ~1.000) |
| "50 vídeos em inglês ainda privados" (pedido da produção do QV) | ok, alarme falso | A última leitura da API (12:28 UTC) lista só os 15 episódios qv, todos públicos. As linhas em inglês da hootzip_velocity.csv são histórico antigo (a tabela é refeita com todas as leituras desde 15/12; a última leitura de cada uma é de antes de 21/12). Os vídeos em inglês não aparecem mais na lista de envios do canal |
| QA QV (qv16 Brasil x África, hoje 18:02) | ok | 54,5 s; áudio −16,3 dB; sem tela preta. Grade: onça, leão, sucuri, píton, jacaré-açu, crocodilo, ariranha, hienas, ema, avestruz, Zeca e Corujão certos; placar e cartões com números em português, inteiros; fim com a escolha de continente. Título conta o placar ("Deu empate"): feito antes da regra SEM FÓRMULA, fica como está (Revisor 26/12) |
| QA Geladeira (ep73 Férias parte 4, hoje 18:00) | ok | 38,5 s; áudio −16,5 dB; sem tela preta. Grade: vó, neto, neta e Panela certos, quem fala aparece, legendas inteiras; cartão final "AMANHÃ: A GARRAFA" bate com a parte 5 de amanhã. Boca do neto abre e fecha em 6 quadros seguidos (0,1 s) |
| Tarefas agendadas | ok | SUCCEEDED nas últimas 24 h: Insights Geladeira (27/12 16:48) e QV (17:18), Supervisor (19:41), Revisor (28/12 03:13), Geladeira produção (04:37), QV duelos (09:34), QV longo (10:13). Resumo 20:40 agendado para hoje. Desligados só "Morning brief" e "Heartbeat" (não são dos canais) |

**Regras conferidas hoje (3, diferentes das de ontem):**
1. **Título do JSON = título no Metricool, com `"language": "pt"` (Revisor 28/12, item 2):** ok nos 9 episódios agendados (acima).
2. **Ano Novo, "um nunca copia o outro" + `"detalhes"` (Revisor 27/12, item 2):** ok. ep75 (peru), ep76 (Férias 5, garrafa) e ep77
   (romã) têm a lista `"detalhes"`, abrem com gente (tia+vó, neto+neta, vó+neta: nenhum par repetido em seguida) e nenhum usa
   relógio/hora certa (reservado ao especial de 31/12). `variety_check.py`: OK nos três (só um aviso, item 3 das falhas).
3. **Papel do Zeca (SEM FÓRMULA, item 1 e 4):** ok. qv17 sabe-o-fato, qv18 erra-o-corujão, qv19 sem-aposta, qv20 escolhe-o-público,
   qv21 aposta-ganha, qv22 aposta-perde: "aposta-perde" 1 em 6, nunca 2 seguidos; formato + papel nunca iguais em 2 seguidos;
   `duel_variety_check.py` OK em qv21 e qv22. Nenhum JSON novo escreve "Zica".

## Falhas encontradas

1. **Média (corrigida):** agendador do GitHub parado (localize ~9 h e geladeira-views ~6 h sem rodar). Efeito: Short das 12:02
   ficou ~3 h sem pt-BR/playlist e as planilhas pararam. Corrigido com disparo manual. **Pode voltar a acontecer:** se o agendador
   não voltar, o Short de 18:02 (qv16) fica sem pt-BR até alguém disparar o `localize` de novo.
2. **Baixa, já anotada pela produção:** Titanoboa (qv14) com 65 views em 21 h. O post saiu público e o localize já tinha marcado
   pt-BR; não é falha técnica que eu consiga ver daqui (sem Studio). A leitura de 48 h é amanhã; a pergunta sobre a fila de
   pré-históricos já está combinada pela produção do QV.
3. **Baixa:** `variety_check.py` avisa no ep77 (romã, 29/12 21:00) a palavra "seguro" sem `"acao"`. É falso alarme: a fala conta
   algo que já aconteceu ("me descosturou… e me costurou de volta"). Sem ação.

## O que corrigi
- Disparei à mão `localize` e `geladeira-views` (os dois com sucesso; o qv15 recebeu pt-BR e playlist).

## Pendente / quem faz
- **Supervisor (19:41):** conferir se o `localize` voltou a rodar sozinho (runs com `event = schedule` depois de 18:24 UTC). Se não,
  disparar `localize` depois das 18:02 para o qv16 receber pt-BR e playlist, e `geladeira-views` para as planilhas.
- **Insights do QV (17:17) / Supervisor:** se o agendador seguir parado à noite, um disparo manual depois das 21:00 cobre o resto do dia.
- **Produção da Geladeira (amanhã 04:37):** preencher 30/12 12:00/18:00/21:00 (21:00 = "Vó Raiz x Vó Moderna" parte 2, de Ano Novo).
- **Chrome do dono:** mídia no Metricool não conferível daqui (proxy); os arquivos dos releases estão bons.

## Precisa do dono:
Nada.
