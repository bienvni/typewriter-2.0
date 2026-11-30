import tkinter as tk
import random
import time


import phrases
import arrondi
import animations
import clavier


class TypingGame:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x720")
        self.root.config(bg="#1e1e2f")
        self.root.title("⌨ TYPING MASTER PRO")
        self.root.resizable(False, False)

        self.niveau = 1
        self.phrase_actuelle = ""
        self.frappe_reelle = ""
        self.debut = 0
        self.en_jeu = False
        self.score_total = 0
        self.meilleur_wpm = 0

        self.mode_aveugle = tk.BooleanVar(value=False)
        self.mode_clavier = tk.BooleanVar(value=True)

        self._build_ui()
        self.toggle_clavier()
        self.update_timer()

    def _build_ui(self):
        tk.Label(
            self.root, text="⌨ TYPING MASTER PRO",
            font=("Arial", 20, "bold"), bg="#1e1e2f", fg="#00ffcc"
        ).pack(pady=(12, 2))

        tk.Label(
            self.root, text="Entraîne ta vitesse de frappe — niveau par niveau",
            font=("Arial", 10), bg="#1e1e2f", fg="#666688"
        ).pack()

        f_stats = tk.Frame(self.root, bg="#1e1e2f")
        f_stats.pack(pady=8)
        self.l_niv = tk.Label(
            f_stats,
            text="Niveau: 1",
            bg="#1e1e2f",
            fg="#ffffff",
            font=(
                "Consolas",
                11))
        self.l_time = tk.Label(
            f_stats,
            text="Temps: 0.0s",
            bg="#1e1e2f",
            fg="#ffcc00",
            font=(
                "Consolas",
                11))
        self.l_wpm = tk.Label(
            f_stats,
            text="WPM: 0",
            bg="#1e1e2f",
            fg="#00ffaa",
            font=(
                "Consolas",
                11,
                "bold"))
        self.l_best = tk.Label(
            f_stats,
            text="Meilleur: 0 WPM",
            bg="#1e1e2f",
            fg="#ff88ff",
            font=(
                "Consolas",
                10))
        self.l_niv .grid(row=0, column=0, padx=14)
        self.l_time.grid(row=0, column=1, padx=14)
        self.l_wpm .grid(row=0, column=2, padx=14)
        self.l_best.grid(row=0, column=3, padx=14)

        f_opt = tk.Frame(self.root, bg="#1e1e2f")
        f_opt.pack(pady=4)
        tk.Checkbutton(
            f_opt, text="MODE AVEUGLE  (*)", variable=self.mode_aveugle,
            bg="#1e1e2f", fg="#cccccc", selectcolor="#2a2a40",
            activebackground="#1e1e2f", activeforeground="#00ffcc",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=0, padx=12)
        tk.Checkbutton(
            f_opt, text="CLAVIER LUMINEUX", variable=self.mode_clavier,
            bg="#1e1e2f", fg="#cccccc", selectcolor="#2a2a40",
            activebackground="#1e1e2f", activeforeground="#00ffcc",
            font=("Arial", 10, "bold"),
            command=self.toggle_clavier
        ).grid(row=0, column=1, padx=12)

        self.label_phrase = tk.Label(
            self.root, text="Appuie sur DÉMARRER pour commencer",
            font=("Consolas", 14), bg="#2a2a40", fg="#aaaaaa",
            wraplength=720, pady=14, padx=10
        )
        self.label_phrase.pack(pady=10, fill="x", padx=20)

        self.label_frappe = tk.Label(
            self.root, text="", font=("Consolas", 13),
            bg="#1e1e2f", fg="#8888ff", wraplength=720
        )
        self.label_frappe.pack()

        self.entry = tk.Entry(
            self.root, font=("Consolas", 13), justify="center",
            bd=0, bg="#1e1e2f", fg="#1e1e2f", insertbackground="white",
            highlightthickness=0
        )
        self.entry.pack(ipady=6, padx=40, fill="x")
        self.entry.bind("<KeyRelease>", self.check)
        self.entry.bind("<Key>", self.on_key)

        self.msg = tk.Label(
            self.root, text="Choisis tes options et appuie sur DÉMARRER",
            bg="#1e1e2f", fg="#888888", font=("Arial", 10)
        )
        self.msg.pack(pady=6)

        arrondi.bouton_arrondi(self.root, "▶ DÉMARRER", self.demarrer, w=200, h=42)

        tk.Label(
            self.root,
            text="─── CLAVIER ───",
            bg="#1e1e2f",
            fg="#444466",
            font=(
                "Arial",
                9)).pack(
            pady=(
                10,
                0))
        self.clavier_visuel = clavier.ClavierVisuel(self.root)

    def toggle_clavier(self):
        if self.mode_clavier.get():
            self.clavier_visuel.montrer()
        else:
            self.clavier_visuel.cacher()

    def demarrer(self):
        niveau_key = min(self.niveau, max(phrases.PHRASES.keys()))
        self.phrase_actuelle = random.choice(phrases.PHRASES[niveau_key])
        self.frappe_reelle = ""
        self.label_phrase.config(text=self.phrase_actuelle, fg="white")
        self.entry.delete(0, tk.END)
        self.label_frappe.config(text="")
        self.entry.focus()
        self.debut = time.time()
        self.en_jeu = True
        self.msg.config(text="⌨ Tape la phrase ci-dessus...", fg="#aaaaaa")
        self.clavier_visuel.allumer_prochaine(self.phrase_actuelle, "")

    def on_key(self, event):
        if not self.en_jeu:
            return
        if event.keysym == "BackSpace":
            self.frappe_reelle = self.frappe_reelle[:-1]
            self.update_affichage()
            self.entry.delete(0, tk.END)
            self.entry.insert(0, self.frappe_reelle)
            return "break"

    def update_affichage(self):
        correct = self.phrase_actuelle.startswith(self.frappe_reelle)
        if self.mode_aveugle.get():
            texte = "*" * len(self.frappe_reelle)
            couleur = "#00ff88" if correct else "#ff5555"
            self.label_frappe.config(text=texte, fg=couleur)
        else:
            self.label_frappe.config(
                text=self.frappe_reelle,
                fg="#00ff88" if correct else "#ff5555")

        if self.mode_clavier.get():
            self.clavier_visuel.allumer_prochaine(self.phrase_actuelle, self.frappe_reelle)

    def check(self, event=None):
        if not self.en_jeu:
            return
        self.frappe_reelle = self.entry.get()
        self.update_affichage()

        if self.frappe_reelle == self.phrase_actuelle:
            temps = time.time() - self.debut
            nb_mots = max(len(self.phrase_actuelle.split()), 1)
            wpm = int((nb_mots / temps) * 60) if temps > 0 else 0

            self.en_jeu = False
            self.clavier_visuel.eteindre_tout()
            self.l_wpm.config(text=f"WPM: {wpm}")

            if wpm > self.meilleur_wpm:
                self.meilleur_wpm = wpm
                self.l_best.config(text=f"Meilleur: {wpm} WPM")

            if wpm >= 10 or self.niveau == 1:
                self.msg.config(text=f"✅  {wpm} WPM — Bravo !", fg="#00ff00")
                animations.victoire(wpm)
                if self.niveau < 4:
                    self.niveau += 1
                    self.l_niv.config(text=f"Niveau: {self.niveau}")
                    self.root.after(2000, self.demarrer)
                else:
                    self.msg.config(
                        text="🏆 CHAMPION ! Tu as terminé tous les niveaux !",
                        fg="#00ffcc")
            else:
                self.msg.config(text=f"❌  {wpm} WPM — Réessaie !", fg="#ff5555")
                animations.echec(wpm)

    def update_timer(self):
        if self.en_jeu:
            elapsed = time.time() - self.debut
            self.l_time.config(text=f"Temps: {elapsed:.1f}s")
        self.root.after(100, self.update_timer)


if __name__ == "__main__":
    root = tk.Tk()
    app = TypingGame(root)
    root.mainloop()
