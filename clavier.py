import tkinter as tk


class ClavierVisuel:
    def __init__(self, parent):
        self.parent = parent
        self.touches = {}
        self.visible = True

        self.frame_global = tk.Frame(parent, bg="#1e1e2f")
        self.frame_global.pack(pady=6)

        lignes = [
            "azertyuiop",
            "qsdfghjklm",
            "wxcvbn",
            " ",
        ]

        for ligne in lignes:
            frame_ligne = tk.Frame(self.frame_global, bg="#1e1e2f")
            frame_ligne.pack(pady=2)
            for char in ligne:
                texte = "ESPACE" if char == " " else char.upper()
                w = 20 if char == " " else 3

                lbl = tk.Label(
                    frame_ligne, text=texte, width=w, height=1,
                    font=("Consolas", 11, "bold"),
                    bg="#2a2a40", fg="white",
                    relief="raised", bd=2
                )
                lbl.pack(side="left", padx=2)

                self.touches[char] = lbl
                if char != " ":
                    self.touches[char.upper()] = lbl

    def montrer(self):
        if not self.visible:
            self.frame_global.pack(pady=6)
            self.visible = True

    def cacher(self):
        if self.visible:
            self.frame_global.pack_forget()
            self.visible = False

    def eteindre_tout(self):
        seen = set()
        for lbl in self.touches.values():
            if lbl and id(lbl) not in seen:
                lbl.config(bg="#2a2a40", fg="white")
                seen.add(id(lbl))

    def allumer_touche(self, char, couleur="#00ffcc"):
        self.eteindre_tout()
        if not char:
            return
        lbl = self.touches.get(char.lower())
        if lbl:
            lbl.config(bg=couleur, fg="black")

    def allumer_prochaine(self, phrase, deja_tape):
        if len(deja_tape) >= len(phrase):
            self.eteindre_tout()
            return
        prochaine = phrase[len(deja_tape)]
        couleur = "#ff5555" if not phrase.startswith(deja_tape) else "#00ffcc"
        self.allumer_touche(prochaine, couleur)
