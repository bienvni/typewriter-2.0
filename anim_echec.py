"""
anim_echec.py — Animation turtle pour l'échec.
Lancé en sous-processus depuis animations.py.
"""
import turtle
import random
import math
import sys
import time

WPM = int(sys.argv[1]) if len(sys.argv) > 1 else 0

sc = turtle.Screen()
sc.setup(480, 440)
sc.bgcolor("#0d0005")
sc.title(f"❌  {WPM} WPM — Réessaie !")
sc.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

ROUGE      = "#ff2244"
ROUGE_FONCE = "#881122"
ORANGE     = "#ff6600"
GRIS       = "#334444"
BLANC      = "#ffffff"


def draw_crack(x0, y0, angle, longueur, largeur, profondeur):
    if profondeur == 0 or longueur < 6:
        return
    t.penup()
    t.goto(x0, y0)
    t.setheading(angle)
    t.pendown()
    t.width(largeur)
    t.color(ROUGE_FONCE)
    t.forward(longueur)
    x1, y1 = t.xcor(), t.ycor()
    t.penup()
    branches = random.randint(1, 3)
    for _ in range(branches):
        new_angle = angle + random.randint(-55, 55)
        draw_crack(x1, y1, new_angle,
                   longueur * random.uniform(0.45, 0.75),
                   max(1, largeur - 1),
                   profondeur - 1)


def eclair(x, y, couleur, longueur=60):
    t.penup()
    t.color(couleur)
    t.goto(x, y)
    t.pendown()
    t.width(3)
    zigzag = [(15, -40), (-10, -20), (20, -50), (-5, -30), (10, -35)]
    for dx, dy in zigzag:
        t.goto(t.xcor() + dx * longueur / 60,
               t.ycor() + dy * longueur / 60)
    t.penup()


def croix(x, y, taille, couleur, largeur=12):
    t.penup()
    t.color(couleur)
    t.width(largeur)
    t.penup(); t.goto(x - taille, y - taille)
    t.pendown(); t.goto(x + taille, y + taille)
    t.penup(); t.goto(x + taille, y - taille)
    t.pendown(); t.goto(x - taille, y + taille)
    t.penup()


def cercle_brise(cx, cy, rayon, couleur, nb=18, gap_chance=0.25):
    t.penup()
    t.color(couleur)
    t.width(3)
    prev_up = True
    for i in range(nb + 1):
        angle = (360 / nb) * i
        rad = math.radians(angle)
        x = cx + rayon * math.cos(rad)
        y = cy + rayon * math.sin(rad)
        if random.random() < gap_chance:
            t.penup()
            prev_up = True
        else:
            if prev_up:
                t.goto(x, y)
            t.pendown()
            t.goto(x, y)
            prev_up = False
    t.penup()


def particules_debris(cx, cy, nb=40):
    for _ in range(nb):
        angle = random.uniform(0, 360)
        dist  = random.uniform(20, 160)
        rad   = math.radians(angle)
        x = cx + dist * math.cos(rad)
        y = cy + dist * math.sin(rad)
        taille = random.randint(2, 6)
        c = random.choice([ROUGE, ROUGE_FONCE, ORANGE, "#ff4400", "#cc2200"])
        t.goto(x, y)
        t.dot(taille, c)


def texte_echec():
    t.penup()
    t.goto(0, 50)
    t.color(ROUGE)
    t.write("✗  RATÉ", align="center", font=("Arial", 34, "bold"))
    t.goto(0, 0)
    t.color(ORANGE)
    t.write(f"{WPM} WPM — Tu peux mieux faire !", align="center", font=("Arial", 13, "bold"))
    t.goto(0, -40)
    t.color(GRIS)
    t.write("💪  Réessaie — tu vas y arriver", align="center", font=("Arial", 11, "normal"))


def shake_screen(times=5, amplitude=8):
    orig_x, orig_y = sc.window_width() // 2, sc.window_height() // 2
    for _ in range(times):
        dx = random.randint(-amplitude, amplitude)
        dy = random.randint(-amplitude, amplitude)
        sc.update()
        time.sleep(0.04)


def run():
    # Phase 1 — impact : croix rouge qui apparaît
    for frame in range(3):
        t.clear()
        sc.bgcolor("#1a0005" if frame % 2 == 0 else "#0d0002")
        taille = 40 + frame * 20
        largeur = 14 - frame * 2
        croix(0, 30, taille, ROUGE, max(4, largeur))
        sc.update()
        time.sleep(0.07)

    # Phase 2 — fissures qui se propagent
    for _ in range(4):
        t.clear()
        sc.bgcolor("#0d0005")
        croix(0, 30, 80, ROUGE, 10)
        for i in range(6):
            angle = random.randint(0, 360)
            draw_crack(0, 30, angle, random.randint(40, 110), 3, 4)
        sc.update()
        shake_screen(2, 6)
        time.sleep(0.1)

    # Phase 3 — explosion de débris
    t.clear()
    sc.bgcolor("#0d0005")
    croix(0, 30, 80, ROUGE_FONCE, 8)
    particules_debris(0, 30, nb=55)
    for i in range(3):
        x = random.randint(-180, 180)
        y = random.randint(-150, 150)
        eclair(x, y, random.choice([ROUGE, ORANGE, "#ffaa00"]),
               longueur=random.randint(40, 80))
    sc.update()
    time.sleep(0.25)

    # Phase 4 — cercles brisés + débris supplémentaires
    t.clear()
    sc.bgcolor("#0d0005")
    for r in [45, 90, 135]:
        cercle_brise(0, 30, r, ROUGE_FONCE if r < 100 else GRIS)
    particules_debris(0, 30, nb=30)
    croix(0, 30, 80, ROUGE, 6)
    sc.update()
    time.sleep(0.3)

    # Phase 5 — message final
    t.clear()
    sc.bgcolor("#0a0002")
    for r in [50, 100]:
        cercle_brise(0, 20, r, ROUGE_FONCE, nb=22, gap_chance=0.3)
    for i in range(8):
        angle = random.uniform(0, 360)
        dist  = random.uniform(30, 140)
        rad   = math.radians(angle)
        t.goto(dist * math.cos(rad), 20 + dist * math.sin(rad))
        t.dot(random.randint(3, 7), random.choice([ROUGE, ROUGE_FONCE, ORANGE]))
    texte_echec()
    sc.update()
    time.sleep(2.5)


run()
sc.bye()
