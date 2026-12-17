#!/usr/bin/env python3
"""Genere app-tel.html : version autonome (hors ligne) de lecteur.html.

Lit INDEX.md et le contenu de chaque article qui y est reference, les
embarque en JSON dans le template tools/app-tel.template.html, et ecrit
le resultat a la racine du projet (app-tel.html). Ce fichier ne depend
d'aucun serveur ni connexion reseau : il peut etre transfere tel quel sur
un telephone et ouvert directement.

A relancer a chaque nouvel article (ou lancer via --watch pour regenerer
automatiquement a chaque modification de INDEX.md ou d'un fichier .md).

Usage :
    python tools/build_app_tel.py
"""

import base64
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_MD = ROOT / "INDEX.md"
TEMPLATE = ROOT / "tools" / "app-tel.template.html"
OUTPUT = ROOT / "app-tel.html"

FIG_RE = re.compile(r"^!\[[^\]]*\]\(([^)]+)\)\s*$", re.MULTILINE)
LINK_RE = re.compile(r"^\|\s*\d{4}-\d{2}-\d{2}\s*\|[^|]+\|[^|]+\|\s*\[lien\]\(([^)]+)\)\s*\|", re.MULTILINE)


def main():
    if not INDEX_MD.exists():
        sys.exit(f"Introuvable : {INDEX_MD}")
    if not TEMPLATE.exists():
        sys.exit(f"Introuvable : {TEMPLATE}")

    index_md = INDEX_MD.read_text(encoding="utf-8")
    paths = LINK_RE.findall(index_md)

    articles = {}
    covers = {}
    figs = {}
    missing = []
    missing_covers = []
    for rel_path in paths:
        f = ROOT / rel_path
        if not f.exists():
            missing.append(rel_path)
            continue
        articles[rel_path] = f.read_text(encoding="utf-8")

        base = rel_path.rsplit("/", 1)[0] + "/" if "/" in rel_path else ""
        for src in FIG_RE.findall(articles[rel_path]):
            fig = ROOT / (base + src)
            if fig.exists():
                mime = "image/png" if fig.suffix.lower() == ".png" else "image/jpeg"
                figs[base + src] = "data:%s;base64,%s" % (mime, base64.b64encode(fig.read_bytes()).decode("ascii"))

        cover_path = f.with_suffix(".jpg")
        if cover_path.exists():
            b64 = base64.b64encode(cover_path.read_bytes()).decode("ascii")
            covers[rel_path] = "data:image/jpeg;base64," + b64
        else:
            missing_covers.append(rel_path)

    if missing:
        sys.exit("Fichiers references dans INDEX.md mais introuvables :\n" + "\n".join(missing))
    if missing_covers:
        print("Attention — pas de couverture JPEG pour :\n" + "\n".join(missing_covers))

    template = TEMPLATE.read_text(encoding="utf-8")
    output = (
        template
        .replace("__EMBEDDED_INDEX_JSON__", json.dumps(index_md))
        .replace("__EMBEDDED_ARTICLES_JSON__", json.dumps(articles))
        .replace("__EMBEDDED_COVERS_JSON__", json.dumps(covers))
        .replace("__EMBEDDED_FIGS_JSON__", json.dumps(figs))
        .replace("__GENERATED_AT_JSON__", json.dumps(datetime.now().isoformat(timespec="seconds")))
    )
    OUTPUT.write_text(output, encoding="utf-8")
    print(f"OK — {OUTPUT} genere avec {len(articles)} article(s), {len(covers)} couverture(s), {len(figs)} figure(s).")
    print("Transfere ce fichier unique sur le telephone (mail a toi-meme, cable, etc.) et ouvre-le directement.")


if __name__ == "__main__":
    main()
