#!/usr/bin/env python3
"""Gera cartoon/duels/qvl02-torneio-dos-bichos-brasileiros.json (vídeo longo de quarta 30/12/2026 16:00).

Especial NOVO (regra do dono de 25/12/2026 18:16) no formato SEM FÓRMULA (25/12 23:36): o Torneio dos Bichos Brasileiros.
8 bichos, provas sorteadas na roleta, cada prova compara um número medido (com fonte na tela), nada de briga.
Mistério do começo ao fim: o envelope lacrado do Zeca ("li o nome científico dos oito; um deles entrega o campeão"),
pista falsa (a sucuri, que não tem unha), reviravoltas (a onça cai nas quartas; a sucuri cai na semifinal; a ema sai na
frente na final). Resposta só no fim: o peixe-boi-da-amazônia, Trichechus inunguis = "sem unhas" em latim.
Papel do Zeca: sabe-o-fato (o Corujão é quem se surpreende).
"""
import json
import math
from pathlib import Path

SLUG = "qvl02-torneio-dos-bichos-brasileiros"
PROVAS = ["CORRIDA", "PESO", "TAMANHO", "COMIDA", "FILHOTES", "ESPERA"]
LINES = []


def spin(prova, turns=3):
    k = PROVAS.index(prova)
    return [0.0, -k * 2 * math.pi / len(PROVAS) - turns * 2 * math.pi]


def S(cam="wide", hoot="neutral", zip_="excited", **kw):
    d = {"scene": "studio", "cam": cam, "hoot": hoot, "zip": zip_}
    d.update(kw)
    return d


def A(n, x, y, s, e="calm", **kw):
    d = {"n": n, "x": x, "y": y, "s": s, "e": e}
    d.update(kw)
    return d


def say(who, tone, text, shot=None):
    ln = {"who": who, "tone": tone, "text": text, "text_pt": text}
    if shot is not None:
        ln["shot"] = shot
    LINES.append(ln)


def chapter(num, kicker, title, yt, actors):
    LINES.append({"event": "chapter", "dur": 3.0, "num": num, "kicker": kicker, "title": title, "yt": yt, "actors": actors})


BANNER = {"p": "banner", "text": "TORNEIO DOS BICHOS BRASILEIROS", "x0": 520, "x1": 1400, "y": 190}
TROPHY = {"p": "trophy", "x": 960, "y": 640, "s": 0.8}
ENV = {"p": "envelope", "x": 1330, "y": 700, "s": 0.55}
Q = [["EMA", "CAPIVARA"], ["HARPIA", "TAMANDUÁ"], ["ONÇA", "SUCURI"], ["ARIRANHA", "PEIXE-BOI"]]


def chave(q=(None, None, None, None), s=None, f=None, title="A CHAVE DO TORNEIO"):
    pr = {"p": "bracket", "title": title, "q": [[a, b, w] for (a, b), w in zip(Q, q)]}
    if s:
        pr["s"] = s
    if f:
        pr["f"] = f
    return pr


def roleta(prova, dur=2.6):
    return {"p": "wheel", "x": 960, "y": 610, "r": 235, "labels": PROVAS, "spin": spin(prova), "dur": dur}


# ------------------------------------------------------------------ ABERTURA (gancho nos primeiros 15 s)
say("ema", "excited, shouts", "SAI DA FRENTE! Treino de corrida! FIUUUU!",
    {"scene": "arena", "props": [BANNER, TROPHY], "actors": [A("ratite", 1080, 930, 0.55, "happy", who="ema", kw={"kind": "ema"},
     **{"from": [-300, 930], "dur": 1.2, "move_kw": {"run": True}}), A("capybara", 380, 940, 0.5, "scared", kw={})],
     "boom": [["FIUUU!", 760, 520, 80]]})
say("zip", "whispers, mischievously", "Oito bichos brasileiros. Um troféu. E eu já sei quem vai ganhar.",
    {"scene": "arena", "props": [BANNER, TROPHY], "zoom": [1.0, 1.35, 960, 520],
     "actors": [A("jaguar", 330, 950, 0.5, "smug"), A("harpy", 640, 930, 0.42, "proud"), A("anteater", 1360, 950, 0.45, "proud"),
                A("manatee", 1660, 925, 0.4, "calm")], "water": 880, "water_x": [1240, 1940]})
say("hoot", "sarcastic", "Ninguém sabe, Zeca. O torneio nem começou.", S("hoot", "sarcastic", "happy"))
say("zip", "excited", "Tá aqui dentro. Lacrado. Eu li o nome científico dos oito... e um desses nomes entrega o campeão.",
    S("zip", "neutral", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "curious", "Um nome científico entrega o campeão? Isso eu quero ver.",
    S("wide", "curious", "happy", props=[ENV], card={"type": "big", "title": "O MISTÉRIO", "big": "QUEM LEVA?", "sub": "a resposta está no envelope do Zeca", "side": "left"}))
say("zip", "whispers", "Uma dica só: o campeão não tem nenhuma unha.", S("zip", "curious", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "calm", "Então vamos às regras. Aqui ninguém briga. Cada prova compara um número de verdade, medido por cientistas. O maior número passa.",
    S("wide", "neutral", "excited", props=[ENV], card={"type": "list", "title": "AS REGRAS DO TORNEIO",
      "items": ["ninguém briga", "cada prova = um número medido", "o maior número passa", "a prova é sorteada na roleta"], "side": "left"}))
say("zip", "excited, laughs", "E a prova de cada disputa sai na ROLETA! Pode cair qualquer coisa!",
    {"scene": "arena", "props": [BANNER, dict(roleta("CORRIDA", 3.5), spin=[0.0, -9.0])], "actors": []})
say("hoot", "dramatically", "Os competidores! Ema contra capivara. Harpia contra tamanduá. Onça contra sucuri. E ariranha contra peixe-boi.",
    {"scene": "arena", "props": [chave()], "actors": []})
say("anteater", "proud", "Tamanduá-bandeira, presente! Sem nenhum dente, mas com muito estilo.",
    {"scene": "pantanal", "actors": [A("anteater", 900, 920, 0.6, "proud", who="anteater", kw={"walk": True}, **{"from": [1900, 920], "dur": 1.2, "move_kw": {"walk": True}}, flip=True)]})
say("otter", "excited, shouts", "Ariranha, presente! HAH! HAH!",
    {"scene": "river", "sfx": "splash", "actors": [A("otter", 760, 800, 0.6, "happy", who="otter", kw={"stand": 1.0}, **{"from": [760, 1000], "dur": 0.6, "hop": 60})]})
say("manatee", "calm, slowly", "Peixe-boi... presente. Mas sem pressa.",
    {"scene": "river", "actors": [A("manatee", 1150, 860, 0.6, "sleepy", who="manatee", kw={"tilt": 0.15})], "water": 820, "water_x": [300, 1940]})
say("hoot", "proud", "E eu nem preciso de envelope. O campeão é a onça. O maior felino das Américas, meu caro.",
    {"scene": "pantanal", "actors": [A("jaguar", 760, 920, 0.62, "smug", **{"from": [-250, 920], "dur": 1.1, "move_kw": {"walk": True}})]})
say("zip", "laughs", "Anotado! O professor apostou na onça. Vou guardar isso pro final.", S("zip", "sarcastic", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))

# ------------------------------------------------------------------ QUARTAS 1: EMA x CAPIVARA
chapter(1, "QUARTAS DE FINAL", "EMA x CAPIVARA", "Quartas: ema x capivara",
        [A("ratite", 1200, 860, 0.5, "proud", kw={"kind": "ema"}), A("capybara", 1650, 860, 0.5, "happy", flip=True)])
say("hoot", "excited", "Primeira disputa. Roleta, por favor!", {"scene": "arena", "props": [BANNER, roleta("CORRIDA")], "actors": []})
say("zip", "shouts", "CORRIDA! Deu corrida!", {"scene": "arena", "props": [BANNER, dict(roleta("CORRIDA"), spin=[spin("CORRIDA")[1]] * 2)], "actors": [], "shake": 4})
say("capybara", "calm, sighs", "Corrida... Eu sou mais de ficar parada na água, sabe?",
    {"scene": "arena", "actors": [A("capybara", 820, 940, 0.62, "calm", who="capybara"), A("ratite", 1100, 930, 0.6, "smug", kw={"kind": "ema"})]})
say("ema", "proud", "Pode ir na frente. Eu te alcanço.",
    {"scene": "arena", "actors": [A("capybara", 820, 940, 0.62, "calm"), A("ratite", 1100, 930, 0.6, "proud", who="ema", kw={"kind": "ema"})]})
say("hoot", "dramatically", "Valendo! A capivara corre bem, viu? Mas a ema chega a sessenta quilômetros por hora.",
    {"scene": "arena", "props": [BANNER], "actors": [A("capybara", 820, 940, 0.5, "scared", **{"from": [100, 940], "dur": 2.0, "move_kw": {"walk": True}}),
     A("ratite", 1130, 930, 0.5, "happy", kw={"kind": "ema"}, **{"from": [-200, 930], "dur": 1.3, "move_kw": {"run": True}})],
     "boom": [["ZUUUM!", 900, 560, 80]],
     "card": {"type": "big", "title": "EMA", "big": "60 km/h", "sub": "velocidade máxima das emas", "src": "Animal Diversity Web (Univ. de Michigan)", "side": "left"}})
say("zip", "laughs", "Sessenta! É velocidade de carro na cidade!", S("zip", "neutral", "happy"))
say("capybara", "sighs, sarcastic", "Ela nem cansou. Eu cansei só de olhar.",
    {"scene": "arena", "props": [BANNER], "actors": [A("capybara", 600, 940, 0.6, "calm", who="capybara"), A("ratite", 1120, 930, 0.5, "proud", kw={"kind": "ema"}, flip=True)]})
say("hoot", "calm", "Por isso a ema passa. Mas a capivara tem o seu recorde: é o maior roedor do mundo. Pode passar de sessenta quilos.",
    {"scene": "river", "actors": [A("capybara", 420, 820, 0.62, "proud")],
     "card": {"type": "big", "title": "CAPIVARA", "big": "35 a 65 kg", "sub": "o maior roedor do mundo", "src": "San Diego Zoo Wildlife Alliance; National Geographic Brasil"}})
say("capybara", "happy", "Perdi a corrida, ganhei a lagoa. Tchau!",
    {"scene": "river", "sfx": "splash", "actors": [A("capybara", 560, 760, 0.55, "happy", who="capybara", kw={"swim": True}, **{"from": [420, 820], "dur": 0.8})]})

# ------------------------------------------------------------------ QUARTAS 2: HARPIA x TAMANDUÁ
chapter(2, "QUARTAS DE FINAL", "HARPIA x TAMANDUÁ", "Quartas: harpia x tamanduá",
        [A("harpy", 1200, 880, 0.5, "proud"), A("anteater", 1700, 860, 0.5, "proud", flip=True)])
say("harpy", "proud", "Garra de treze centímetros. Pode sortear qualquer prova.",
    {"scene": "tree", "actors": [A("harpy", 640, 430, 0.5, "proud", who="harpy", kw={"wing": 0.6}, **{"from": [1100, 200], "dur": 1.0})],
     "card": {"type": "big", "title": "HARPIA", "big": "13 cm", "sub": "o tamanho da garra de trás", "src": "San Diego Zoo Wildlife Alliance"}})
say("hoot", "excited", "Roleta!", {"scene": "arena", "props": [BANNER, roleta("PESO")], "actors": []})
say("zip", "nervous, laughs", "Ih... deu PESO.", {"scene": "arena", "props": [BANNER, dict(roleta("PESO"), spin=[spin("PESO")[1]] * 2)], "actors": []})
say("anteater", "smug", "Peso? Pode subir na balança, dona águia.",
    {"scene": "pantanal", "actors": [A("anteater", 700, 920, 0.62, "smug", who="anteater"), A("harpy", 1350, 920, 0.45, "scared")]})
say("hoot", "calm", "A fêmea da harpia, que é a maior, pesa de seis a nove quilos. O tamanduá-bandeira pesa de vinte e sete a quarenta e cinco.",
    {"scene": "pantanal", "actors": [A("anteater", 520, 920, 0.6, "proud"), A("harpy", 1180, 920, 0.42, "scared")],
     "card": {"type": "bars", "title": "PROVA DO PESO", "rows": [["tamanduá-bandeira", "27 a 45 kg", 1.0], ["harpia (fêmea)", "6,3 a 9 kg", 0.2]],
              "src": "Smithsonian's National Zoo; San Diego Zoo Wildlife Alliance"}})
say("harpy", "angry", "Eu sou pesada pra uma águia!",
    {"scene": "pantanal", "actors": [A("anteater", 520, 920, 0.6, "smug"), A("harpy", 1180, 920, 0.45, "angry", who="harpy", kw={"wing": 1.0})], "shake": 4})
say("zip", "excited", "E mesmo assim tem que voar carregando o próprio corpo! Respeito, harpia.", S("zip", "neutral", "happy"))
say("hoot", "calm", "Pra consolar: o ninho dela fica de vinte e sete a quarenta e três metros de altura. É a altura de um prédio de uns dez andares, ou mais.",
    {"scene": "tree", "actors": [A("harpy", 640, 430, 0.45, "proud", kw={"wing": 0.3}, **{"from": [640, 900], "dur": 1.2, "hop": 80})],
     "card": {"type": "big", "title": "O NINHO DA HARPIA", "big": "27 a 43 m", "sub": "de altura, no alto das árvores", "src": "San Diego Zoo Wildlife Alliance"}})

# ------------------------------------------------------------------ QUARTAS 3: ONÇA x SUCURI (1ª reviravolta)
chapter(3, "QUARTAS DE FINAL", "ONÇA x SUCURI", "Quartas: onça x sucuri",
        [A("jaguar", 1200, 870, 0.5, "smug"), A("anaconda", 1700, 870, 0.45, "smug", flip=True)])
say("jaguar", "smug, laughs", "Relaxa, Corujão. Pode sortear. O troféu já é meu.",
    {"scene": "pantanal", "props": [dict(TROPHY, x=1400, y=900, s=0.7)], "actors": [A("jaguar", 760, 920, 0.62, "smug", who="jaguar", **{"from": [-200, 920], "dur": 1.0, "move_kw": {"walk": True}})]})
say("hoot", "excited", "Roleta!", {"scene": "arena", "props": [BANNER, roleta("TAMANHO")], "actors": []})
say("zip", "shouts", "TAMANHO! Do focinho até a ponta do rabo!", {"scene": "arena", "props": [BANNER, dict(roleta("TAMANHO"), spin=[spin("TAMANHO")[1]] * 2)], "actors": [], "shake": 4})
say("anaconda", "whispers, mischievously", "Tamanho? Ssssenta... digo, sssenta centímetros não. Bem mais.",
    {"scene": "river", "actors": [A("anaconda", 1200, 800, 0.5, "smug", who="anaconda", kw={"swim": True, "flick": 1.0}, **{"from": [1900, 800], "dur": 1.4})],
     "water": 800, "water_x": [700, 1940]})
say("hoot", "calm", "A onça mede até um metro e oitenta e cinco de corpo, mais até setenta e cinco centímetros de rabo. Uns dois metros e sessenta no total.",
    {"scene": "pantanal", "actors": [A("jaguar", 560, 920, 0.6, "proud")],
     "card": {"type": "bars", "title": "ONÇA-PINTADA", "rows": [["corpo", "1,12 a 1,85 m", 0.71], ["rabo", "0,45 a 0,75 m", 0.29]], "src": "San Diego Zoo Wildlife Alliance"}})
say("hoot", "dramatically", "A sucuri-verde pode passar de cinco metros. Segundo o Zoológico Nacional Smithsonian, ela pode chegar a nove.",
    {"scene": "river", "zoom": [1.0, 1.15, 960, 700],
     "actors": [A("jaguar", 330, 800, 0.5, "scared"), A("anaconda", 1250, 820, 0.55, "smug", kw={"swim": True})], "water": 820, "water_x": [700, 1940],
     "card": {"type": "bars", "title": "PROVA DO TAMANHO", "rows": [["sucuri-verde", "pode chegar a 9 m", 1.0], ["onça-pintada", "até ~2,6 m", 0.29]],
              "src": "Smithsonian's National Zoo; San Diego Zoo Wildlife Alliance"}})
say("hoot", "curious", "E repara na cabeça dela: os olhos e as narinas ficam lá em cima. Ela vê e respira com o corpo todo escondido na água.",
    {"scene": "river", "zoom": [1.2, 1.4, 1250, 760], "actors": [A("anaconda", 1250, 820, 0.55, "smug", kw={"swim": True})], "water": 820, "water_x": [700, 1940],
     "card": {"type": "list", "title": "A CABEÇA DA SUCURI", "items": ["olhos no alto da cabeça", "narinas no alto também", "vê e respira quase submersa"], "src": "Smithsonian's National Zoo", "side": "left"}})
say("jaguar", "shocked, shouts", "NOVE METROS?! Isso não é cobra, é um ônibus!",
    {"scene": "pantanal", "shake": 7, "actors": [A("jaguar", 760, 920, 0.62, "scared", who="jaguar", kw={"crouch": 0.5})]})
say("zip", "shouts, excited", "A ONÇA CAIU NAS QUARTAS! A favorita tá FORA!", S("zip", "dramatic", "shout", shake=6))
say("hoot", "curious", "Espera aí. A sucuri passou... e sucuri não tem unha nenhuma. Zeca, a dica do envelope é a sucuri!",
    S("hoot", "curious", "happy"))
say("zip", "whispers, mischievously", "Eu não disse que era a sucuri, professor. Eu disse que não tem unha.", S("zip", "curious", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))

# ------------------------------------------------------------------ QUARTAS 4: ARIRANHA x PEIXE-BOI
chapter(4, "QUARTAS DE FINAL", "ARIRANHA x PEIXE-BOI", "Quartas: ariranha x peixe-boi",
        [A("otter", 1200, 860, 0.5, "proud", kw={"stand": 1.0}), A("manatee", 1650, 860, 0.38, "calm", flip=True)])
say("otter", "excited, shouts", "HAH! Ariranha na área! Pode girar essa roleta!",
    {"scene": "river", "sfx": "splash", "actors": [A("otter", 900, 780, 0.6, "happy", who="otter", kw={"swim": True}, **{"from": [1500, 800], "dur": 0.9})], "water": 790, "water_x": [700, 1940]})
say("hoot", "excited", "Girando!", {"scene": "arena", "props": [BANNER, roleta("COMIDA")], "actors": []})
say("zip", "laughs", "COMIDA! Quem come mais num dia!", {"scene": "arena", "props": [BANNER, dict(roleta("COMIDA"), spin=[spin("COMIDA")[1]] * 2)], "actors": []})
say("otter", "proud", "Comida? Fácil. Eu sou a maior lontra do mundo. Quase dois metros de ariranha!",
    {"scene": "river", "actors": [A("otter", 700, 800, 0.62, "proud", who="otter", kw={"stand": 1.0})],
     "card": {"type": "big", "title": "ARIRANHA", "big": "até 1,8 m", "sub": "a maior lontra do mundo", "src": "National Geographic"}})
say("hoot", "calm", "A ariranha come de dois quilos e setecentos a uns quatro quilos de comida por dia. Quase tudo peixe.",
    {"scene": "river", "actors": [A("otter", 640, 790, 0.6, "happy", kw={"swim": True})], "water": 800, "water_x": [700, 1940],
     "card": {"type": "big", "title": "ARIRANHA", "big": "2,7 a 4 kg", "sub": "de comida por dia, quase tudo peixe", "src": "National Geographic"}})
say("manatee", "calm, slowly", "Só isso? Eu como uns oito por cento do meu peso. Todo dia. Só planta.",
    {"scene": "river", "actors": [A("manatee", 1300, 860, 0.55, "happy", who="manatee", kw={"chew": 1.0, "plant": True})], "water": 820, "water_x": [700, 1940]})
say("hoot", "dramatically", "E o peixe-boi-da-amazônia pode pesar uns quatrocentos e vinte quilos. Oito por cento disso dá mais de trinta quilos de planta por dia.",
    {"scene": "river", "actors": [A("otter", 420, 790, 0.5, "scared", kw={"swim": True}), A("manatee", 1300, 860, 0.55, "happy", kw={"chew": 1.0, "plant": True})],
     "water": 820, "water_x": [300, 1940],
     "card": {"type": "bars", "title": "PROVA DA COMIDA", "rows": [["peixe-boi (8% de ~420 kg)", "~33 kg", 1.0], ["ariranha", "2,7 a 4 kg", 0.12]],
              "src": "National Geographic Brasil; National Geographic", "side": "left"}})
say("otter", "sarcastic", "Trinta quilos de mato? Isso não é almoço, é cortar a grama do bairro!",
    {"scene": "river", "actors": [A("otter", 640, 790, 0.6, "angry", who="otter", kw={"swim": True})], "water": 800, "water_x": [300, 1940]})
say("hoot", "dramatically", "As semifinais estão definidas!",
    {"scene": "arena", "props": [chave(("EMA", "TAMANDUÁ", "SUCURI", "PEIXE-BOI"), s=[["EMA", "TAMANDUÁ", None], ["SUCURI", "PEIXE-BOI", None]])], "actors": []})

# ------------------------------------------------------------------ SEMIFINAL 1: EMA x TAMANDUÁ
chapter(5, "SEMIFINAL", "EMA x TAMANDUÁ", "Semifinal: ema x tamanduá",
        [A("ratite", 1200, 860, 0.5, "proud", kw={"kind": "ema"}), A("anteater", 1700, 860, 0.5, "smug", flip=True)])
say("zip", "excited", "Semifinal! Se cair corrida, a ema ganha. Se cair peso, o tamanduá ganha.", S("wide", "neutral", "excited"))
say("hoot", "excited", "Roleta!", {"scene": "arena", "props": [BANNER, roleta("FILHOTES")], "actors": []})
say("zip", "confused", "FILHOTES? Como assim, filhotes?", {"scene": "arena", "props": [BANNER, dict(roleta("FILHOTES"), spin=[spin("FILHOTES")[1]] * 2)], "actors": []})
say("hoot", "curious", "Quantos filhotes de uma vez. A mãe tamanduá tem um filhote por vez. E carrega ele nas costas por seis a nove meses.",
    {"scene": "pantanal", "actors": [A("anteater", 760, 920, 0.62, "happy", kw={"walk": True}), A("anteater", 715, 738, 0.2, "happy")],
     "card": {"type": "big", "title": "TAMANDUÁ-BANDEIRA", "big": "1 filhote", "sub": "por vez, nas costas da mãe de 6 a 9 meses", "src": "Animal Diversity Web (Univ. de Michigan)"}})
say("anteater", "proud", "Um só. Mas muito bem cuidado.",
    {"scene": "pantanal", "actors": [A("anteater", 760, 920, 0.62, "proud", who="anteater"), A("anteater", 715, 738, 0.2, "happy")]})
say("hoot", "dramatically", "Agora a ema. Várias fêmeas botam os ovos no mesmo ninho. Um ninho completo costuma ter de treze a trinta ovos.",
    {"scene": "pantanal", "props": [{"p": "eggs", "x": 1260, "y": 950, "n": 15, "s": 1.0}],
     "actors": [A("ratite", 900, 940, 0.55, "proud", kw={"kind": "ema"})],
     "card": {"type": "big", "title": "NINHO DA EMA", "big": "13 a 30 ovos", "sub": "de várias fêmeas no mesmo ninho", "src": "Animal Diversity Web (Univ. de Michigan)", "side": "left"}})
say("zip", "shocked", "Trinta ovos?! E quem choca tudo isso?", S("zip", "neutral", "shout"))
say("hoot", "calm", "O pai. O macho choca os ovos de todas as parceiras, por umas seis semanas, e depois cuida dos filhotes.",
    {"scene": "pantanal", "props": [{"p": "eggs", "x": 960, "y": 960, "n": 15, "s": 1.0}],
     "actors": [A("ratite", 940, 960, 0.55, "calm", kw={"kind": "ema"})],
     "card": {"type": "big", "title": "QUEM CHOCA?", "big": "O PAI", "sub": "o macho choca e cuida dos filhotes", "src": "National Geographic; Animal Diversity Web", "side": "left"}})
say("ema", "proud, laughs", "Pai de trinta. E ainda corro a sessenta por hora.",
    {"scene": "pantanal", "props": [{"p": "eggs", "x": 960, "y": 960, "n": 15, "s": 1.0}], "actors": [A("ratite", 940, 960, 0.55, "happy", who="ema", kw={"kind": "ema"})]})
say("zip", "excited", "A ema tá na FINAL!", S("zip", "neutral", "shout", shake=5))

# ------------------------------------------------------------------ SEMIFINAL 2: SUCURI x PEIXE-BOI (2ª reviravolta)
chapter(6, "SEMIFINAL", "SUCURI x PEIXE-BOI", "Semifinal: sucuri x peixe-boi",
        [A("anaconda", 1200, 870, 0.45, "smug"), A("manatee", 1650, 860, 0.38, "calm", flip=True)])
say("hoot", "curious", "Zeca, essa é a hora da verdade. Se a sucuri passar, eu acerto o seu envelope.", S("hoot", "curious", "happy", props=[]))
say("zip", "whispers", "Gira a roleta, professor.", S("zip", "neutral", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "excited", "Roleta!", {"scene": "arena", "props": [BANNER, roleta("PESO")], "actors": []})
say("anaconda", "smug, laughs", "PESO! Eu sou a cobra mais pesada do mundo, querido.",
    {"scene": "river", "actors": [A("anaconda", 900, 800, 0.55, "smug", who="anaconda", kw={"swim": True, "flick": 1.0})], "water": 800, "water_x": [300, 1940],
     "card": {"type": "big", "title": "SUCURI-VERDE", "big": "até 250 kg", "sub": "a cobra mais pesada do mundo", "src": "Smithsonian's National Zoo; National Geographic"}})
say("manatee", "calm, slowly", "Duzentos e cinquenta... é um bom número. Eu peso uns quatrocentos e vinte.",
    {"scene": "river", "actors": [A("anaconda", 380, 800, 0.5, "scared", kw={"swim": True}), A("manatee", 1400, 860, 0.55, "calm", who="manatee")], "water": 820, "water_x": [300, 1940],
     "card": {"type": "bars", "title": "PROVA DO PESO", "rows": [["peixe-boi-da-amazônia", "~420 kg", 1.0], ["sucuri-verde (recorde)", "até 250 kg", 0.6]],
              "src": "National Geographic Brasil; Smithsonian's National Zoo", "side": "left"}})
say("anaconda", "sarcastic", "Eu passo semanas, até meses, sem comer depois de uma refeição grande. E você come trinta quilos por dia. Claro que pesa mais!",
    {"scene": "river", "actors": [A("anaconda", 700, 800, 0.55, "angry", who="anaconda", kw={"swim": True}), A("manatee", 1400, 860, 0.5, "happy", kw={"chew": 1.0, "plant": True})], "water": 820, "water_x": [300, 1940],
     "card": {"type": "big", "title": "SUCURI-VERDE", "big": "semanas ou meses", "sub": "sem comer depois de uma refeição grande", "src": "National Geographic", "side": "left"}})
say("hoot", "shocked", "A sucuri está FORA! Então o Zeca errou!", S("hoot", "dramatic", "happy", shake=5))
say("zip", "laughs, mischievously", "Errei nada. Sucuri não tem unha, verdade. Mas não é a única.", S("zip", "neutral", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "curious", "Não é a única? Quem mais na final não tem unha? A ema tem garra nos dedos...",
    {"scene": "arena", "props": [chave(("EMA", "TAMANDUÁ", "SUCURI", "PEIXE-BOI"), s=[["EMA", "TAMANDUÁ", "EMA"], ["SUCURI", "PEIXE-BOI", "PEIXE-BOI"]], f=["EMA", "PEIXE-BOI", None])], "actors": []})

say("hoot", "curious", "Vamos investigar. Ema, me mostra o pé... Dedos compridos, com garra na ponta. Tem unha. Então não pode ser você.",
    {"scene": "pantanal", "zoom": [1.0, 1.5, 900, 900], "actors": [A("ratite", 900, 960, 0.6, "proud", kw={"kind": "ema"})]})
say("ema", "proud, laughs", "Unha feita, professor. E pronta pra correr.",
    {"scene": "pantanal", "actors": [A("ratite", 900, 960, 0.6, "happy", who="ema", kw={"kind": "ema"})]})
say("zip", "whispers, mischievously", "Tá ficando quente, professor. Muito quente.", S("zip", "neutral", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "sarcastic", "Não me apressa. Um bom investigador só fecha o caso no fim.", S("hoot", "sarcastic", "happy"))

# ------------------------------------------------------------------ A FINAL: melhor de 3
chapter(7, "A GRANDE FINAL", "EMA x PEIXE-BOI", "A final: ema x peixe-boi",
        [A("ratite", 1200, 860, 0.5, "proud", kw={"kind": "ema"}), A("manatee", 1650, 860, 0.38, "calm", flip=True)])
say("hoot", "dramatically", "A grande final vale melhor de três. Três giros na roleta. Quem ganhar duas provas leva o troféu.",
    {"scene": "arena", "props": [BANNER, TROPHY], "actors": [A("ratite", 600, 930, 0.55, "proud", kw={"kind": "ema"}), A("manatee", 1620, 925, 0.42, "calm", flip=True)],
     "water": 880, "water_x": [1240, 1940]})
say("hoot", "excited", "Primeiro giro!", {"scene": "arena", "props": [BANNER, roleta("CORRIDA")], "actors": []})
say("ema", "laughs, excited", "CORRIDA! Ahahá! Alguém avisa o peixe-boi que ele não tem perna?",
    {"scene": "arena", "props": [BANNER], "actors": [A("ratite", 1100, 930, 0.55, "happy", who="ema", kw={"kind": "ema"}, **{"from": [-200, 930], "dur": 1.0, "move_kw": {"run": True}}),
     A("manatee", 1620, 925, 0.42, "sleepy", flip=True)], "water": 880, "water_x": [1240, 1940], "boom": [["FIUUU!", 700, 600, 70]]})
say("hoot", "calm", "Um a zero para a ema.",
    S("wide", "neutral", "nervous", card={"type": "big", "title": "PLACAR DA FINAL", "big": "1 x 0", "sub": "ema na frente", "side": "left"}))
say("zip", "nervous", "Calma. Calma. Ainda tem dois giros.", S("zip", "neutral", "nervous", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "excited", "Segundo giro!", {"scene": "arena", "props": [BANNER, roleta("TAMANHO")], "actors": []})
say("hoot", "calm", "Tamanho! A ema tem uns um metro e vinte de altura. O peixe-boi-da-amazônia chega a dois metros e setenta e cinco.",
    {"scene": "river", "actors": [A("ratite", 380, 800, 0.5, "scared", kw={"kind": "ema"}), A("manatee", 1250, 860, 0.6, "smug")], "water": 820, "water_x": [700, 1940],
     "card": {"type": "bars", "title": "PROVA DO TAMANHO", "rows": [["peixe-boi-da-amazônia", "~2,75 m", 1.0], ["ema (altura)", "~1,2 m", 0.44]],
              "src": "National Geographic Brasil; National Geographic"}})
say("manatee", "proud, slowly", "Devagar... e grande. Um a um.",
    {"scene": "river", "actors": [A("manatee", 1100, 860, 0.62, "proud", who="manatee")], "water": 820, "water_x": [300, 1940],
     "card": {"type": "big", "title": "PLACAR DA FINAL", "big": "1 x 1", "sub": "empate! vai para o terceiro giro", "side": "left"}})
say("zip", "shouts", "EMPATE! Último giro! Gira devagar, professor, meu coração não aguenta!", S("zip", "neutral", "shout", shake=6))
say("hoot", "whispers, dramatically", "Terceiro giro... a prova decisiva...", {"scene": "arena", "props": [BANNER, roleta("ESPERA", 4.5)], "actors": [], "zoom": [1.0, 1.2, 960, 420]})
say("zip", "confused, shouts", "ESPERA?! Que prova é essa?!", {"scene": "arena", "props": [BANNER, dict(roleta("ESPERA"), spin=[spin("ESPERA")[1]] * 2)], "actors": [], "shake": 5})
say("hoot", "calm", "Quanto tempo a família espera o filhote nascer. O pai ema choca os ovos por umas seis semanas.",
    {"scene": "pantanal", "props": [{"p": "eggs", "x": 960, "y": 960, "n": 12, "s": 1.0}], "actors": [A("ratite", 940, 960, 0.55, "calm", kw={"kind": "ema"})],
     "card": {"type": "big", "title": "EMA", "big": "6 semanas", "sub": "chocando os ovos", "src": "National Geographic", "side": "left"}})
say("hoot", "dramatically", "E a gestação do peixe-boi-da-amazônia dura doze meses. Um ano inteiro.",
    {"scene": "river", "actors": [A("manatee", 1100, 860, 0.6, "calm", kw={"tilt": 0.1})], "water": 820, "water_x": [300, 1940],
     "card": {"type": "bars", "title": "PROVA DA ESPERA", "rows": [["peixe-boi-da-amazônia", "12 meses", 1.0], ["ema", "~6 semanas", 0.12]],
              "src": "National Geographic Brasil; National Geographic", "side": "left"}})
say("manatee", "calm, warmly", "Um ano inteiro esperando. Paciência também é prova.",
    {"scene": "river", "actors": [A("manatee", 1100, 860, 0.62, "happy", who="manatee")], "water": 820, "water_x": [300, 1940]})
say("zip", "shouts, excited", "DOIS A UM! O PEIXE-BOI É O CAMPEÃO!",
    {"scene": "arena", "props": [BANNER, dict(TROPHY, x=1500, y=760, s=0.9)], "shake": 6, "boom": [["CAMPEÃO!", 960, 420, 110]],
     "actors": [A("manatee", 1640, 925, 0.45, "happy"), A("ratite", 500, 930, 0.55, "happy", kw={"kind": "ema"}),
                A("capybara", 860, 950, 0.45, "happy"), A("otter", 1150, 930, 0.42, "happy", kw={"stand": 1.0})], "water": 880, "water_x": [1240, 1940]})
say("ema", "laughs", "Perdi pra um bicho que nem tem perna. E sabe que eu achei justo?",
    {"scene": "arena", "actors": [A("ratite", 760, 930, 0.6, "happy", who="ema", kw={"kind": "ema"}), A("manatee", 1640, 925, 0.45, "happy")], "water": 880, "water_x": [1240, 1940]})

say("hoot", "dramatically", "A chave completa do primeiro Torneio dos Bichos Brasileiros.",
    {"scene": "arena", "props": [chave(("EMA", "TAMANDUÁ", "SUCURI", "PEIXE-BOI"), s=[["EMA", "TAMANDUÁ", "EMA"], ["SUCURI", "PEIXE-BOI", "PEIXE-BOI"]], f=["EMA", "PEIXE-BOI", "PEIXE-BOI"], title="CAMPEÃO: PEIXE-BOI")], "actors": []})
say("hoot", "calm", "E ninguém saiu de mão vazia. Cada um levou um recorde para casa.",
    {"scene": "arena", "props": [BANNER], "actors": [A("capybara", 300, 950, 0.45, "happy"), A("harpy", 560, 930, 0.38, "proud"), A("anteater", 900, 950, 0.42, "proud"),
     A("jaguar", 1200, 950, 0.42, "happy"), A("otter", 1450, 930, 0.4, "happy", kw={"stand": 1.0})],
     "card": {"type": "list", "title": "OS RECORDES DO TORNEIO", "items": ["ema: 60 km/h", "harpia: ninho a até 43 m", "sucuri: até 9 m", "capivara: o maior roedor", "ariranha: a maior lontra"], "src": "fontes na descrição"}})

# ------------------------------------------------------------------ O ENVELOPE (a resposta do começo)
chapter(8, "O ENVELOPE", "O NOME QUE ENTREGOU", "O envelope do Zeca",
        [A("manatee", 1450, 860, 0.42, "happy")])
say("hoot", "curious", "Tá bom, Zeca. Abre esse envelope.", S("both", "curious", "happy", props=[dict(ENV, x=1250, y=700, s=0.7)]))
say("zip", "excited", "Lendo! Peixe-boi-da-amazônia. Nome científico: Trichechus inunguis.",
    S("zip", "neutral", "happy", props=[dict(ENV, x=1250, y=700, s=0.7, open_at=0.3, text="PEIXE-BOI|inunguis")]))
say("hoot", "curious", "Inunguis...", S("hoot", "curious", "happy"))
say("zip", "whispers, mischievously", "Quer dizer \"sem unhas\", em latim. É o único peixe-boi que não tem unha nas nadadeiras.",
    {"scene": "river", "actors": [A("manatee", 1000, 860, 0.7, "proud", kw={"tilt": 0.05})], "water": 820, "water_x": [300, 1940],
     "card": {"type": "big", "title": "TRICHECHUS INUNGUIS", "big": "\"sem unhas\"", "sub": "o único peixe-boi sem unha nas nadadeiras", "src": "National Geographic Brasil; nome em latim", "side": "left"}})
say("hoot", "sad", "Eu tinha certeza que era a sucuri. Dessa vez quem aprendeu fui eu.", S("hoot", "sad", "happy"))
say("zip", "laughs", "Placar do professor: errou a onça e errou a sucuri. Vou emoldurar.", S("wide", "sad", "happy"))
say("manatee", "calm, warmly", "E tem mais uma: a minha mãe me deu leite por dois anos. E o leite sai de perto da axila dela.",
    {"scene": "river", "actors": [A("manatee", 1050, 860, 0.62, "happy", who="manatee"), A("manatee", 700, 830, 0.28, "happy")], "water": 820, "water_x": [300, 1940],
     "card": {"type": "big", "title": "PEIXE-BOI-DA-AMAZÔNIA", "big": "2 anos", "sub": "mamando; as glândulas ficam nas axilas da mãe", "src": "National Geographic Brasil"}})
say("zip", "laughs", "Na AXILA?! Esse torneio teve mais surpresa que roleta!", S("zip", "neutral", "happy"))
say("hoot", "calm", "E uma notícia séria: o peixe-boi-da-amazônia é uma espécie ameaçada. Por isso o campeão de hoje merece ser protegido.",
    {"scene": "river", "actors": [A("manatee", 1000, 860, 0.62, "calm")], "water": 820, "water_x": [300, 1940],
     "card": {"type": "big", "title": "ESPÉCIE AMEAÇADA", "big": "vulnerável", "sub": "caça antiga, perda de habitat e redes de pesca", "src": "National Geographic Brasil"}})
say("hoot", "curious", "E você, que está assistindo: que prova você colocaria no próximo torneio? E qual bicho brasileiro você inscrevia?",
    S("wide", "curious", "happy", props=[TROPHY | {"x": 960, "y": 760, "s": 0.6}]))
say("zip", "whispers, mischievously", "Pode escrever. Eu já li o nome científico de todo mundo...", S("zip", "neutral", "happy", props=[dict(ENV, x=1250, y=640, s=0.7)]))
say("hoot", "sarcastic", "Ninguém sabe o campeão antes do torneio, Zeca.", S("hoot", "sarcastic", "happy"))
say("zip", "laughs", "Foi exatamente o que você disse da última vez.", S("wide", "sarcastic", "happy"))

SOURCES = [
    "Animal Diversity Web (University of Michigan), Rheidae: emas chegam a até 60 km/h; os machos chocam os ovos e cuidam sozinhos dos filhotes; um ninho completo costuma ter 13 a 30 ovos de várias fêmeas (de 6 a 80 já registrados)",
    "National Geographic, Greater Rhea: cerca de 1,2 m de altura (4 pés), ~23 kg; o macho choca os ovos de todas as parceiras por seis semanas",
    "San Diego Zoo Wildlife Alliance, fichas da capivara: 35 a 65 kg (recorde de 91 kg no sul do Brasil); National Geographic Brasil, 6 curiosidades sobre a capivara: o maior roedor do mundo",
    "San Diego Zoo Wildlife Alliance, Harpy Eagle: garras traseiras de 13 cm; fêmeas de 6,3 a 9 kg (machos 3,8 a 5,4 kg); ninho de 27 a 43 m de altura",
    "Smithsonian's National Zoo, Giant Anteater: 1,8 a 2,4 m com o rabo, 27 a 45 kg; Animal Diversity Web, Myrmecophaga tridactyla: um filhote por vez, carregado nas costas por 6 a 9 meses",
    "San Diego Zoo Wildlife Alliance, Jaguar: corpo de 1,12 a 1,85 m e rabo de 0,45 a 0,75 m",
    "Smithsonian's National Zoo, Green Anaconda: pode chegar a 9 m e 250 kg; National Geographic, Green Anaconda: a cobra mais pesada do mundo",
    "National Geographic, Giant Otter: 2,7 a 4 kg (6 a 9 libras) de comida por dia, principalmente peixe",
    "National Geographic Brasil, Peixe-boi-da-amazônia: ~420 kg e 2,75 m; come cerca de 8% do peso por dia em plantas; não tem unhas nas nadadeiras, ao contrário dos outros peixes-bois; gestação de 12 meses; o filhote mama por dois anos e as glândulas mamárias ficam nas axilas; ameaças: caça histórica, perda de habitat, poluição e redes de pesca",
    "Nome científico Trichechus inunguis: 'inunguis' vem do latim e quer dizer 'sem unhas' (Wikipedia, Amazonian manatee, etimologia)",
]

EP = {
    "slug": SLUG,
    "title": "Torneio dos bichos brasileiros: 8 bichos, uma roleta de provas e um envelope lacrado",
    "language": "pt",
    "format": "longo",
    "arc": "longo-semanal",
    "zeca": "sabe-o-fato",
    "curiosidade": "Zeca lacra num envelope o nome do campeão: 'um nome científico entrega o campeão; ele não tem nenhuma unha'. Só se responde no fim (inunguis = sem unhas).",
    "ending": "revelação do envelope + loop para a 1ª fala",
    "handle": "@QuemVenceriaTV",
    "title_card": ["TORNEIO DOS BICHOS BRASILEIROS", "8 bichos, 1 roleta, 1 envelope lacrado"],
    "title_until": 4.5,
    "tail": 14.0,
    "names_pt": {"hoot": "PROF. CORUJÃO", "zip": "ZECA", "ema": "EMA", "capybara": "CAPIVARA", "harpy": "HARPIA", "anteater": "TAMANDUÁ",
                 "jaguar": "ONÇA", "anaconda": "SUCURI", "otter": "ARIRANHA", "manatee": "PEIXE-BOI"},
    "characters": {
        "zip": {"voice_id": "IKne3meq5aSn9XLyUdCD", "speed": 1.1},
        "hoot": {"voice_id": "JBFqnCBsd6RMkjVDRZzb", "speed": 1.08},
        "ema": {"voice_id": "AZnzlk1XvdvUeBnXmlld", "speed": 1.1},
        "capybara": {"voice_id": "N2lVS1w4EtoT3dr4eOWO", "speed": 1.0},
        "harpy": {"voice_id": "VR6AewLTigWG4xSOukaG", "speed": 1.05},
        "anteater": {"voice_id": "SAz9YHcvj6GT2YYXdXww", "speed": 1.06},
        "jaguar": {"voice_id": "pFZP5JQG7iQjIQuC4Bku", "speed": 1.06},
        "anaconda": {"voice_id": "EXAVITQu4vr4xnSDxMaL", "speed": 1.0},
        "otter": {"voice_id": "jsCqWAovK2LkecY7zXl4", "speed": 1.05},
        "manatee": {"voice_id": "pNInz6obpgDQGcFmaJgB", "speed": 1.0},
    },
    "lines": LINES,
    "thumbs": [
        {"scene": "arena", "text": ["QUEM LEVA", "O TROFÉU?"], "tx": 1340, "tw": 960,
         "props": [{"p": "trophy", "x": 1480, "y": 1050, "s": 1.45}],
         "actors": [A("ratite", 330, 1060, 1.1, "proud", kw={"kind": "ema"}), A("jaguar", 860, 1065, 0.95, "scared")]},
        {"scene": "arena", "text": ["QUEM LEVA", "O TROFÉU?"], "tx": 1340, "tw": 960,
         "props": [{"p": "trophy", "x": 1480, "y": 1050, "s": 1.45}],
         "actors": [A("ratite", 330, 1060, 1.1, "proud", kw={"kind": "ema"}), A("anaconda", 860, 1065, 0.95, "smug")]},
        {"scene": "arena", "text": ["8 BICHOS", "1 TROFÉU"], "tx": 1340, "tw": 960,
         "props": [{"p": "trophy", "x": 1480, "y": 1050, "s": 1.45}],
         "actors": [A("ratite", 330, 1060, 1.1, "proud", kw={"kind": "ema"}), A("jaguar", 860, 1065, 0.95, "scared")]},
    ],
    "sources": SOURCES,
    "end_card": ["OBRIGADO POR ASSISTIR!", "Fontes de cada número na descrição"],
}

def _scale_habitat_actors():
    """The habitat shots were laid out small; animals read better bigger (qvl01 used 0.8-0.95)."""
    for ln in LINES:
        sh = ln.get("shot") or {}
        sc = sh.get("scene")
        if sc in (None, "studio", "tree"):
            continue
        f = 1.15 if sc == "arena" else 1.45
        for a in sh.get("actors", []):
            g = f * (1.35 if (a["n"] == "anaconda" and a.get("kw", {}).get("swim")) else 1.0)
            a["s"] = round(min(1.05, a["s"] * g), 3)


_scale_habitat_actors()

if __name__ == "__main__":
    out = Path(__file__).with_name(SLUG + ".json")
    out.write_text(json.dumps(EP, ensure_ascii=False, indent=1) + "\n")
    words = sum(len(l["text"].split()) for l in LINES if l.get("who"))
    chars = sum(len(l["text"]) for l in LINES if l.get("who"))
    print(out, "falas", sum(1 for l in LINES if l.get("who")), "palavras", words, "caracteres", chars)
