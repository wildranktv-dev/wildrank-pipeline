#!/usr/bin/env python3
"""Builds cartoon/especial/especial-ceia-da-vo.json — the NEW long special "A Ceia da Vó" (owner, 25/12/2026 18:16 + 18:22:
the night of the ceia that the Shorts never showed, investigation, twists, "Feliz Natal", 16:9, sáb 26/12 19:30).

Nothing here retells a Short: the Shorts' events are memories/inside jokes (the Frangão "vestido de peru", the suco de
uva "ESCONDER DA TIA", the Ovo's fear of the dark, the Peru who arrived thinking he was a guest, the 1% phone). The coxa
dispute of parte 13 happens AFTER this special (the last lines lead into it).

    python cartoon/especial/build_ceia.py      (writes the JSON next to this file)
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
TY = 0.82  # table top
FRIDGE = {"pudim": [-1.2, TOP, ZC], "pave": [1.2, TOP, ZC], "ovo": [-0.95, MID, ZC], "pote": [1.65, MID, ZC], "limao": [-0.3, BOT, ZC]}
TRAVESSA = [0.4, MID, ZC + 0.05]
KID = 0.42  # the netos stand on a chair behind the table (their heads clear the plates)
BACK = 7.75  # people standing behind the table

# ------------------------------------------------------------------------------------------------ PRÓLOGO (23:00)
say("vo", "cheerfully, excited", "Onze horas! Hora de esquentar o peru da ceia! Neta, segura a porta pra vó.",
    shot={"scene": "fridge", "cam": "wide", "pov": ["vo", "neta"]}, stage=FRIDGE, set={"travessa": TRAVESSA}, clock="23:00")
say("neta", "curious, nervous", "Vó... cadê o peru? A travessa tá VAZIA!",
    shot={"cam": "wide", "pov": ["vo", "neta"], "move": "still"}, mood={"vo": "neutral", "ovo": "scared", "pote": "scared"})
say("vo", "gasps, shouts", "CADÊ O MEU PERUUU?!", shot={"cam": "wide", "pov": ["vo"], "fx": ["shake"]},
    mood={"ovo": "scared", "pote": "scared", "pudim": "scared", "limao": "scared", "pave": "scared"})
say("ovo", "screams, panicking", "LEVARAM O PERU! Quem vai ser o PRÓXIMO?!", acao={"tipo": "tremer"},
    shot={"cam": "close", "on": "ovo"}, mood={"pote": "scared"})

chapter(None, "A CEIA DA VÓ", "", "23:00", [["peru2", 300, 1000, 0.95, "nervous"], ["ovo", 1650, 1000, 1.1, "scared"]],
        kicker="ESPECIAL DE NATAL", sub="o peru sumiu antes da meia-noite")

# ------------------------------------------------------------------------------------------------ CAP 1 (23:02)
chapter(1, "Ninguém sai desta cozinha", "Ninguém sai desta cozinha", "23:02",
        [["neta", 330, 1060, 0.95, "shout"], ["tia", 1600, 1080, 0.9, "happy"]])
say("tia", "laughs, curious", "Que gritaria é essa, mãe? A ceia nem começou!",
    shot={"scene": "mesa", "cam": "wide"}, set={"trilha": False},
    stage={"vo": [-0.2, BACK], "neto": [0.95, KID, BACK], "neta": [2.45, BACK - 0.3], "tia": [-1.5, BACK], "peru2": [1.65, TY, 6.55]},
    acao={"tipo": "entrar", "quem": "tia", "de": "esquerda"}, mood={"vo": "sad", "neta": "scared"}, clock="23:02")
say("vo", "crying, dramatically", "O peru SUMIU, minha filha! Uma hora antes da meia-noite!", mood={"tia": "scared"})
say("neto", "gasps, excited", "Sem peru não tem ceia? Então a gente come o PUDIM primeiro?!", acao={"tipo": "pular"})
say("vo", "shouts, offended", "NADA de pudim! Peru na mesa à meia-noite. Desde mil novecentos e setenta e quatro!",
    mood={"neto": "scared"})
say("neta", "shouts, bossy", "Ninguém sai desta cozinha! A partir de agora... eu sou a DETETIVE.",
    move={"neta": [0.6, 5.3]}, acao={"tipo": "apontar", "alvo": "tia"}, shot={"cam": "medium", "on": "neta"})
say("tia", "laughs, sarcastic", "Detetive de pijama, é?", shot={"cam": "two", "on": "tia", "on2": "neta"})
say("neta", "mischievously", "Detetive de pijama não perde nada, Tia. Nem suco de uva escondido.",
    shot={"cam": "close", "on": "neta"})
say("tia", "gasps, offended", "Eu?! Eu nem SABIA que tinha suco!", mood={"neta": "sarcastic"})
say("neto", "whispers, excited", "Vó, eu ajudo! Eu tenho a lanterna do celular... com dois por cento de bateria.",
    shot={"cam": "close", "on": "neto"})
say("vo", "sighs, determined", "Cinquenta e oito minutos. Achem o meu peru.", shot={"cam": "close", "on": "vo"}, mood={"neto": "excited"})

# ------------------------------------------------------------------------------------------------ geladeira (23:05)
say("pote", "whispers, serious", "Calma, gente. Já vi peru ir pro forno, já vi peru ir pra mesa... mas sumir? NUNCA.",
    shot={"scene": "fridge", "cam": "wide"}, clock="23:05", mood={"ovo": "scared"})
say("ovo", "nervous, panicking", "E se foi um BICHO? E se foi um FANTASMA de Natal?!", acao={"tipo": "tremer"})
say("limao", "sarcastic, grumbles", "Fantasma não come peru, Ovo. Quem some com peru... é PARENTE.")
say("pudim", "dramatically, laughs", "Ai, que tragédia... Sem peru, a estrela da ceia volta a ser EU.",
    shot={"cam": "close", "on": "pudim"})
say("pote", "gasps, suspicious", "Hum... quem ganha com o sumiço do peru... é o PUDIM.", acao={"tipo": "apontar", "alvo": "pudim"},
    shot={"cam": "two", "on": "pote", "on2": "pudim"}, mood={"pudim": "scared"})
say("pudim", "shouts, offended", "COMO É QUE É?! Eu nem tenho PERNA, meu filho!", shot={"cam": "close", "on": "pudim"})
say("pave", "nervous, whispers", "Gente... eu vi uma coisa. Quando a luz apagou, alguém passou pela porta pingando MOLHO.",
    shot={"cam": "close", "on": "pave"}, mood={"ovo": "scared", "pote": "scared"})
say("ovo", "screams", "Quando a luz APAGA?! Você ficou acordado no ESCURO?!", shot={"cam": "xclose", "on": "ovo"})
say("pave", "sighs, sad", "Sem leite eu nem durmo, Ovo.", shot={"cam": "two", "on": "pave", "on2": "pudim"})

# ------------------------------------------------------------------------------------------------ CAP 2 (23:10)
chapter(2, "Os suspeitos", "Os suspeitos", "23:10", [["neto", 330, 1080, 0.95, "sad"], ["peru2", 1600, 1000, 0.95, "smirk"]])
say("neta", "bossy, sarcastic", "Suspeito número um: você, maninho. Por que a sua camiseta tem MOLHO?",
    shot={"scene": "mesa", "cam": "wide"}, clock="23:10", acao={"tipo": "ameacar", "alvo": "neto"},
    stage={"neta": [0.4, 5.3], "neto": [1.6, 5.2], "vo": [-0.2, BACK], "tia": [-1.5, BACK], "peru2": [1.65, TY, 6.55],
           "sacola": [-2.6, 6.2]})
say("neto", "nervous, whining", "É do molho da panela! Eu só lambi a COLHER! Uma vez! ...Tá, três.",
    shot={"cam": "close", "on": "neto"})
say("neta", "sarcastic", "Anotado: lambedor de colher. Suspeita número dois... a Tia. E essa sacola GIGANTE.",
    move={"neta": [-1.2, 5.3]}, acao={"tipo": "apontar", "alvo": "sacola"}, shot={"cam": "wide", "move": "pan"},
    mood={"tia": "scared"})
say("tia", "laughs, nervous", "Isso aqui? São só uns potinhos... pra levar a sobra da ceia.",
    move={"tia": [-2.0, 6.6]}, shot={"cam": "two", "on": "tia", "on2": "sacola"})
say("neta", "shouts", "QUINZE potinhos?! A ceia nem começou e a senhora já tá levando SOBRA?!",
    shot={"cam": "xclose", "on": "neta"})
say("vo", "gasps, offended", "Peraí... esses potes são MEUS! Olha o meu nome no fundo, de esmalte!",
    shot={"cam": "close", "on": "vo"}, mood={"tia": "sad"})
say("tia", "whispers, sheepish", "É que eu nunca devolvi, mãe...", shot={"cam": "close", "on": "tia"})
say("neta", "mischievously", "Ladra de pote... mas peru não cabe nessa sacola. Próximo suspeito!",
    shot={"cam": "medium", "on": "neta"})
say("neto", "gasps, excited", "O FRANGÃO! Ele sempre quis ser o peru!", acao={"tipo": "apontar", "alvo": "peru2"},
    shot={"cam": "two", "on": "neto", "on2": "peru2"}, mood={"peru2": "scared"})
say("peru2", "sarcastic, offended", "Eu?! Eu passei a noite inteira aqui na pontinha da mesa. Pergunta pra farofa.",
    shot={"cam": "close", "on": "peru2"})
say("neta", "curious", "A farofa não fala, Frangão.", move={"neta": [0.9, 5.4]}, shot={"cam": "two", "on": "neta", "on2": "peru2"})
say("peru2", "whispers, mischievously", "Pois é. Álibi perfeito.", shot={"cam": "xclose", "on": "peru2"})
say("neta", "shouts, bossy", "Anotado: MUITO suspeito!", shot={"cam": "medium", "on": "neta"}, mood={"peru2": "nervous"})

# ------------------------------------------------------------------------------------------------ CAP 3 (23:21)
chapter(3, "A trilha de molho", "A trilha de molho", "23:21", [["pisca", 330, 980, 0.95, "excited"], ["presente", 1600, 1000, 0.95, "sad"]])
say("neto", "gasps, excited", "Neta! Olha o chão! Pingos de molho... saindo da geladeira!",
    shot={"scene": "cozinha", "cam": [0.6, 1.2, 380, 2.4]}, clock="23:21", set={"trilha": True},
    stage={"neto": [0.6, 7.6], "neta": [-0.6, 7.9], "vo": [-1.7, 8.3], "tia": [1.8, 8.6]},
    acao={"tipo": "apontar", "alvo": [1.8, 0.0, 10.6]}, mood={"neta": "excited"})
say("vo", "whispers, gasps", "O molho do meu peru... temperado desde sexta-feira!", shot={"cam": "close", "on": "vo"})
say("neta", "bossy, excited", "Seguindo a trilha! Todo mundo comigo. Em fila!", shot={"cam": "medium", "on": "neta"})
ev("beat", 1.5, acao=[{"tipo": "sair", "quem": "neta", "para": "esquerda"}, {"tipo": "sair", "quem": "neto", "para": "esquerda"},
          {"tipo": "sair", "quem": "vo", "para": "esquerda"}, {"tipo": "sair", "quem": "tia", "para": "esquerda"}],
   shot={"cam": "wide", "move": "still"})
ev("beat", 2.4, shot={"scene": "sala", "cam": "wide"}, set={"trilha": True},
   stage={"presente": [-2.2, 6.85], "peru2": [-2.2, 6.85], "pisca": [-3.0, 1.05, 7.05],
          "neta": [0.2, 4.7], "neto": [1.3, 4.9], "vo": [2.3, 5.2], "tia": [3.2, 5.5]},
   acao=[{"tipo": "esconder", "quem": "peru2", "atras": "presente"},
         {"tipo": "entrar", "quem": "neta", "de": "direita"}, {"tipo": "entrar", "quem": "neto", "de": "direita"},
         {"tipo": "entrar", "quem": "vo", "de": "direita"}, {"tipo": "entrar", "quem": "tia", "de": "direita"}], clock="23:24")
say("pisca", "excited, dramatically", "PSIU! Aqui em cima! Eu vi TUDO! ...Bom, metade. Eu pisco.",
    shot={"cam": "close", "on": "pisca"}, mood={"neta": "excited"})
say("neta", "gasps, excited", "O pisca-pisca do ano passado é TESTEMUNHA?!", shot={"cam": "medium", "on": "neta"})
say("pisca", "nervous, whispers", "Passou uma sombra redondinha, cheirando a alho... e entrou debaixo da árvore. E não saiu MAIS.",
    shot={"cam": "two", "on": "pisca", "on2": "presente"})
say("tia", "whispers, nervous", "Debaixo da árvore? Mas ali só tem presente...", shot={"cam": "close", "on": "tia"})
say("presente", "grumbles, offended", "Presente, não! Papel reaproveitado. NOVE Natais nesse papel! E tem alguém aqui atrás pisando no meu laço!",
    shot={"cam": "close", "on": "presente"})
say("neta", "shouts, bossy", "Quem tá aí atrás?! Aparece, em nome da DETETIVE!", acao={"tipo": "apontar", "alvo": "presente"},
    move={"neta": [-0.8, 5.2]}, shot={"cam": "two", "on": "neta", "on2": "presente"})

# ------------------------------------------------------------------------------------------------ CAP 4 (23:31)
chapter(4, "O culpado?", "O culpado?", "23:31", [["peru2", 330, 1000, 0.95, "scared"], ["neta", 1600, 1080, 0.95, "sly"]])
ev("beat", 1.6, shot={"scene": "sala", "cam": "two", "on": "peru2", "on2": "presente"}, acao={"tipo": "aparecer", "quem": "peru2"},
   mood={"peru2": "scared"}, clock="23:31", sfx="sting")
say("peru2", "nervous, laughs", "Glu... glu? Eu sou o peru! O verdadeiro! Pode me levar pra mesa!", acao={"tipo": "pular"},
    shot={"cam": "close", "on": "peru2"})
say("neta", "sarcastic", "Peru com ETIQUETA escrito frangão?", shot={"cam": "two", "on": "neta", "on2": "peru2"})
say("vo", "shouts, offended", "Frangão! Onde tá o meu peru?! Fala!", move={"vo": [-0.1, 5.6]}, acao={"tipo": "ameacar", "alvo": "peru2"},
    shot={"cam": "two", "on": "vo", "on2": "peru2"})
say("peru2", "crying, dramatically", "Eu não fiz NADA! Ninguém levou o peru, dona vó... Ele saiu ANDANDO. Sozinho.",
    shot={"cam": "close", "on": "peru2"}, sfx="sting", mood={"vo": "scared"})
say("neto", "gasps", "O peru... ANDA?!", shot={"cam": "xclose", "on": "neto"})
say("peru2", "sighs, sarcastic", "Anda, fala e ronca na prateleira. Ele passou por mim e disse: guarda o meu lugar. Aí eu guardei. Sentado nele.",
    shot={"cam": "medium", "on": "peru2"})
say("tia", "gasps, dramatically", "Ele FUGIU! Ficou sabendo do forno e fugiu!", shot={"cam": "close", "on": "tia"})
say("vo", "crying, sad", "Meu peru fugiu de mim... em pleno Natal...", shot={"cam": "close", "on": "vo"}, sfx="sad",
    mood={"neto": "sad", "neta": "sad"})
say("neta", "determined, bossy", "Ninguém foge da detetive. A trilha continua... pro quarto da vó!", shot={"cam": "medium", "on": "neta"})
ev("beat", 1.5, acao=[{"tipo": "sair", "quem": "neta", "para": "esquerda"}, {"tipo": "sair", "quem": "neto", "para": "esquerda"},
          {"tipo": "sair", "quem": "vo", "para": "esquerda"}, {"tipo": "sair", "quem": "tia", "para": "esquerda"}],
   shot={"cam": "wide"})

# ------------------------------------------------------------------------------------------------ geladeira 2 (23:38)
say("ovo", "whispers, excited", "Pote! O peru não foi roubado! Ele saiu ANDANDO!", shot={"scene": "fridge", "cam": "wide"},
    clock="23:38", acao={"tipo": "pular"})
say("pote", "sighs, thoughtful", "Eu desconfiei. Hoje à tarde, a vó parou aqui na frente da porta... e falou sozinha.",
    shot={"cam": "close", "on": "pote"})
say("limao", "sarcastic", "A vó fala sozinha o dia inteiro, Pote.", shot={"cam": "close", "on": "limao"})
say("pote", "whispers, sad", "Ela disse: esse ano a ceia vai sem a toalha... sem ela, nem parece Natal. E o peru ficou quietinho. A noite toda.",
    shot={"cam": "two", "on": "pote", "on2": "ovo"}, mood={"ovo": "sad"})
say("pudim", "curious, dramatically", "Que toalha? A de crochê? A de plástico com morango?", shot={"cam": "close", "on": "pudim"})
say("pote", "whispers", "Não sei... mas aposto que o peru sabia.", shot={"cam": "xclose", "on": "pote"}, mood={"pudim": "scared"})

# ------------------------------------------------------------------------------------------------ CAP 5 (23:44)
chapter(5, "O guarda-roupa que treme", "O guarda-roupa que treme", "23:44",
        [["guarda", 1580, 1060, 0.62, "nervous"], ["neto", 330, 1080, 0.95, "shout"]])
ev("beat", 2.4, shot={"scene": "quarto", "cam": "wide"}, set={"trilha": True},
   stage={"guarda": [0.0, 7.0], "neta": [-1.2, 5.5], "neto": [-2.1, 5.2], "vo": [-2.9, 5.8], "tia": [-3.7, 6.2]},
   acao=[{"tipo": "entrar", "quem": "neta", "de": "esquerda"}, {"tipo": "entrar", "quem": "neto", "de": "esquerda"},
         {"tipo": "entrar", "quem": "vo", "de": "esquerda"}, {"tipo": "entrar", "quem": "tia", "de": "esquerda"},
         {"tipo": "tremer", "quem": "guarda"}], clock="23:44", mood={"guarda": "nervous"})
say("neto", "whispers, scared", "A trilha acaba... no quarto da vó.", shot={"cam": "close", "on": "neto"})
say("neta", "whispers, curious", "No guarda-roupa. E ele tá TREMENDO.", acao={"tipo": "apontar", "alvo": "guarda"},
    shot={"cam": "two", "on": "neta", "on2": "guarda"}, mood={"guarda": "nervous"})
say("guarda", "nervous, shouts", "Não tem NINGUÉM aqui dentro! E se tivesse, não seria um peru!", acao={"tipo": "tremer"},
    shot={"cam": "close", "on": "guarda"})
say("vo", "curious, sarcastic", "Guarda-roupa... eu te conheço há cinquenta anos. Você mente muito mal.",
    move={"vo": [-1.9, 5.9]}, shot={"cam": "two", "on": "vo", "on2": "guarda"})
say("guarda", "crying, nervous", "Ele me pediu segredo, dona vó! Disse que era SURPRESA!", shot={"cam": "close", "on": "guarda"},
    mood={"vo": "scared"})
say("tia", "gasps, curious", "Surpresa?", shot={"cam": "close", "on": "tia"})
say("neta", "shouts, excited", "Abre, guarda-roupa! Em nome da DETETIVE!", acao={"tipo": "abrir", "quem": "guarda"},
    shot={"cam": "wide"}, mood={"guarda": "scared"})

# ------------------------------------------------------------------------------------------------ CAP 6 (23:51)
chapter(6, "O que tinha no guarda-roupa", "O que tinha no guarda-roupa", "23:51",
        [["vo", 330, 1120, 0.85, "stern"], ["tia", 1600, 1080, 0.9, "shout"]])
ev("beat", 1.8, shot={"scene": "quarto", "cam": "close", "on": "peru", "zoom": 1.25}, stage={"peru": [0.0, 0.24, 6.85]},
   set={"enrolado": True}, clock="23:51", sfx="magic", mood={"peru": "nervous"})
say("peru", "laughs, nervous", "Oi, gente... Feliz quase Natal? Eu... meio que fiquei preso.", shot={"cam": "close", "on": "peru", "zoom": 1.25})
say("vo", "gasps", "Peru?! O que você tá fazendo no meu guarda-roupa?!", shot={"cam": "close", "on": "vo"})
say("peru", "sighs, sweetly", "A senhora falou que a ceia ia sem a toalha... e que sem ela não parecia Natal. Então eu vim buscar.",
    shot={"cam": "medium", "on": "peru"}, sfx="sting", mood={"vo": "sad", "tia": "sad"})
say("tia", "whispers, moved", "Mãe... é a toalha bordada. A do seu primeiro Natal com o pai.", shot={"cam": "close", "on": "tia"})
say("vo", "crying, sweetly", "Eu procurei essa toalha a semana inteira...", shot={"cam": "close", "on": "vo"})
say("guarda", "crying, dramatically", "Tava na prateleira de cima, atrás das cobertas de lã! Eu guardei TÃO bem que esqueci!",
    shot={"cam": "two", "on": "guarda", "on2": "peru"})
say("peru", "cheerfully, excited", "Eu subi pelas gavetas, escorreguei na coberta... e me enrolei na toalha pra não sujar de molho!",
    acao={"tipo": "pular"}, shot={"cam": "close", "on": "peru"})
say("neto", "laughs", "Ele pingou molho na casa INTEIRA... e a toalha tá limpinha!", shot={"cam": "close", "on": "neto"},
    mood={"neta": "happy"})
say("vo", "crying, laughs", "Ô, meu peruzinho... você queria me dar um presente?", acao={"tipo": "abracar", "com": "peru"},
    move={"vo": [-0.75, 6.4]}, shot={"cam": "two", "on": "vo", "on2": "peru"})
say("peru", "sweetly, nervous", "Eu cheguei aqui achando que era convidado, lembra? E convidado... traz presente.",
    shot={"cam": "close", "on": "peru"}, mood={"vo": "happy"})
say("neta", "gasps, shouts", "GENTE! Faltam TRÊS minutos pra meia-noite!", shot={"cam": "xclose", "on": "neta"}, clock="23:57")
say("vo", "shouts, excited", "Todo mundo pra MESA! Corre, corre, corre!", acao={"tipo": "soltar", "quem": "vo"},
    shot={"cam": "two", "on": "vo", "on2": "neta"})
ev("beat", 1.3, acao=[{"tipo": "sair", "quem": "neta", "para": "direita", "correndo": True},
          {"tipo": "sair", "quem": "neto", "para": "direita", "correndo": True},
          {"tipo": "sair", "quem": "tia", "para": "direita", "correndo": True}], shot={"cam": "wide"})
ev("beat", 2.2, shot={"scene": "sala", "cam": "wide", "move": "pan"}, leave=["presente", "peru2", "pisca", "neta", "neto", "vo", "tia"],
   stage={"presente": [-2.2, 6.85], "pisca": [-3.0, 1.05, 7.05], "neta": [-4.5, 4.8], "neto": [-5.3, 5.0], "peru": [-6.1, 4.7],
          "vo": [-6.9, 5.1], "tia": [-7.7, 5.4]},
   move={"neta": [5.5, 4.8], "neto": [4.9, 5.0], "peru": [4.3, 4.7], "vo": [3.6, 5.1], "tia": [2.9, 5.4]}, clock="23:58",
   sfx="run")

# ------------------------------------------------------------------------------------------------ CAP 7 (23:59)
chapter(7, "Meia-noite", "Meia-noite", "23:59", [["peru", 330, 1000, 0.95, "happy"], ["garrafa", 1600, 1000, 0.95, "proud"]])
ev("beat", 2.4, shot={"scene": "mesa", "cam": "wide", "fx": ["warm"]}, set={"toalha": True, "trilha": False},
   stage={"vo": [-0.4, BACK], "tia": [-1.3, BACK], "neto": [0.95, KID, BACK], "neta": [2.45, BACK - 0.3], "peru": [0.15, TY, 6.6],
          "peru2": [1.6, TY, 6.55], "pudim": [-1.6, TY, 6.55], "garrafa": [-0.9, TY, 6.75]},
   acao={"tipo": "entrar", "quem": "peru", "de": "esquerda"}, clock="23:59", sfx="magic")
say("garrafa", "excited, whispers", "Três Natais esperando... e eu finalmente vou pra MESA!", shot={"cam": "close", "on": "garrafa"},
    acao={"tipo": "pular"})
say("tia", "laughs, curious", "Ué! Suco de uva! Tava escondido onde?", shot={"cam": "two", "on": "tia", "on2": "garrafa"})
say("garrafa", "gasps, nervous", "Em lugar NENHUM, Tia! Bebe devagar!", shot={"cam": "xclose", "on": "garrafa"})
say("neta", "excited, shouts", "Três... dois... UM!", shot={"cam": "close", "on": "neta"})
ev("beat", 3.6, shot={"cam": "wide", "fx": ["fogos", "confetti"]}, sfx="meianoite", clock="00:00",
   mood={n: "happy" for n in ("vo", "tia", "neto", "neta", "peru", "peru2", "pudim", "garrafa")},
   acao=[{"tipo": "pular", "quem": "neto"}, {"tipo": "pular", "quem": "neta"}, {"tipo": "pular", "quem": "peru"}])
say("vo", "laughs, sweetly", "FELIZ NATAL, minha família!", shot={"cam": "close", "on": "vo", "fx": ["fogos"]},
    mood={"tia": "happy", "neto": "happy"})
say("neto", "shouts, excited", "FELIZ NATAAAL!", acao={"tipo": "pular"}, shot={"cam": "two", "on": "neto", "on2": "neta", "fx": ["fogos"]},
    mood={"neta": "happy"})
say("tia", "laughs", "Feliz Natal, mãe! E eu devolvo os potes... ano que vem.", shot={"cam": "close", "on": "tia", "fx": ["fogos"]})
say("peru", "cheerfully", "Feliz Natal, vó! Obrigado pelo lugar na mesa!", shot={"cam": "close", "on": "peru", "fx": ["fogos"]})
say("peru2", "crying, laughs", "Feliz Natal! E ninguém me mandou pro FREEZER!", acao={"tipo": "pular"},
    shot={"cam": "close", "on": "peru2", "fx": ["fogos"]})
say("ovo", "laughs, excited", "Feliz Natal! A luz tá ACESA e esse é o melhor Natal da minha VIDA!",
    shot={"scene": "fridge", "cam": "wide", "fx": ["confetti"]}, stage=FRIDGE, set={"travessa": None},
    mood={"pote": "happy", "limao": "happy", "pave": "happy"}, acao={"tipo": "pular"})
say("limao", "sighs, sarcastic", "Feliz Natal... Tá, eu tô emocionado. Mas a culpa é do frio da geladeira.", shot={"cam": "close", "on": "limao"})
say("pote", "dramatically, proud", "Feliz Natal, família! Eu sou feijão... e com muito orgulho!", shot={"cam": "close", "on": "pote", "fx": ["confetti"]},
    mood={"ovo": "happy"})
say("pudim", "dramatically, laughs", "Feliz Natal! E pra constar: a estrela dessa ceia continua sendo EU.",
    shot={"scene": "mesa", "cam": "close", "on": "pudim"}, mood={"peru": "happy"})
say("neto", "whispers, mischievously", "Neta... e a coxa do peru?", shot={"cam": "two", "on": "neto", "on2": "neta"}, mood={"neta": "sneaky"})
say("neta", "whispers, sly", "Depois a gente resolve isso.", shot={"cam": "close", "on": "neta"})
say("ovo", "whispers, curious", "Ei, você aí... desconfiou de quem? Eu desconfiei até de MIM.",
    shot={"scene": "fridge", "cam": "xclose", "on": "ovo"}, mood={"pote": "happy"})

ep = {
    "slug": "especial-ceia-da-vo",
    "title": "A Ceia da Vó: o peru sumiu uma hora antes da meia-noite",
    "arc": "especial",
    "part": 1,
    "ending": "final_feliz",
    "scene": "mesa",
    "star": "peru",
    "clock": "23:00",
    "first_chapter": "O peru sumiu",
    "tail": 7.0,
    "detalhes": ["peru sumido", "toalha bordada", "trilha de molho", "guarda-roupa", "meia-noite"],
    "end_card": ["CONTINUA NOS SHORTS", "Férias na casa da vó"],
    "characters": {
        "vo": {"pitch": 1.0, "speed": 1.05}, "neta": {"pitch": 1.0, "speed": 1.08}, "neto": {"pitch": 1.0, "speed": 1.08},
        "tia": {"pitch": 1.0, "speed": 1.06}, "ovo": {"pitch": 1.1, "speed": 1.1}, "pote": {"pitch": 1.0, "speed": 1.06},
        "limao": {"pitch": 0.97, "speed": 1.05}, "pudim": {"pitch": 1.0, "speed": 1.05}, "pave": {"pitch": 1.0, "speed": 1.05},
        "peru2": {"pitch": 1.0, "speed": 1.05}, "pisca": {"pitch": 1.0, "speed": 1.06}, "presente": {"pitch": 1.0, "speed": 1.05},
        "guarda": {"pitch": 1.0, "speed": 1.06}, "peru": {"pitch": 1.0, "speed": 1.06}, "garrafa": {"pitch": 1.0, "speed": 1.1},
    },
    "thumbs": [
        {"line": {"event": "beat", "shot": {"scene": "fridge", "cam": [0.9, 1.25, 520, 0.2], "pov": ["vo"], "pov_x": [0.25], "pov_scale": 1.75}, "stage": FRIDGE,
                  "set": {"travessa": TRAVESSA}, "mood": {"vo": "scared", "ovo": "scared", "pote": "scared", "pudim": "scared", "limao": "scared", "pave": "scared"}},
         "text": ["CADÊ O", "PERU?!"], "tx": 1390, "ty": 230, "tw": 900},
        {"line": {"event": "beat", "shot": {"scene": "fridge", "cam": [0.9, 1.25, 520, 0.2], "pov": ["neta"], "pov_x": [0.25], "pov_scale": 2.0}, "stage": FRIDGE,
                  "set": {"travessa": TRAVESSA}, "mood": {"neta": "scared", "ovo": "scared", "pote": "scared", "pudim": "scared", "limao": "scared", "pave": "scared"}},
         "text": ["CADÊ O", "PERU?!"], "tx": 1390, "ty": 230, "tw": 900},
        {"line": {"event": "beat", "shot": {"scene": "fridge", "cam": [0.9, 1.25, 520, 0.2], "pov": ["vo"], "pov_x": [0.25], "pov_scale": 1.75}, "stage": FRIDGE,
                  "set": {"travessa": TRAVESSA}, "mood": {"vo": "scared", "ovo": "scared", "pote": "scared", "pudim": "scared", "limao": "scared", "pave": "scared"}},
         "text": ["O PERU", "SUMIU!"], "tx": 1390, "ty": 230, "tw": 900},
    ],
    "lines": L,
}
out = Path(__file__).with_name(ep["slug"] + ".json")
out.write_text(json.dumps(ep, ensure_ascii=False, indent=1))
print("wrote", out, len([l for l in L if l.get("who")]), "lines")
