import subprocess
import sys
import os

_HERE = os.path.dirname(os.path.abspath(__file__))


def _launch(script, wpm=0):
    path = os.path.join(_HERE, script)
    subprocess.Popen(
        [sys.executable, path, str(wpm)],
        creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0,
    )


def victoire(wpm=0):
    _launch("anim_victoire.py", wpm)


def echec(wpm=0):
    _launch("anim_echec.py", wpm)
