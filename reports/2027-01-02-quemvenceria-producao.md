# Quem Venceria? — produção — 02/01/2027 (rodada das 09:34)

## Precisa do dono:
- **Nada para decidir hoje.**
- **Créditos da ElevenLabs:** saldo não lido (o log do duel não mostra). Hoje foram pagas as vozes de 3 Shorts (~1,7 mil caracteres).

## Posts de ontem e de hoje (passo 1a)
- **01/01:** qv23 (12:02) e qv24 (18:02) PUBLISHED.
- **02/01:** qv25 (12:02) e qv26 (18:02) PENDING, o normal antes da hora.
- Nenhum ERROR nem FAILED no QV. A Geladeira de 02 a 04/01 não tem post no mesmo minuto dos nossos; em 05 e 06/01 ela ainda não tem nada às 12:00/18:00 (os nossos ficam 2 min depois, como sempre).
- **Vigia:** o run 53267167103 está "in_progress" desde 07:37 UTC; o último `localize` terminou com sucesso às 12:27 UTC. Não disparei nada. (O run anterior, 53262342763, terminou como "cancelled" às 07:37 UTC, na troca para o seguinte; a cadeia seguiu.)

## Checagem de conformidade
- **Regras do YouTube, últimos 7 dias:** nada novo. Só reaparecem o YPP de 01/02/2027 e a política de conteúdo não autêntico (jul/2026), já registrados.
- **Os 10 últimos títulos (qv25–qv34):** nenhum com a fórmula "A vs B: quem venceria?", nenhuma estrutura repetida em sequência, nenhum conta a resposta.
- **Papéis do Zeca (qv29–qv34):** sabe-o-fato, aposta-perde, aposta-ganha, erra-o-corujão, sem-aposta, escolhe-o-público. Sem lanche. Fala ao público só no qv34 (a anterior foi o qv27).
- Linha registrada em policy-watch.md. Sino do Studio não conferido (sessão sem Chrome).
- **Prompt x CLAUDE.md:** nenhuma divergência hoje.

## Agendados (públicos, FILM_ANIMATION, não é para crianças, isAiGeneratedContent false)
| Episódio | Título | Horário | Duração | Formato, papel do Zeca e final |
|---|---|---|---|---|
| qv32 Caravela-portuguesa | A caravela-portuguesa não é água-viva. Então o que é? (61 caracteres com " #shorts") | ter 05/01 18:02 (Metricool 499424516) | 53,5 s | Curiosidade de um bicho só (**Em alta**: férias na praia). **O Corujão erra** (diz que ela nada atrás dos peixes) e o Zeca corrige. Abre com a caravela velejando com o vento contra o cardume ("Vento a FAVOR!"). Final: a revelação, um time de clones com 4 trabalhos, e o loop do "Vento a FAVOR!". Com a mensagem "viu na praia, não encosta, chama o salva-vidas". |
| qv33 Capivara x jacaré | A capivara cochila do lado do jacaré e volta inteira (60) | qua 06/01 12:02 (Metricool 499425014) | 52,0 s | **Duelo brasileiro x brasileiro.** **O Zeca não aposta**: chuta medo, amizade e preguiça. Abre com o jacaré dando o bote no ar ("NHAC!") do lado da capivara que cochila. Fato que ninguém espera: nos estômagos de 196 jacarés do Pantanal, o que mais tinha era inseto e peixe. Final: o cardápio e o loop do "NHAC... peixinho de novo". |
| qv34 Gatos que nadam | Gato odeia água? Um deles nadou 1,5 km no escuro (56) | qua 06/01 18:02 (Metricool 499425040) | 51,3 s | **"Quem você escolheria?"** (o 1º desde o qv15; **Em alta**: gato que nada): onça, tigre ou leão para atravessar o rio. **O Zeca vira para a câmera** e pergunta. Abre com a onça pulando no rio ("SPLASH!"). Final: o recorde é do leão (2 irmãos, Uganda, 2024, filmados por drone) e o loop do "SPLASH!". |

- **Horários cobertos até qua 06/01 18:02.** O próximo livre do QV é qui 07/01 12:02. Quarta 16:00 fica para o longo (tarefa de segunda).
- **Aplicado de recomendacoes.md (marcado "aplicado em 02/01"):**
  - item 1, 1ª fala com som, ameaça e movimento: nos 3;
  - item 2, duelo BR x BR: qv33;
  - item 4, bicho estrangeiro com gancho brasileiro: qv32 (praias do Brasil e Bombeiros) e qv34 (a onça do Pantanal abre);
  - item 6, tema "Em alta": caravela (qv32) e gato que nada (qv34), sem a onça-parda e sem citar a notícia.
- **Variedade:** sem pré-histórico, sem lanche; onça só no qv34 (e o qv33 não tem onça); formatos, papéis do Zeca, aberturas e finais diferentes dos 2 anteriores; `duel_variety_check.py` OK nos três.
- **Desenhos novos em `design_duel.py` (folha sheet21):** caravela-portuguesa (boia com crista, tentáculos, deitada na areia) e peixe-pastor. Conferi por pixel que a boca abre com a voz nos dois, em todas as expressões.
- **Teste local antes da voz:** linha do tempo estimada e render completo dos três. Ajustes antes de pagar voz: a caravela entra inteira no 1º quadro, o balão do Corujão não corta mais, a placa do salva-vidas e o "NÃO ENCOSTE" cabem, a capivara fica na areia, e os leões e o tigre aparecem por cima da água.
- **QA do release** (grade, quadros e áudio):
  - O 1º quadro tem bicho em ação e a pergunta grande nos três.
  - As ações aparecem na tela: a caravela velejando e o cardume fugindo, os tentáculos e a régua de 10 m, o peixe-pastor entre os tentáculos, a caravela na areia e a placa; o bote do jacaré, a balança da capivara, a prancheta dos 196, o cardápio, a capivara nadando; a onça pulando e nadando, o tigre nadando, o leão na margem, os dois leões no canal à noite com o drone.
  - A boca mexe com a voz: 6 quadros seguidos da caravela.
  - Textos em português e inteiros. Sem tela preta. Áudio entre −16,2 e −16,5 dB.
  - A pergunta é respondida no fim nos três. Nada gráfico: nenhum ataque mostrado.

## Fatos e fontes
- **qv32:** sifonóforo (colônia de clones), 4 tipos de partes, não nada, tentáculos ~10 m e até ~30 m, queima na areia por semanas (NOAA Ocean Service); peixe-pastor de até 39 cm que come pedacinhos dos tentáculos (FishBase); orientação dos Bombeiros do PR (AEN).
- **qv33:** estômago de 196 jacarés do Pantanal, principalmente insetos e peixes (Santos e colegas, Herpetological Journal, 1996); capivara de 27 a 79 kg e até 5 min debaixo d'água (San Diego Zoo). Não afirmei que o jacaré "nunca" ataca capivara (não há fonte boa): só o que ele mais come.
- **qv34:** 2 leões, canal Kazinga, Uganda, 1º/02/2024, ~1,5 km cada (Guinness); nados anteriores de 10 m a algumas centenas, drone térmico, à noite (Braczkowski e colegas, Ecology and Evolution, 2024); tigre nadador excelente (Smithsonian's National Zoo); onça que mergulha atrás de jacaré (Jaguar Identification Project na BBC Wildlife; Panthera). Não disse que o leão é o gato que mais nada: só que é o recorde dos leões.

## Números (hootzip_velocity.csv)
| Episódio | Views | Leitura |
|---|---|---|
| qv24 boto x piranhas | **1.121 em 15,9 h** (70,7 por hora) | o melhor começo do canal novo |
| qv21 ariranha x jacaré | 1.016 em 48 h | fechado |
| qv23 gorila | 157 em 21,7 h | fraco |
| qv22 peixe-boi | 276 aos 40 h | fraco |

- **Decisão (insights.md):** duelo BR x BR com susto no 1º quadro é o que o feed amplia (qv24, qv21, qv13). Bicho estrangeiro sozinho ou bicho calmo na abertura fica embaixo (qv23, qv22). Por isso, 1 duelo BR x BR por dia (qv33) e os outros dois abrindo com som e movimento.
- **Leituras marcadas:** qv32 na qui 07/01; qv33 e qv34 na sex 08/01.

## Outras checagens
- **topics-hootzip.md:** qv32–qv34 em "Duelos (português)"; "Em alta" marcado como usado (caravela, gato que nada).
- **ideias-publico.md:** nenhuma ideia escolhida para hoje. A do @0Pedr7 é a do dia 18/01.
- **Playlist:** os três entram sozinhos em "Quem venceria? Duelos de animais" (`localize`, prefixo `_qv`).
- **Métricas:** 26 linhas em video_snapshots e 1 em channel_snapshots; evento 138; entrada no JOURNEY.md.
- **Painel:** não reexportado nesta rodada (o Insights das 17:17 reexporta com as linhas do Studio).
