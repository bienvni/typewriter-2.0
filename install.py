#!/usr/bin/env python3
"""
install.py — Typing Master Pro installer
Works on Windows, Linux and macOS.

Usage:
    python install.py          # install
    python install.py --remove # uninstall
"""

import sys
import os
import subprocess
import platform
import shutil
import argparse

APP_NAME = "typing-master-pro"
REPO_URL = "https://github.com/bienvni/typewriter-2.0.git"
REQUIRED_PYTHON = (3, 10)

ENTRY_SCRIPT = """\
#!/usr/bin/env python3
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, "main.py")], check=True)
"""


def banner():
    print("\n" + "=" * 55)
    print("  ⌨  TYPING MASTER PRO — Installer")
    print("=" * 55)


def check_python():
    v = sys.version_info
    if v < REQUIRED_PYTHON:
        sys.exit(
            f"❌  Python {REQUIRED_PYTHON[0]}.{REQUIRED_PYTHON[1]}+ requis. "
            f"Tu as {v.major}.{v.minor}."
        )
    print(f"✅  Python {v.major}.{v.minor}.{v.micro} détecté")


def check_tkinter():
    try:
        import tkinter  # noqa: F401
        print("✅  tkinter disponible")
    except ImportError:
        system = platform.system()
        if system == "Linux":
            print("⚠️   tkinter manquant. Lance :")
            print("     sudo apt install python3-tk   # Debian/Ubuntu")
            print("     sudo dnf install python3-tkinter  # Fedora")
        elif system == "Darwin":
            print("⚠️   tkinter manquant. Lance : brew install python-tk")
        else:
            print("⚠️   tkinter manquant. Réinstalle Python depuis python.org")
        sys.exit(1)


def check_git():
    git = shutil.which("git")
    if not git:
        sys.exit("❌  Git est introuvable. Installe Git, puis relance l'installation.")


def run_git(args):
    try:
        result = subprocess.run(["git", *args], check=False)
    except FileNotFoundError:
        sys.exit("❌  Git est introuvable. Installe Git, puis relance l'installation.")
    if result.returncode != 0:
        raise RuntimeError(f"Git a échoué avec le code {result.returncode}.")


def clone_or_update(dest):
    if os.path.isdir(os.path.join(dest, ".git")):
        print(f"🔄  Mise à jour du dépôt dans {dest} ...")
        try:
            run_git(["-C", dest, "pull"])
        except RuntimeError as exc:
            sys.exit(f"❌  Impossible de mettre à jour le jeu : {exc}")
        return

    if os.path.isfile(os.path.join(dest, "main.py")):
        print(f"ℹ️   Utilisation de l'installation locale déjà présente : {dest}")
        return

    if os.path.isdir(dest):
        print("🧹  Nettoyage d'un dossier d'installation incomplet...")
        shutil.rmtree(dest)

    print(f"⬇️   Clonage dans {dest} ...")
    try:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        run_git(["clone", REPO_URL, dest])
    except RuntimeError as exc:
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        sys.exit(
            f"❌  Le clonage a échoué : {exc}\n"
            "    Vérifie ta connexion Internet puis relance l'installation."
        )

    if not os.path.isfile(os.path.join(dest, "main.py")):
        sys.exit("❌  Installation incomplète : main.py est absent après le clonage.")


def create_launcher(dest):
    system = platform.system()

    if system == "Windows":
        bat_path = os.path.join(dest, f"{APP_NAME}.bat")
        with open(bat_path, "w") as f:
            f.write(
                "@echo off\n"
                f'cd /d "{dest}"\n'
                f'"{sys.executable}" "main.py"\n'
                "pause\n"
            )

        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        os.makedirs(desktop, exist_ok=True)
        shortcut = os.path.join(desktop, f"{APP_NAME}.bat")
        with open(shortcut, "w") as f:
            f.write(f'@echo off\r\ncall "{bat_path}"\r\n')
        print(f"✅  Lanceur créé : {bat_path}")
        print(f"🖥️   Raccourci Bureau : {shortcut}")
        print(
            f"\n👉  Lance le jeu avec :\n    {bat_path}\n"
            "    — ou double-clique sur l'icône du Bureau"
        )

    else:
        sh_path = os.path.join(dest, f"{APP_NAME}.sh")
        with open(sh_path, "w") as f:
            f.write(ENTRY_SCRIPT)
        os.chmod(sh_path, 0o755)

        bin_link = f"/usr/local/bin/{APP_NAME}"
        try:
            if os.path.lexists(bin_link):
                os.remove(bin_link)
            os.symlink(sh_path, bin_link)
            print(f"✅  Commande globale créée : {bin_link}")
            print(f"\n👉  Lance le jeu depuis n'importe où avec :\n    {APP_NAME}")
        except PermissionError:
            print(f"ℹ️   Lance le jeu avec :\n    {sh_path}")


def remove(dest):
    system = platform.system()
    if system != "Windows":
        link = f"/usr/local/bin/{APP_NAME}"
        if os.path.lexists(link):
            os.remove(link)
            print(f"🗑️   Lien supprimé : {link}")
    else:
        desktop = os.path.join(os.path.expanduser("~"), "Desktop", f"{APP_NAME}.bat")
        if os.path.exists(desktop):
            os.remove(desktop)
            print(f"🗑️   Raccourci supprimé : {desktop}")

    if os.path.isdir(dest):
        shutil.rmtree(dest)
        print(f"🗑️   Répertoire supprimé : {dest}")

    print("✅  Désinstallation terminée.")


def main():
    banner()
    parser = argparse.ArgumentParser(description="Typing Master Pro installer")
    parser.add_argument("--remove", action="store_true", help="Désinstaller le jeu")
    parser.add_argument(
        "--dest",
        default=os.path.join(os.path.expanduser("~"), APP_NAME),
        help="Répertoire d'installation (défaut: ~/typing-master-pro)",
    )
    args = parser.parse_args()

    if args.remove:
        remove(args.dest)
        return

    check_python()
    check_tkinter()
    check_git()
    clone_or_update(args.dest)
    create_launcher(args.dest)
    print("\n🎉  Installation terminée ! Bonne pratique !")


if __name__ == "__main__":
    main()
