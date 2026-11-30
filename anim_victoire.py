"""
anim_victoire.py — Feu d'artifice turtle pour la victoire.
Lancé en sous-processus depuis animations.py.
"""
import turtle
import random
import math
import sys

WPM = int(sys.argv[1]) if len(sys.argv) > 1 else 0

COULEURS_FEU = [
    "#ff4444", "#ff8800", "#ffff00", "#00ff88",
    "#00ffcc", "#4488ff", "#cc44ff", "#ff44aa",
    "#ffffff", "#ffcc00",
]

sc = turtle.Screen()
sc.setup(500, 460)
sc.bgcolor("#0a0a1a")
sc.title(f"🎉  {WPM} WPM — VICTOIRE !")
sc.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

stars_bg = turtle.Turtle()
stars_bg.hideturtle()
stars_bg.speed(0)
stars_bg.penup()


def draw_star_bg():
    stars_bg.clear()
    stars_bg.color("#333355")
    for _ in range(80):
        x = random.randint(-240, 240)
        y = random.randint(-220, 220)
        stars_bg.goto(x, y)
        stars_bg.dot(random.choice([1, 2]))


def fusee(x, y, couleur, nb_branches=18, longueur=90):
    t.penup()
    t.goto(x, y)
    t.color(couleur)
    for i in range(nb_branches):
        angle = (360 / nb_branches) * i
        t.penup()
        t.goto(x, y)
        t.setheading(angle)
        t.pendown()
        t.width(2)
        for step in range(int(longueur)):
            fade = 1 - step / longueur
            t.forward(1)
            if step % 8 == 0:
                t.dot(max(1, int(fade * 5)))
        t.penup()


def anneau(x, y, couleur, rayon=40, nb=24):
    t.penup()
    t.color(couleur)
    t.width(2)
    for i in range(nb):
        angle = (360 / nb) * i
        rad = math.radians(angle)
        px = x + rayon * math.cos(rad)
        py = y + rayon * math.sin(rad)
        t.goto(px, py)
        t.dot(4)


def etoile_5(x, y, taille, couleur):
    t.penup()
    t.goto(x, y - taille)
    t.color(couleur)
    t.pendown()
    t.width(2)
    t.begin_fill()
    for _ in range(5):
        t.forward(taille * 2)
        t.right(144)
    t.end_fill()
    t.penup()


def texte_wpm():
    t.penup()
    t.goto(0, -30)
    t.color("#00ffcc")
    t.write(
        f"⌨  {WPM} WPM",
        align="center",
        font=("Arial", 32, "bold"),
    )
    t.goto(0, -80)
    t.color("#ffcc00")
    t.write("🏆  BRAVO !", align="center", font=("Arial", 20, "bold"))


def spirale_confetti():
    for i in range(120):
        angle = i * 37
        r = i * 1.8
        rad = math.radians(angle)
        x = r * math.cos(rad)
        y = r * math.sin(rad) * 0.6
        t.goto(x, y)
        t.dot(6, random.choice(COULEURS_FEU))


FRAMES = [
    # frame 0 — fond étoilé
    {"pos": [], "type": "bg"},
    # frame 1-4 — feux d'artifice
    {"pos": [(-120, 80), (120, 100), (0, 130)],
     "couleurs": COULEURS_FEU[:3], "type": "fusee"},
    {"pos": [(160, -40), (-160, 20)],
     "couleurs": COULEURS_FEU[3:5], "type": "fusee"},
    {"pos": [(60, 110), (-60, 90), (0, 50)],
     "couleurs": COULEURS_FEU[5:8], "type": "anneau"},
    {"pos": [(-90, -60), (90, -50), (0, -100)],
     "couleurs": COULEURS_FEU[7:], "type": "etoile"},
]


def run():
    draw_star_bg()

    # Vague 1 — grandes fusées
    for _ in range(3):
        t.clear()
        draw_star_bg()
        for i in range(4):
            x = random.randint(-180, 180)
            y = random.randint(-80, 150)
            c = random.choice(COULEURS_FEU)
            fusee(x, y, c,
                  nb_branches=random.choice([12, 16, 20]),
                  longueur=random.randint(60, 110))
        sc.update()
        sc.ontimer(lambda: None, 220)
        turtle.update()
        import time
        time.sleep(0.22)

    # Vague 2 — anneaux + étoiles
    t.clear()
    draw_star_bg()
    for i in range(5):
        x = random.randint(-180, 180)
        y = random.randint(-100, 130)
        c = random.choice(COULEURS_FEU)
        anneau(x, y, c, rayon=random.randint(25, 65), nb=random.randint(16, 30))
    for i in range(4):
        x = random.randint(-160, 160)
        y = random.randint(-120, 100)
        c = random.choice(COULEURS_FEU)
        etoile_5(x, y, random.randint(14, 28), c)
    sc.update()
    import time
    time.sleep(0.3)

    # Vague 3 — spirale confetti
    t.clear()
    draw_star_bg()
    spirale_confetti()
    sc.update()
    import time
    time.sleep(0.2)

    # Affichage final avec score
    t.clear()
    draw_star_bg()
    for i in range(6):
        x = random.randint(-200, 200)
        y = random.randint(-150, 150)
        c = random.choice(COULEURS_FEU)
        fusee(x, y, c, nb_branches=14, longueur=70)
    texte_wpm()
    sc.update()
    import time
    time.sleep(2.8)


run()
sc.bye()
