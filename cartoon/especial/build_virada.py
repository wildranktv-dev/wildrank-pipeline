#!/usr/bin/env python3
"""Builds cartoon/especial/especial-virada-da-vo.json — the NEW long special of Ano Novo (quinta 31/12/2026 16:00).

Owner rules: 25/12 18:16 (a brand-new special, never Short clips), 26/12 18:41 (clima de Ano Novo, "um nunca copia o
outro"), Revisor 27/12 item 2 (no premise or detail of the week's Shorts; "relógio / hora certa" is reserved to this
special). Insights 27–28/12: people in the 1st frame facing the night's problem, mystery before 0:15, no card before 0:15.

The story: 31/12, nobody in the vó's house knows the right time. The pendulum clock of the sala stopped at 22:15, the
vó's celular says another time and the neto's watch is drawn in pen. The netos investigate (suspects: the neto, the Tia
and her soft pudim, a remote that suddenly works). Twist 1: the Pilha of the clock was moved into the controle by... the
vó. Twist 2: she stopped the clock so the year (and the holidays) would last a little longer. Twist 3: the celular
shouts "Feliz Ano Novo" — everyone thinks they missed it — but the vó had set it 15 minutes fast. Countdown in front of
the clock, "Feliz Ano Novo" with the family and the fridge.

Not used (Shorts of the week): lentilha, uvas, romã, sobra do peru, roupa branca, metas/listas, fogos (no fireworks fx),
almoço do dia 1º, abraço da meia-noite, água na garrafa, joelho/chuva, todos dormindo, silêncio/louça/liquidificador,
simpatias. Shorts events appear only as memories (the colchão na sala, a briga pela tomada, the mala that wouldn't
close, the flores de bom dia, the potes of the vó, the Ceia's "desde 1974").

    python cartoon/especial/build_virada.py      (writes the JSON next to this file)
"""
import json
from pathlib import Path

L = []


def say(who, tone, text, **kw):
    L.append(dict(who=who, tone=tone, text=text, **kw))


def ev(kind, dur, **kw):
    L.append(dict(event=kind, dur=dur, **kw))


def chapter(num, title, yt, clock, actors, **kw):
    ev("chapter", 3.4, num=num, title=title, yt=yt, clock=clock, actors=actors, **kw)


TOP, MID, BOT, ZC = 2.0, 1.0, 0.0, 3.35
TY = 0.82  # kitchen table top
FRIDGE = {"pudim": [0.45, MID, ZC], "ovo": [-0.95, MID, ZC], "pote": [1.65, MID, ZC], "limao": [-0.3, BOT, ZC]}
SY, SZ = 0.45, 6.05  # the sofa seat of the sala
CLOCK = [-2.0, 1.9, 8.45]  # the vó's pendulum clock on the sala wall (world point, for "apontar")
CLOCK_CAM = [-2.0, 1.95, 540, 6.3]  # insert on the clock face and the pendulum
Q = "??:??"
BACK = 7.75

# ------------------------------------------------------------------------------------------------ PRÓLOGO (sala)
say("neto", "whining, shouts", "Ainda são DEZ E QUINZE! Dá tempo de mais um jogo antes da virada!",
    shot={"scene": "sala", "cam": [-0.9, 1.35, 470, 1.4]}, clock=Q,
    set={"relogio": "22:15", "relogio_anda": False},
    stage={"neto": [-0.9, 5.0], "neta": [0.5, 4.7], "celular": [1.15, SY, SZ], "almofada": [-0.55, SY, SZ],
           "controle": [-0.55, SY, SZ + 0.32]},
    acao={"tipo": "apontar", "alvo": CLOCK}, mood={"neta": "scared"})
say("neta", "gasps, bossy", "Dez e quinze?! O celular da vó diz onze e TRINTA E SETE!", acao={"tipo": "apontar", "alvo": "celular"},
    shot={"cam": "two", "on": "neta", "on2": "celular"})
say("celular", "cheerfully, excited", "Onze e trinta e sete! Hora certinha, do jeito que a vó gosta!", shot={"cam": "close", "on": "celular"})
say("tia", "shouts, curious", "Gente, que horas são AFINAL? A virada é daqui a pouco ou daqui a muito?!",
    acao={"tipo": "entrar", "quem": "tia", "de": "direita"}, stage={"tia": [2.3, 5.3]}, shot={"cam": "wide"},
    mood={"neto": "scared"})
say("vo", "nervous, laughs", "Ah... deve ser o celular que tá doido. Relógio de pêndulo não erra. Desde mil novecentos e setenta e quatro!",
    acao={"tipo": "entrar", "quem": "vo", "de": "direita"}, stage={"vo": [1.5, 5.6]}, shot={"cam": "medium", "on": "vo"})
ev("beat", 1.8, shot={"cam": CLOCK_CAM, "move": "push"}, sfx="sting")
say("neta", "whispers, suspicious", "Vó... o pêndulo tá PARADO.", shot={"cam": "close", "on": "neta"}, acao={"tipo": "apontar", "alvo": CLOCK})
say("vo", "gasps, nervous", "Parado?! ...Quer dizer... que coisa, né? Relógio velho é assim mesmo.", shot={"cam": "close", "on": "vo"},
    mood={"neta": "sarcastic"})
say("ovo", "screams, panicking", "Se ninguém sabe a hora... e se o ANO NOVO passar e a gente NEM VER?!", acao={"tipo": "tremer"},
    shot={"scene": "fridge", "cam": "wide"}, stage=FRIDGE, mood={"pote": "scared", "limao": "scared", "pudim": "scared"})

chapter(None, "A VIRADA DA VÓ", "", Q, [["vo", 330, 1120, 0.85, "nervous"], ["neta", 1600, 1080, 0.95, "sneaky"]],
        kicker="ESPECIAL DE ANO NOVO", sub="ninguém sabe que horas são")

# ------------------------------------------------------------------------------------------------ CAP 1 (sala)
chapter(1, "Que horas são nessa casa?", "Que horas são nessa casa?", Q,
        [["neto", 330, 1080, 0.95, "shout"], ["celular", 1600, 1000, 0.95, "happy"]])
say("tia", "laughs, sarcastic", "Fácil! É só ligar pra alguém e perguntar a hora.", shot={"scene": "sala", "cam": "wide"},
    stage={"neto": [-0.9, 5.0], "neta": [0.5, 4.7], "tia": [2.3, 5.3], "vo": [1.5, 5.6]})
say("neto", "sighs, sad", "O meu celular tá com zero por cento desde o Natal.", shot={"cam": "close", "on": "neto"})
say("tia", "nervous, laughs", "E o meu ficou no carro. E a chave do carro ficou no casaco... que ficou no carro.",
    shot={"cam": "close", "on": "tia"})
say("vo", "sweetly, nervous", "Então vale o relógio de pêndulo! Dez e quinze. Dá tempo de comer pudim, contar história, ver álbum de foto...",
    shot={"cam": "medium", "on": "vo"}, mood={"neta": "sarcastic"})
say("neta", "bossy, determined", "Ninguém come pudim antes de descobrir a hora certa. Maninho: a gente vai investigar.",
    move={"neta": [-0.2, 4.6]}, shot={"cam": "two", "on": "neta", "on2": "neto"})
say("neto", "excited, laughs", "EU sou o investigador! Você é a... assistente.", acao={"tipo": "pular"}, shot={"cam": "close", "on": "neto"})
say("neta", "offended, shouts", "Eu sou a CIENTISTA. Cientista não é assistente de NINGUÉM.", shot={"cam": "xclose", "on": "neta"})
say("celular", "offended, shouts", "Investigar o quê? Eu tô CERTO! Eu sou um celular!", shot={"cam": "close", "on": "celular"})
say("tia", "sarcastic, laughs", "Celular de vó, né... Esse aí ainda guarda flor de bom dia de dois mil e dezenove.",
    shot={"cam": "two", "on": "tia", "on2": "celular"})
say("celular", "crying, dramatically", "São QUARENTA E TRÊS flores! E cada uma tem um significado!", shot={"cam": "xclose", "on": "celular"})
say("neta", "curious, bossy", "Fato número um: o relógio parou às dez e quinze. Quem tava aqui na sala às dez e quinze?",
    acao={"tipo": "apontar", "alvo": CLOCK}, shot={"cam": "medium", "on": "neta"})
say("vo", "nervous, laughs", "Ninguém! Eu tava na cozinha... guardando o pudim. Quer dizer, olhando o pudim. Quer dizer... NINGUÉM.",
    shot={"cam": "close", "on": "vo"}, mood={"tia": "sarcastic"})
say("neto", "whispers, excited", "Ela falou ninguém três vezes. Isso é pista?", shot={"cam": "two", "on": "neto", "on2": "neta"})
say("neta", "whispers, sly", "Isso é vó.", shot={"cam": "close", "on": "neta"})

# ------------------------------------------------------------------------------------------------ geladeira
say("pote", "whispers, serious", "Psiu... daqui de dentro a gente escuta a casa inteira. Às dez e quinze, o relógio fez tic... e não fez TAC.",
    shot={"scene": "fridge", "cam": "wide"}, stage=FRIDGE, mood={"ovo": "scared"})
say("ovo", "gasps, nervous", "Não fez TAC?! Isso é pior que o escuro!", acao={"tipo": "tremer"}, shot={"cam": "close", "on": "ovo"})
say("pote", "whispers, suspicious", "E depois... um chinelo arrastando. Da sala pra cozinha. Shhhk, shhhk.", shot={"cam": "close", "on": "pote"})
say("limao", "sarcastic, grumbles", "Pote, nessa casa TODO mundo arrasta chinelo. Até eu, e eu nem tenho pé.", shot={"cam": "close", "on": "limao"})
say("pudim", "crying, dramatically", "Eu só sei de uma coisa: eu tô MOLE. A Tia me botou aqui às dez e eu preciso de DUAS horas!",
    shot={"cam": "close", "on": "pudim"})
say("ovo", "gasps, excited", "Então quem quer a virada mais TARDE... é a dona do pudim mole!", acao={"tipo": "apontar", "alvo": "pudim"},
    shot={"cam": "two", "on": "ovo", "on2": "pudim"})
say("pudim", "shouts, offended", "Ou quem quer COMER pudim firme! Pensa, Ovo!", shot={"cam": "xclose", "on": "pudim"})

# ------------------------------------------------------------------------------------------------ CAP 2 (cozinha / mesa)
chapter(2, "Os suspeitos", "Os suspeitos", Q, [["tia", 330, 1080, 0.9, "nervous"], ["pudim", 1600, 1000, 0.95, "sad"]])
say("neta", "bossy, sarcastic", "Suspeito número um: você, maninho. Você queria mais tempo pra jogar.",
    shot={"scene": "mesa", "cam": "wide"}, set={"trilha": False},
    stage={"neta": [0.5, 5.3], "neto": [1.6, 5.2], "vo": [-0.3, BACK], "tia": [-1.5, BACK]},
    acao={"tipo": "ameacar", "alvo": "neto"})
say("neto", "nervous, whining", "Eu?! Eu nem preciso daquele relógio! Eu tenho o meu, olha aqui no pulso!", shot={"cam": "close", "on": "neto"})
say("neta", "laughs, sarcastic", "Seu relógio é DESENHADO de caneta! E marca dez e meia desde TERÇA!", shot={"cam": "two", "on": "neta", "on2": "neto"})
say("neto", "sighs, proud", "É que ele é econômico. Não gasta pilha.", shot={"cam": "close", "on": "neto"})
say("neta", "sarcastic", "Anotado: relógio de caneta. Inocente... e ridículo.", shot={"cam": "medium", "on": "neta"})
say("neto", "gasps, excited", "Suspeita número dois: a TIA! O pudim dela tá mole e precisa de mais tempo!",
    acao={"tipo": "apontar", "alvo": "tia"}, move={"neto": [0.9, 5.3]}, shot={"cam": "wide", "move": "pan"}, mood={"tia": "scared"})
say("tia", "gasps, offended", "Calúnia! Eu cheguei às dez e VINTE! Quando eu cheguei, esse relógio já tava parado!",
    move={"tia": [-1.5, 5.9]}, shot={"cam": "close", "on": "tia"})
say("vo", "sighs, sarcastic", "Isso é verdade. Ela chegou atrasada. Como sempre.", shot={"cam": "close", "on": "vo"})
say("tia", "laughs, proud", "Atrasada não, mãe. Eu chego no horário da Tia.", shot={"cam": "two", "on": "tia", "on2": "vo"})
say("neta", "curious, suspicious", "Então por que a senhora abriu a geladeira quatro vezes nos últimos dez minutos?",
    move={"neta": [-0.5, 5.4]}, shot={"cam": "two", "on": "neta", "on2": "tia"})
say("tia", "nervous, whispers", "Pra ver se o pudim já tava firme... É ciência!", shot={"cam": "close", "on": "tia"})
say("neta", "shouts, offended", "Cientista aqui sou EU!", shot={"cam": "xclose", "on": "neta"})
say("neto", "whispers, curious", "Neta... se ninguém aqui mexeu no relógio... quem foi?", shot={"cam": "two", "on": "neto", "on2": "neta"})
say("neta", "determined, bossy", "O Pote ouviu um chinelo arrastando pra cozinha. Vamos voltar pro começo. Pra SALA!",
    shot={"cam": "medium", "on": "neta"})
say("vo", "nervous, shouts", "Na sala?! Na sala não tem nada! Quer dizer... tem o sofá, a almofada... nada demais!",
    shot={"cam": "close", "on": "vo"}, mood={"neta": "sarcastic", "neto": "sarcastic"})
ev("beat", 1.5, acao=[{"tipo": "sair", "quem": "neta", "para": "esquerda", "correndo": True},
                      {"tipo": "sair", "quem": "neto", "para": "esquerda", "correndo": True},
                      {"tipo": "sair", "quem": "vo", "para": "esquerda"}, {"tipo": "sair", "quem": "tia", "para": "esquerda"}],
   shot={"cam": "wide", "move": "still"}, sfx="run")

# ------------------------------------------------------------------------------------------------ CAP 3 (sala)
chapter(3, "O controle animado", "O controle animado", Q,
        [["controle", 330, 1000, 0.95, "smug"], ["almofada", 1600, 1000, 0.95, "gasp"]])
ev("beat", 2.2, shot={"scene": "sala", "cam": "wide"},
   stage={"neta": [-1.3, 4.8], "neto": [-2.2, 5.0], "vo": [2.0, 5.4], "tia": [2.8, 5.6]},
   acao=[{"tipo": "entrar", "quem": "neta", "de": "direita"}, {"tipo": "entrar", "quem": "neto", "de": "direita"},
         {"tipo": "entrar", "quem": "vo", "de": "direita"}, {"tipo": "entrar", "quem": "tia", "de": "direita"},
         {"tipo": "tremer", "quem": "almofada"}], mood={"almofada": "gasp"})
say("almofada", "grumbles, offended", "Até que enfim alguém chegou! Tem um negócio aqui atrás de mim pulando desde as DEZ E QUINZE!",
    acao={"tipo": "tremer"}, shot={"cam": "close", "on": "almofada"})
say("neta", "gasps, excited", "Dez e quinze?! Aparece, quem tá aí atrás!", acao={"tipo": "apontar", "alvo": "almofada"},
    move={"neta": [-1.1, 5.0]}, shot={"cam": "two", "on": "neta", "on2": "almofada"})
ev("beat", 1.5, shot={"cam": "two", "on": "controle", "on2": "almofada"}, stage={"controle": [-0.05, SY, SZ]},
   acao={"tipo": "pular", "quem": "controle"}, sfx="sting")
say("controle", "laughs, excited", "Liga, desliga, liga, desliga! Uhuuul! Pilha nova, nenê!", acao={"tipo": "pular"},
    shot={"cam": "close", "on": "controle"})
say("neto", "gasps, shouts", "O controle da vó FUNCIONA?! Ele tava morto desde o Natal!", shot={"cam": "xclose", "on": "neto"})
say("neta", "curious, bossy", "Controle... de onde veio essa pilha?", shot={"cam": "two", "on": "neta", "on2": "controle"})
say("controle", "nervous, laughs", "Eu não pergunto. Eu só agradeço!", shot={"cam": "close", "on": "controle"})
ev("beat", 1.4, shot={"cam": "two", "on": "pilha", "on2": "controle"}, stage={"pilha": [0.45, SY, SZ - 0.1]},
   acao={"tipo": "pular", "quem": "pilha"}, mood={"pilha": "panic"})
say("pilha", "crying, dramatically", "Eu vou contar TUDO! Eu morava no relógio de pêndulo desde março! Tic, tac, tic, tac... feliz da vida!",
    shot={"cam": "close", "on": "pilha"})
say("pilha", "nervous, whispers", "Às dez e quinze, uma mão me tirou de lá... e me enfiou nesse controle barulhento!",
    shot={"cam": "medium", "on": "pilha"}, mood={"controle": "smug"})
say("controle", "offended, laughs", "Barulhento não. ANIMADO.", shot={"cam": "close", "on": "controle"})
say("neto", "whispers, excited", "Que mão? De quem era a mão?", shot={"cam": "close", "on": "neto"})
say("pilha", "whispers, suspicious", "Uma mão com esmalte cor-de-rosa... e um anel bem antigo, de ouro.", shot={"cam": "xclose", "on": "pilha"},
    sfx="sting", mood={"tia": "scared", "neta": "scared"})
say("tia", "gasps, curious", "Esmalte cor-de-rosa?! Mas o único esmalte rosa dessa casa é o que escreve nome no fundo dos potes...",
    shot={"cam": "close", "on": "tia"})
say("neta", "gasps", "...da VÓ.", shot={"cam": "xclose", "on": "neta"})
say("vo", "nervous, laughs", "Gente! Quanta gente nesse mundo usa esmalte rosa, né?", acao={"tipo": "esconder", "quem": "vo", "atras": "tia"},
    shot={"cam": "two", "on": "vo", "on2": "tia"})
say("tia", "sarcastic", "Nessa casa? Só a senhora, mãe.", acao={"tipo": "apontar", "alvo": "vo"}, shot={"cam": "close", "on": "tia"})
say("neto", "screams, shocked", "A VÓ parou o relógio?!", shot={"cam": "xclose", "on": "neto", "fx": ["shake"]})
ev("beat", 1.2, shot={"cam": "medium", "on": "vo"}, acao={"tipo": "aparecer", "quem": "vo"}, mood={"vo": "sad"})
say("vo", "sighs, sad", "...Tá bom. Fui eu.", shot={"cam": "close", "on": "vo"}, sfx="sad", mood={"neto": "sad", "neta": "sad"})

# ------------------------------------------------------------------------------------------------ CAP 4 (sala)
chapter(4, "Por que, vó?", "Por que, vó?", Q, [["vo", 330, 1120, 0.85, "sad"], ["neto", 1600, 1080, 0.95, "sad"]])
say("neta", "sad, curious", "Mas por quê, vó? A senhora AMA a virada.", shot={"scene": "sala", "cam": "two", "on": "neta", "on2": "vo"}, move={"neta": [0.9, 4.9]},
    stage={"neta": [-1.2, 4.8], "neto": [-2.1, 5.0], "vo": [1.9, 5.2], "tia": [2.8, 5.6]})
say("vo", "crying, sweetly", "Porque quando o ano acaba... as férias acabam logo depois. E vocês vão embora.", shot={"cam": "close", "on": "vo"})
say("vo", "sighs, sweetly", "Esse foi o ano mais barulhento dessa casa. Colchão na sala, briga pela tomada, mala que não fechava...",
    shot={"cam": "medium", "on": "vo"}, mood={"neto": "happy", "neta": "happy"})
say("vo", "whispers, crying", "Aí eu pensei: se o relógio parar... o ano fica mais um pouquinho.", shot={"cam": "close", "on": "vo"},
    mood={"tia": "sad"})
say("neto", "whispers, moved", "Vó... ninguém nunca parou o tempo por mim.", shot={"cam": "close", "on": "neto"})
say("neta", "sweetly", "Vó, o ano acaba. Mas a gente não acaba. A gente vai... e volta.", acao={"tipo": "segurar_mao", "com": "vo"},
    shot={"cam": "two", "on": "neta", "on2": "vo"})
say("neto", "excited, laughs", "E volta com MAIS bagunça! A senhora vai ver!", acao={"tipo": "pular"}, shot={"cam": "close", "on": "neto"})
say("tia", "laughs, moved", "E eu fico, mãe. Com os seus potes.", shot={"cam": "close", "on": "tia"}, mood={"vo": "happy"})
say("vo", "crying, laughs", "Ô, minha filha... devolve UM, pelo menos.", shot={"cam": "close", "on": "vo"})
say("almofada", "crying, dramatically", "Para, gente, que eu sou de espuma e tô ENCHARCADA de emoção!", shot={"cam": "close", "on": "almofada"})
ev("beat", 1.4, shot={"cam": "close", "on": "celular"}, acao={"tipo": "pular", "quem": "celular"}, sfx="meianoite",
   stage={"celular": [1.15, SY, SZ]}, mood={"celular": "excited"})
say("celular", "shouts, excited", "PLIM PLIM! FELIZ ANO NOVOOO! Meia-noite em PONTO!", acao={"tipo": "pular"},
    shot={"cam": "xclose", "on": "celular", "fx": ["shake"]}, mood={"vo": "scared", "neto": "scared", "neta": "scared", "tia": "scared"})
say("neto", "screams, crying", "PERDEMOS A VIRADA?!", shot={"cam": "wide", "fx": ["shake"]}, acao={"tipo": "cair"})
say("vo", "crying, dramatically", "Eu fiz a minha família perder a virada... por causa de um relógio...", shot={"cam": "close", "on": "vo"},
    acao={"tipo": "soltar", "quem": "neta"}, sfx="sad")

# ------------------------------------------------------------------------------------------------ CAP 5 (sala)
chapter(5, "Quinze minutos", "Quinze minutos", Q, [["celular", 330, 1000, 0.95, "nervous"], ["neta", 1600, 1080, 0.95, "shout"]])
say("neta", "shouts, bossy", "Celular! Você tem CERTEZA que é meia-noite?!", shot={"scene": "sala", "cam": "two", "on": "neta", "on2": "celular"},
    move={"neta": [0.6, 5.0]})
say("celular", "nervous, whispers", "Bom... certeza, certeza... A vó me adiantou quinze minutos. Pra nunca perder o ônibus da feira.",
    shot={"cam": "close", "on": "celular"}, mood={"vo": "scared"})
say("tia", "gasps, shouts", "QUINZE minutos?! Então são...", shot={"cam": "close", "on": "tia"})
say("neta", "excited, shouts", "Meia-noite menos quinze: ONZE E QUARENTA E CINCO! A gente ainda tem QUINZE MINUTOS!",
    shot={"cam": "xclose", "on": "neta"}, clock="23:45", sfx="sting")
say("vo", "gasps, laughs", "Eu esqueci que eu tinha adiantado! Ai, essa minha cabeça!", shot={"cam": "close", "on": "vo"},
    mood={"neto": "happy"})
say("neto", "laughs, shouts", "A senhora PAROU um relógio e ADIANTOU o outro! Vó, a senhora é um CAOS!", shot={"cam": "two", "on": "neto", "on2": "vo"})
say("vo", "laughs, sweetly", "Eu sou uma vó, meu filho.", shot={"cam": "close", "on": "vo"})
say("neta", "bossy, excited", "Plano! A pilha volta pro relógio, a gente acerta o ponteiro e todo mundo aqui na frente antes da meia-noite!",
    shot={"cam": "medium", "on": "neta"})
say("controle", "crying, shouts", "E EU?! Vou começar o ano SEM PILHA?!", shot={"cam": "close", "on": "controle"})
say("pilha", "sighs, sweetly", "Calma, controle. Tem pilha nova na gaveta da cozinha. Eu vou pra casa.", shot={"cam": "two", "on": "pilha", "on2": "controle"})
say("neto", "excited, shouts", "Deixa comigo! Operação PÊNDULO!", acao={"tipo": "ir_ate", "alvo": "pilha"}, shot={"cam": "medium", "on": "neto"},
    clock="23:47")
ev("beat", 2.0, shot={"cam": "wide", "move": "pan"}, move={"neto": [-1.7, 7.6], "pilha": [-2.0, 1.25, 8.35]},
   leave=["controle"], sfx="run", clock="23:48")
say("pilha", "excited, laughs", "Tic... TAC! Voltei pra casa! Que saudade do meu pêndulo!", shot={"cam": CLOCK_CAM, "move": "still"},
    set={"relogio": "23:48", "relogio_anda": True}, sfx="tick")
say("vo", "sweetly, determined", "Onze e quarenta e oito. Agora sim: a hora certa da minha casa.", move={"vo": [-0.9, 6.3]},
    shot={"cam": "two", "on": "vo", "on2": "neto"}, clock="23:48")

# ------------------------------------------------------------------------------------------------ geladeira 2
say("pudim", "gasps, excited", "Gente! Eu tô... FIRME! Pela primeira vez na vida, eu cheguei na HORA!", shot={"scene": "fridge", "cam": "wide"},
    stage=FRIDGE, clock="23:53", acao={"tipo": "pular"}, mood={"ovo": "happy"})
say("ovo", "excited, panicking", "Faltam sete minutos! Ninguém fecha essa porta! Eu quero VER!", shot={"cam": "close", "on": "ovo"},
    acao={"tipo": "pular"})
say("limao", "grumbles, sarcastic", "Eu não vou chorar na virada. Eu sou um limão de respeito.", shot={"cam": "close", "on": "limao"})
say("pote", "laughs, sarcastic", "Você diz isso todo ano, Limão. E todo ano termina espremido.", shot={"cam": "close", "on": "pote"})

# ------------------------------------------------------------------------------------------------ CAP 6 (sala)
chapter(6, "A contagem", "A contagem da vó", "23:59", [["vo", 330, 1120, 0.85, "happy"], ["pilha", 1600, 1000, 0.95, "heroic"]])
ev("beat", 2.2, shot={"scene": "sala", "cam": "wide", "fx": ["warm"]}, set={"relogio": "23:59", "relogio_anda": True},
   stage={"vo": [-1.2, 6.6], "neta": [-0.2, 5.6], "neto": [0.7, 5.4], "tia": [1.6, 5.7], "celular": [1.15, SY, SZ],
          "almofada": [-0.55, SY, SZ]},
   leave=["pilha"], clock="23:59", sfx="tick")
say("neto", "excited, sweetly", "Vó, a senhora conta! O relógio é seu!", shot={"cam": "two", "on": "neto", "on2": "vo"})
say("vo", "sweetly, laughs", "Eu? ...Tá bom. Mas todo mundo junto. Dez... nove... oito...", shot={"cam": "close", "on": "vo"},
    mood={"neta": "excited", "neto": "excited", "tia": "excited"})
say("neta", "excited, shouts", "Sete... seis... CINCO!", shot={"cam": "close", "on": "neta"})
say("neto", "excited, shouts", "Quatro... TRÊS!", acao={"tipo": "pular"}, shot={"cam": "close", "on": "neto"})
say("tia", "excited, shouts", "DOIS... UM!", shot={"cam": "close", "on": "tia"})
ev("beat", 3.6, shot={"cam": "wide", "fx": ["confetti", "warm"]}, sfx="meianoite", clock="00:00",
   set={"relogio": "00:00", "relogio_anda": True},
   mood={n: "happy" for n in ("vo", "tia", "neto", "neta", "celular", "almofada")},
   acao=[{"tipo": "pular", "quem": "neto"}, {"tipo": "pular", "quem": "neta"}, {"tipo": "pular", "quem": "tia"}])
say("vo", "laughs, sweetly", "FELIZ ANO NOVO, minha família!", shot={"cam": "close", "on": "vo", "fx": ["confetti"]})
say("neto", "shouts, excited", "FELIZ ANO NOOOVO!", acao={"tipo": "pular"}, shot={"cam": "two", "on": "neto", "on2": "neta", "fx": ["confetti"]},
    mood={"neta": "happy"})
say("neta", "laughs, sweetly", "Feliz Ano Novo, vó! E feliz ano velho também, que foi bom demais.", shot={"cam": "close", "on": "neta", "fx": ["confetti"]})
say("tia", "laughs", "Feliz Ano Novo, mãe! E esse relógio nunca mais para.", shot={"cam": "close", "on": "tia", "fx": ["confetti"]})
say("celular", "cheerfully, laughs", "Feliz Ano Novo! ...Agora é de verdade, gente. Juro.", shot={"cam": "close", "on": "celular", "fx": ["confetti"]})
say("almofada", "crying, laughs", "Feliz Ano Novo! Alguém me torce, que eu tô molhada de tanto chorar!", shot={"cam": "close", "on": "almofada"})
say("ovo", "laughs, excited", "Feliz Ano Novo! A gente VIU! A gente viu a virada!", shot={"scene": "fridge", "cam": "wide", "fx": ["confetti"]},
    stage=FRIDGE, mood={"pote": "happy", "limao": "happy", "pudim": "happy"}, acao={"tipo": "pular"})
say("limao", "crying, sarcastic", "Feliz Ano Novo... Tá. Tô chorando. Mas é suco, não é lágrima.", shot={"cam": "close", "on": "limao"})
say("pote", "dramatically, proud", "Feliz Ano Novo, família! Que venha mais um ano de pote com o nome da vó no fundo!",
    shot={"cam": "close", "on": "pote", "fx": ["confetti"]})
say("pudim", "laughs, proud", "Feliz Ano Novo! E pra constar: eu cheguei FIRME na virada.", shot={"cam": "close", "on": "pudim"})
say("neto", "whispers, mischievously", "Vó... a senhora vai adiantar o celular de novo?", shot={"scene": "sala", "cam": "two", "on": "neto", "on2": "vo"},
    mood={"vo": "sneaky"})
say("vo", "whispers, mischievously", "Só uns cinco minutinhos.", shot={"cam": "close", "on": "vo"})
say("ovo", "whispers, curious", "Ei, você aí... percebeu que a vó tava estranha desde o comecinho? Volta lá pra ver!",
    shot={"scene": "fridge", "cam": "xclose", "on": "ovo"}, mood={"pote": "happy"})

ep = {
    "slug": "especial-virada-da-vo",
    "title": "Ano Novo na casa da vó: ninguém sabe que horas são",
    "arc": "especial",
    "part": 2,
    "ending": "final_feliz",
    "scene": "sala",
    "star": "vo",
    "clock": Q,
    "first_chapter": "O relógio parou",
    "tail": 7.0,
    "detalhes": ["relógio de pêndulo parado", "hora certa", "pilha do relógio", "controle remoto com pilha", "celular adiantado",
                 "relógio desenhado de caneta", "pudim mole", "contagem regressiva da vó", "esmalte rosa"],
    "end_card": ["CONTINUA NOS SHORTS", "Férias na casa da vó"],
    "characters": {
        "vo": {"pitch": 1.0, "speed": 1.05}, "neta": {"pitch": 1.0, "speed": 1.08}, "neto": {"pitch": 1.0, "speed": 1.08},
        "tia": {"pitch": 1.0, "speed": 1.06}, "ovo": {"pitch": 1.1, "speed": 1.1}, "pote": {"pitch": 1.0, "speed": 1.06},
        "limao": {"pitch": 0.97, "speed": 1.05}, "pudim": {"pitch": 1.0, "speed": 1.05}, "celular": {"pitch": 1.0, "speed": 1.08},
        "almofada": {"pitch": 1.0, "speed": 1.06}, "controle": {"pitch": 1.0, "speed": 1.08}, "pilha": {"pitch": 1.0, "speed": 1.06},
    },
    "thumbs": [  # A = the vó mid-shout in front of the stopped clock; B = only the face changes (neta); C = only the text changes
        {"line": {"who": "vo", "tone": "gasps, shouts", "text": "x", "shot": {"scene": "sala", "cam": [0.87, 1.55, 520, 3.4]},
                  "set": {"relogio": "22:15", "relogio_anda": False}, "stage": {"vo": [0.65, 4.8]}},
         "talk": 0.85, "text": ["QUE HORAS", "SÃO?!"], "tx": 1490, "ty": 230, "tw": 760},
        {"line": {"who": "neta", "tone": "gasps, shouts", "text": "x", "shot": {"scene": "sala", "cam": [0.87, 1.1, 520, 3.4]},
                  "set": {"relogio": "22:15", "relogio_anda": False}, "stage": {"neta": [0.65, 4.8]}},
         "talk": 0.85, "text": ["QUE HORAS", "SÃO?!"], "tx": 1490, "ty": 230, "tw": 760},
        {"line": {"who": "vo", "tone": "gasps, shouts", "text": "x", "shot": {"scene": "sala", "cam": [0.87, 1.55, 520, 3.4]},
                  "set": {"relogio": "22:15", "relogio_anda": False}, "stage": {"vo": [0.65, 4.8]}},
         "talk": 0.85, "text": ["O RELÓGIO", "PAROU!"], "tx": 1490, "ty": 230, "tw": 760},
    ],
    "lines": L,
}
out = Path(__file__).with_name(ep["slug"] + ".json")
out.write_text(json.dumps(ep, ensure_ascii=False, indent=1))
print("wrote", out, len([l for l in L if l.get("who")]), "lines")
