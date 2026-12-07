#!/usr/bin/env python3
"""Build a clean, self-contained web directory for a future native wrapper."""
from collections import deque
from pathlib import Path
import shutil
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "dist-web"
CORE = ("index.html", "i18n.js", "sw.js", "manifest.webmanifest")
ART = """
archer archer-full thief thief-full blacksmith blacksmith-full edward roderic
aleria brumark wolf bear pit dungeon forest mace horn provisions healing life
castle-open castle-closed logo-es logo-en-transparent story-full ending-victory
ending-defeat bell
""".split()
ASSETS = ["assets/" + n + ".webp" for n in ART] + [
    "assets/shield-transparent-192.png", "assets/shield-transparent-512.png",
    "assets/shared-atlas.png",
    "assets/bell-warning.mp3", "assets/bell-defeat.mp3",
]

def make_transparent(path):
    # Same edge-connected dark-pixel rule as the approved browser logo.
    with Image.open(path) as original:
        image = original.convert("RGBA")
    w, h = image.size
    data = bytearray(image.tobytes())
    visited = bytearray(w * h)
    queue = deque()
    def visit(p):
        if visited[p]:
            return
        visited[p] = 1
        i = 4 * p
        if data[i+3] == 0 or max(data[i:i+3]) <= 44:
            queue.append(p)
    for x in range(w):
        visit(x)
        visit((h-1)*w+x)
    for y in range(h):
        visit(y*w)
        visit(y*w+w-1)
    while queue:
        p = queue.popleft()
        data[4*p+3] = 0
        x = p % w
        if x: visit(p-1)
        if x < w-1: visit(p+1)
        if p >= w: visit(p-w)
        if p < w*(h-1): visit(p+w)
    Image.frombytes("RGBA", (w,h), bytes(data)).save(path, "WEBP", lossless=True)

def main():
    if DEST.is_symlink():
        raise SystemExit("Refusing to replace a symlink")
    if DEST.exists() and not (DEST / ".generated-outlaws").is_file():
        raise SystemExit("dist-web already exists and is not a generated directory")
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        stage = Path(tmp) / "dist-web"
        stage.mkdir()
        for name in (*CORE, *ASSETS):
            target = stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        path = stage / "i18n.js"
        js = path.read_text(encoding="utf-8")
        marker = "const PREBUILT_SPANISH_LOGO=false;"
        direct = "const PREBUILT_SPANISH_LOGO=true;"
        if js.count(marker) == 1:
            make_transparent(stage / "assets/logo-es.webp")
            path.write_text(js.replace(marker, direct), encoding="utf-8")
        elif js.count(direct) != 1:
            raise SystemExit("Unexpected logo build marker")
        (stage / ".generated-outlaws").touch()
        if DEST.exists():
            shutil.rmtree(DEST)
        shutil.move(str(stage), str(DEST))
    print(f"Prepared {len(CORE)} core files and {len(ASSETS)} assets in {DEST}")

if __name__ == "__main__":
    main()
