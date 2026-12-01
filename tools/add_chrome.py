"""Ajoute le cadre navigateur (barre d'adresse HTTPS https://lcp-certification-ofdti.fr/<chemin>)
aux visuels SVG existants de docs/screenshots/ — comme des captures de l'app une fois en ligne.

Usage :
    python3 tools/add_chrome.py docs/screenshots
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_screenshots import add_chrome


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "docs", "screenshots")
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".svg"):
            continue
        p = os.path.join(d, fn)
        s = open(p).read()
        s2 = add_chrome(s, fn[:-4])
        if s2 != s:
            open(p, "w").write(s2)
            print("cadre navigateur ajouté :", fn)


if __name__ == "__main__":
    main()
