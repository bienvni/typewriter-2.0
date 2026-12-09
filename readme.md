# ⌨ Typing Master Pro

> **Entraîne ta vitesse de frappe — niveau par niveau, touche par touche.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)
![CI](https://github.com/bienvni/typewriter-2.0/actions/workflows/ci.yml/badge.svg)

---

## 🎮 Aperçu

**Typing Master Pro** est un jeu d'entraînement à la dactylographie avec :

- 🏆 **4 niveaux progressifs** — de mots simples à des phrases longues
- ⌨️ **Clavier AZERTY lumineux** — la prochaine touche s'allume en cyan
- 👁️ **Mode aveugle** — ta frappe est masquée (`***`) pour progresser sans tricher
- ⏱️ **Chronomètre en direct** + calcul WPM automatique
- 🎯 **Progression automatique** — le niveau monte quand tu atteins le seuil de vitesse
- 🌈 **Interface sombre** moderne (dark mode natif)
- 🎆 **Animations Turtle** distinctes pour la victoire et l'échec, dans des fenêtres séparées

---

## 📸 Captures d'écran

```
╔══════════════════════════════════════════╗
║  ⌨ TYPING MASTER PRO                    ║
║  Niveau: 2   Temps: 4.3s   WPM: 28       ║
║                                          ║
║  [ python est un langage puissant ]      ║
║  *** *** * ** ******* *******            ║
║                                          ║
║           [ ▶ DÉMARRER ]                ║
║                                          ║
║  CLAVIER:                                ║
║  A Z [E] R T Y U I O P                   ║
║   Q S D F G H J K L M                    ║
║      W X C V B N                         ║
║         [  ESPACE  ]                     ║
╚══════════════════════════════════════════╝
```
---
![alt image](<carpture_ecran/Capture0 - Copie.png>)
![alt text](<carpture_ecran/Capture0 - Copie (7).png>)
![alt mode aveugle](<carpture_ecran/Capture0 - Copie (3).png>)
![alt image](<carpture_ecran/Capture0 - Copie (4).png>)
![alt victoire](<carpture_ecran/Capture0 - Copie (6).png>)
![alt echec](<carpture_ecran/Capture0 - Copie (5).png>)
---
---

## 🚀 Installation rapide (1 commande)

### Windows (PowerShell / cmd)

```powershell
python -c "import urllib.request; exec(urllib.request.urlopen('https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py').read())"
```

Ou télécharge et lance directement :

```cmd
curl -O https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py
python install.py
```

### Linux / macOS (Terminal)

```bash
curl -sSL https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py | python3
```

Ou :

```bash
curl -O https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py
python3 install.py
```

L'installeur va :

1. Vérifier que Python 3.10+ est présent
2. Vérifier que `tkinter` est disponible
3. Cloner ce dépôt dans `~/typing-master-pro/`
4. Créer un **lanceur** (`.bat` sur Windows, lien symbolique `/usr/local/bin/typing-master-pro` sur Linux/macOS)
5. Ajouter un raccourci sur le **Bureau** (Windows uniquement)

### Désinstaller

```bash
python install.py --remove
# ou
python3 install.py --remove
```

---

## 🛠️ Installation manuelle (clone git)

```bash
# 1. Cloner le dépôt
git clone https://github.com/bienvni/typewriter-2.0.git
cd typewriter-2.0

# 2. Vérifier Python (3.10+ requis)
python --version

# 3. Lancer le jeu
python main.py
```

> **tkinter** est inclus dans Python standard. Si absent (Linux) :
> ```bash
> sudo apt install python3-tk        # Debian / Ubuntu
> sudo dnf install python3-tkinter   # Fedora / RHEL
> sudo pacman -S tk                  # Arch Linux
> brew install python-tk             # macOS Homebrew
> ```

---

## 📦 Structure du projet

```
typewriter-2.0/
├── main.py          # Point d'entrée — interface graphique principale
├── phrases.py       # Base de données des phrases (niveaux 1 à 4)
├── clavier.py       # Widget clavier AZERTY lumineux
├── arrondi.py       # Bouton Canvas arrondi avec hover
├── animations.py    # Lance les animations de résultat en sous-processus
├── anim_victoire.py # Animation Turtle de victoire
├── anim_echec.py    # Animation Turtle d'échec
├── install.py       # Installeur multiplateforme (Windows / Linux / macOS)
├── readme.md        # Ce fichier
├── readme_english.md # Version anglaise du README
├── comments.ipynb   # Cahier Jupyter avec tous les commentaires du code
├── comment_in_english.ipynb # Version anglaise du cahier Jupyter
└── .github/
    └── workflows/
        └── ci.yml   # Lint, smoke test et builds des releases
```

---

## 🎓 Comment jouer

| Étape | Action |
|-------|--------|
| 1 | Lance `python main.py` |
| 2 | Choisis tes options (Mode aveugle / Clavier lumineux) |
| 3 | Clique sur **▶ DÉMARRER** |
| 4 | Tape la phrase affichée **exactement** (minuscules, espaces) |
| 5 | Appuie sur `Backspace` pour corriger |
| 6 | La barre de frappe vire au **rouge** si tu fais une faute |
| 7 | Atteins le seuil WPM pour passer au niveau suivant |

### Modes

| Mode | Description |
|------|-------------|
| **Normal** | Vois ta frappe en direct — idéal pour débuter |
| **Mode aveugle** | Ta frappe est masquée (`***`) — challenge intermédiaire |
| **Clavier lumineux** | La prochaine touche s'allume — pour apprendre les positions |
| **Aveugle + Clavier** | Méthode pro — tu lis le clavier mais pas ta frappe |

### Niveaux et seuils WPM

| Niveau | Contenu | Seuil pour progresser |
|--------|---------|-----------------------|
| 1 | Mots courts (2–3 mots) | Automatique |
| 2 | Phrases simples | ≥ 10 WPM |
| 3 | Phrases techniques | ≥ 10 WPM |
| 4 | Phrases longues | ≥ 10 WPM — CHAMPION ! |

---

## 🔧 Prérequis

| Dépendance | Version | Notes |
|------------|---------|-------|
| Python | 3.10+ | [python.org](https://www.python.org/downloads/) |
| tkinter | stdlib | Inclus dans Python standard |
| git | any | Pour l'installeur automatique |

Aucune bibliothèque tierce à installer — 100 % stdlib Python.

---

## 🤝 Contribuer

Les contributions sont les bienvenues !

```bash
# Fork → Clone → Branche
git checkout -b feature/ma-fonctionnalite

# Modifie, teste
python main.py

# Commit + Push + Pull Request
git add .
git commit -m "feat: ma fonctionnalite"
git push origin feature/ma-fonctionnalite
```

**Idées de contributions :**

- 🌐 Ajouter un layout QWERTY
- 📊 Historique des WPM avec graphique
- 🌍 Phrases en anglais / espagnol
- 🔊 Sons avec `pygame`
- 💾 Sauvegarde du meilleur score (fichier JSON)
-  et autre


---

## 📝 Commentaires du code

> Les commentaires détaillés, explications pédagogiques et analyses de chaque module
> se trouvent dans **[`comments.ipynb`](comments.ipynb)** (français).
> Une version anglaise complète est disponible dans
> **[`comment_in_english.ipynb`](comment_in_english.ipynb)**.

Pour ouvrir la version française :

```bash
pip install jupyter
jupyter notebook comments.ipynb
```

Pour ouvrir la version anglaise :

```bash
jupyter notebook comment_in_english.ipynb
```

---

## 📄 Licence

MIT — libre d'utilisation, modification et distribution.

---

## 👨‍💻 Auteur

**bienvni keba** — Projet Typing Master Pro 2.0

> *"La vitesse de frappe est une compétence — entraîne-la comme un muscle."*
