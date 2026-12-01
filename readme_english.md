# ⌨ Typing Master Pro

> **Improve your typing speed — one level, one key at a time.**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)
![CI](https://github.com/bienvni/typewriter-2.0/actions/workflows/ci.yml/badge.svg)

---

## 🎮 Overview

**Typing Master Pro** is a typing practice game featuring:

- 🏆 **4 progressive levels** — from simple words to long sentences
- ⌨️ **Illuminated AZERTY keyboard** — the next key lights up in cyan
- 👁️ **Blind mode** — your typing is masked (`***`) so you can practice without peeking
- ⏱️ **Live timer** and automatic WPM calculation
- 🎯 **Automatic progression** — advance to the next level when you reach the speed threshold
- 🌈 **Modern dark interface** (native dark mode)
- 🎆 **Separate Turtle animations** for wins and losses, each in its own window

---

## 📸 Screenshots

```
╔══════════════════════════════════════════╗
║  ⌨ TYPING MASTER PRO                    ║
║  Level: 2   Time: 4.3s   WPM: 28        ║
║                                          ║
║  [ python is a powerful language ]       ║
║  *** *** * ** ******* *******             ║
║                                          ║
║           [ ▶ START ]                   ║
║                                          ║
║  KEYBOARD:                               ║
║  A Z [E] R T Y U I O P                   ║
║   Q S D F G H J K L M                    ║
║      W X C V B N                         ║
║         [  SPACE  ]                      ║
╚══════════════════════════════════════════╝
```

---
![Main screen](<carpture_ecran/Capture0 - Copie.png>)
![Main screen variation](<carpture_ecran/Capture0 - Copie (7).png>)
![Blind mode](<carpture_ecran/Capture0 - Copie (3).png>)
![Game screen](<carpture_ecran/Capture0 - Copie (4).png>)
![Victory screen](<carpture_ecran/Capture0 - Copie (6).png>)
![Failure screen](<carpture_ecran/Capture0 - Copie (5).png>)

---

## 🚀 Quick installation (one command)

### Windows (PowerShell / Command Prompt)

```powershell
python -c "import urllib.request; exec(urllib.request.urlopen('https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py').read())"
```

Or download and run the installer directly:

```cmd
curl -O https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py
python install.py
```

### Linux / macOS (Terminal)

```bash
curl -sSL https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py | python3
```

Or:

```bash
curl -O https://raw.githubusercontent.com/bienvni/typewriter-2.0/main/install.py
python3 install.py
```

The installer will:

1. Check that Python 3.8+ is installed
2. Check that `tkinter` is available
3. Clone this repository to `~/typing-master-pro/`
4. Create a **launcher** (`.bat` on Windows, a `/usr/local/bin/typing-master-pro` symbolic link on Linux/macOS)
5. Add a **Desktop** shortcut (Windows only)

### Uninstall

```bash
python install.py --remove
# or
python3 install.py --remove
```

---

## 🛠️ Manual installation (Git clone)

```bash
# 1. Clone the repository
git clone https://github.com/bienvni/typewriter-2.0.git
cd typewriter-2.0

# 2. Check Python (3.8+ required)
python --version

# 3. Launch the game
python main.py
```

> **tkinter** is included with standard Python. If it is missing (Linux):
> ```bash
> sudo apt install python3-tk        # Debian / Ubuntu
> sudo dnf install python3-tkinter   # Fedora / RHEL
> sudo pacman -S tk                  # Arch Linux
> brew install python-tk             # macOS Homebrew
> ```

---

## 📦 Project structure

```
typewriter-2.0/
├── main.py           # Entry point — main graphical interface
├── phrases.py        # Phrase database (levels 1 to 4)
├── clavier.py        # Illuminated AZERTY keyboard widget
├── arrondi.py        # Rounded Canvas button with hover effect
├── animations.py     # Launches result animations in subprocesses
├── anim_victoire.py  # Turtle victory animation
├── anim_echec.py     # Turtle failure animation
├── install.py        # Cross-platform installer (Windows / Linux / macOS)
├── readme.md         # French README
├── readme_english.md # English README (this file)
├── comments.ipynb    # Jupyter notebook explaining the code
└── .github/
    └── workflows/
        └── ci.yml    # Lint, smoke tests, and release builds
```

---

## 🎓 How to play

| Step | Action |
|------|--------|
| 1 | Run `python main.py` |
| 2 | Choose your options (Blind mode / Illuminated keyboard) |
| 3 | Click **▶ START** |
| 4 | Type the displayed sentence **exactly** (case and spaces matter) |
| 5 | Press `Backspace` to correct a mistake |
| 6 | The typing indicator turns **red** if you make a mistake |
| 7 | Reach the WPM threshold to advance to the next level |

### Modes

| Mode | Description |
|------|-------------|
| **Normal** | See your typing as you enter it — ideal for beginners |
| **Blind mode** | Your typing is masked (`***`) — an intermediate challenge |
| **Illuminated keyboard** | The next key lights up to help you learn key positions |
| **Blind + Keyboard** | The pro method — see the keyboard, but not your typed characters |

### Levels and WPM thresholds

| Level | Content | Threshold to advance |
|-------|---------|----------------------|
| 1 | Short words (2–3 words) | Automatic |
| 2 | Simple sentences | ≥ 10 WPM |
| 3 | Technical sentences | ≥ 10 WPM |
| 4 | Long sentences | ≥ 10 WPM — CHAMPION! |

---

## 🔧 Requirements

| Dependency | Version | Notes |
|------------|---------|-------|
| Python | 3.8+ | [python.org](https://www.python.org/downloads/) |
| tkinter | stdlib | Included with standard Python |
| git | any | Required by the automatic installer |

No third-party Python packages are required — the game uses only the Python standard library.

---

## 🤝 Contributing

Contributions are welcome!

```bash
# Fork → Clone → Create a branch
git checkout -b feature/my-feature

# Make changes and test
python main.py

# Commit + Push + Pull Request
git add .
git commit -m "feat: my feature"
git push origin feature/my-feature
```

**Contribution ideas:**

- 🌐 Add a QWERTY layout
- 📊 Add WPM history with a graph
- 🌍 Add English / Spanish phrases
- 🔊 Add sounds with `pygame`
- 💾 Save the best score to a JSON file
- And more!

---

## 📝 Code comments

> Detailed comments, educational explanations, and module-by-module analysis
> are available in **[`comments.ipynb`](comments.ipynb)** (Jupyter Notebook).

To open it:

```bash
pip install jupyter
jupyter notebook comments.ipynb
```

---

## 📄 License

MIT — free to use, modify, and distribute.

---

## 👨‍💻 Author

**bienvni keba** — Typing Master Pro 2.0

> *"Typing speed is a skill — train it like a muscle."*
