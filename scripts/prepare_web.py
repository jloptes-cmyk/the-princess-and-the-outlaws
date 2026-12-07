#!/usr/bin/env python3
"""Build a clean, self-contained web directory for a future native wrapper."""
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "dist-web"
CORE = ("index.html", "i18n.js", "sw.js", "manifest.webmanifest")
ART = """
archer archer-full thief thief-full blacksmith blacksmith-full edward roderic
aleria brumark wolf bear pit dungeon forest mace horn provisions healing life
castle-open castle-closed logo-es-transparent logo-en-transparent story-full ending-victory
ending-defeat bell
""".split()
ASSETS = ["assets/" + n + ".webp" for n in ART] + [
    "assets/shield-transparent-192.png", "assets/shield-transparent-512.png",
    "assets/shared-atlas.png",
    "assets/bell-warning.mp3", "assets/bell-defeat.mp3",
]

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
        # Native WebView serves local bundled files; a PWA service worker is unnecessary.
        index = stage / "index.html"
        html = index.read_text(encoding="utf-8")
        registration = "if('serviceWorker'in navigator&&location.protocol==='https:')navigator.serviceWorker.register('./sw.js').catch(()=>{});"
        if html.count(registration) != 1:
            raise SystemExit("Unexpected service worker registration")
        index.write_text(html.replace(registration, "// Native bundle: service worker disabled."), encoding="utf-8")
        (stage / ".generated-outlaws").touch()
        if DEST.exists():
            shutil.rmtree(DEST)
        shutil.move(str(stage), str(DEST))
    print(f"Prepared {len(CORE)} core files and {len(ASSETS)} assets in {DEST}")

if __name__ == "__main__":
    main()
