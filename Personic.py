"""Windows launcher for an extracted SRB2 Persona installation."""
import os
from pathlib import Path
import subprocess
import sys
import secrets
import ExtraMusicEverywhere as eme

ROOT = Path(__file__).resolve().parent

def launch(game, exe):
    if not (game / "SRB2P-main.pk3").is_file():
        raise ValueError("Place this mod folder directly inside the SRB2 Persona folder containing SRB2P-main.pk3.")
    if exe is None:
        choices = [p for p in game.glob("*.exe") if "srb2" in p.stem.lower() and "unins" not in p.stem.lower()]
        if len(choices) != 1:
            raise ValueError("Drag the SRB2 Persona executable onto Play.cmd to select it.")
        exe = choices[0]
    if not exe.is_file() or exe.parent != game or exe.suffix.lower() != ".exe":
        raise ValueError("Choose the game executable in the parent folder.")
    eme.GAME = game
    eme.LIB = ROOT / "music"
    eme.DEST = game / "luafiles" / "client"
    files = [ROOT / "MilkyPersona.wad", game / "addons" / eme.CTRL]
    if eme.build():
        files.append(eme.DEST / eme.AUDIO)
    eme.atomic(eme.DEST / "emeseed.txt", (str(secrets.randbelow(65536)) + "\n").encode())
    return subprocess.call([str(exe), "-file", *map(str, files)], cwd=game)

if __name__ == "__main__":
    try:
        sys.exit(launch(ROOT.parent, Path(sys.argv[1]).resolve() if len(sys.argv)>1 else None))
    except (OSError, ValueError) as exc:
        print(exc)
        print("For custom songs, install FFmpeg on PATH. See README.md.")
        sys.exit(1)
