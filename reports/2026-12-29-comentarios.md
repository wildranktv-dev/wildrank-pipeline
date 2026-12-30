# Comentários — 29/12/2026

## Execução 20:10 (horário de Brasília)

**Comentários novos (últimos 7 dias, comments.yml rodado agora):**
- Quem Venceria?: 0 novos (os 2 da semana já tinham sido respondidos na execução anterior). reply-comments não foi disparado (nada na fila).
- Geladeira da Vó: 18 novos sem resposta do canal -> **18 respondidos** no Studio (Chrome do Dell, conta wildrank.tv, canal Geladeira da Vó), todos conferidos aparecendo como @GeladeiraDaVo. Marcados "done" em comments/replies.json.

**Como foram as respostas:** todas diferentes, na voz da casa (Vó na maioria; Limão, Ventilador, Ovo e Controle uma vez cada). Pergunta específica em 8 de 18; pedido de ideia de episódio em 4 (grupo da família, coisa de vó, mania de visita, "qual sobra de Natal dura mais"). "N entendi?" (ventilador) recebeu a explicação da piada em 1 frase. Comentários que parecem de criança ("Gato fofo Verde", ";^...") ganharam resposta curta e genérica. Nenhum link, dado pessoal ou isca.

**Sem resposta de propósito:** nenhum (não houve spam nem ofensa). Fora da fila: @MariaThaemy-z9q ("Não", em "POV: chegou um sorvete novo no congelador", de 2 semanas atrás) aparece na caixa do Studio mas não está no comments_week.csv (passa de 7 dias); ficou sem resposta.

**Ideias do público:** nenhuma ideia de episódio nos comentários de hoje (só reações); nada anotado em ideias-publico.md. Os 4 pedidos de ideia de hoje devem trazer as primeiras.

**Pendentes:** 0. Nenhum comentário com instrução para o agente.

**Observação técnica:** no Studio, a caixa "Sem resposta" carrega 10 comentários por vez; foi preciso rolar a lista para achar os mais antigos. As respostas foram feitas uma a uma (abrir Responder, escrever, Responder, conferir).

**Precisa do dono:** nada.

## Rodada especial 20:07 (disparada à mão: "todos os sem resposta dos últimos 14 dias, nos dois canais")

- Quem Venceria?: nada pendente (os 2 comentários da semana já estão respondidos, em comments/replied.json).
- Geladeira da Vó: a caixa "Sem resposta" do Studio, rolada até o fim, tinha só 1 comentário que ainda não tínhamos respondido: @MariaThaemy-z9q ("Não", em "POV: chegou um sorvete novo no congelador", de "há 2 semanas"). **Respondido** pelo Pote, com uma pergunta, e conferido com o nome @GeladeiraDaVo. Registrado em comments/replies.json como "done", sem comment_id (o comments_week.csv só cobre 7 dias). Os outros 2 que ainda aparecem no filtro (@mututifamdom e @fatimagurgel7401) já foram respondidos às 20:10 (o filtro do Studio demora a atualizar).
- Total da Geladeira hoje: 19 respostas. Nada pendente; sem spam nem ofensa; nenhuma ideia nova.
- Sugestão técnica: o comments.yml lê só 7 dias; para rodadas de 14 dias, ampliar a janela dele (fica para quem cuida do pipeline, não precisa do dono).

**Precisa do dono:** nada.

## Execução 22:12 (horário de Brasília, tarefa agendada)

**Comentários novos (comments.yml rodado agora, 20 comentários na janela de 7 dias):**
- Quem Venceria?: 0 novos (os 2 da semana já respondidos). reply-comments não disparado (fila vazia).
- Geladeira da Vó: 0 novos (os 18 já respondidos às 20:10). Studio (Chrome do Dell, canal Geladeira da Vó) conferido: a caixa "Sem resposta" está vazia.

**Correção das respostas com travessão (regra do dono de 20:09 / comments-playbook.md item 0):** 16 respostas da Geladeira publicadas às 20:10 terminavam com assinatura de travessão ("— Vó 💛", "— o Limão" etc.). As 16 foram **editadas no Studio** (menu ⋮ > Editar > Guardar), trocando só a assinatura: "Beijo da Vó 💛" ou "Assinado: o Limão / o Ventilador / o Ovo / o Controle". O resto do texto ficou igual. Conferido depois por um novo comments.yml: 0 respostas com traço. O texto em comments/replies.json foi acertado. As 2 respostas do QV não tinham traço.

**Sem resposta de propósito:** nenhum. **Ideias do público:** nenhuma nova. **Pendentes:** 0. Nenhum comentário trazia instrução para o agente.

**Observações técnicas:** (1) a lista de comentários do Studio é virtualizada e não carrega os vídeos mais antigos rolando; o filtro "Pesquisar" (busca por descrição) achou os de vídeos antigos. (2) A página studio.youtube.com/video/<id>/comments abriu com o canal Quem Venceria? ativo (avatar errado): não mexi em nada lá; usar sempre /channel/UC0yBf_m6h0EnOBoijVSM2Lg/comments/inbox.

**Precisa do dono:** nada.

## Execução 23:36 (horário de Brasília, tarefa agendada, nuvem)

**Comentários novos (comments.yml rodado agora, 20 comentários na janela de 7 dias):**
- Quem Venceria?: 0 novos (os 2 da semana já respondidos). reply-comments não disparado (fila vazia).
- Geladeira da Vó: 0 novos (os 18 já respondidos). Nenhum item "pending" em comments/replies.json, então o Studio não foi preciso.

**Respostas com traço:** conferido no comments_week.csv: 0 respostas nossas com travessão ou " - ".

**Sem resposta de propósito:** nenhum. **Ideias do público:** nenhuma nova. **Pendentes:** 0. Nenhum comentário trazia instrução para o agente.

**Observação:** esta execução rodou na nuvem sem acesso ao computador do dono (sem Chrome); como não havia nada da Geladeira para publicar, não fez falta.

**Precisa do dono:** nada.

## Execução 23:38 (disparo manual com o pedido de correção dos travessões)

O pedido (editar as 16 respostas da Geladeira com "— Vó 💛", "— o Limão" etc.) **já tinha sido feito na execução das 22:12** (edição no Studio, assinaturas trocadas por "Beijo da Vó 💛" / "Assinado: o X", nada apagado). Conferido agora no comments_week.csv do comments.yml de 23:36: as 18 respostas da Geladeira e as 2 do QV estão sem "—", "–" ou " - ". A resposta ao @MariaThaemy-z9q fica fora da janela de 7 dias do CSV; em comments/replies.json ela está registrada como editada ("Assinado: o Pote", sem traço). Esta execução não tinha Chrome (nuvem) para olhar no Studio, mas não havia nada a editar. Comentários novos: 0 nos dois canais.

**Precisa do dono:** nada.
