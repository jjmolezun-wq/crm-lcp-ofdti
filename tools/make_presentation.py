"""Génère docs/presentation.html : présentation autonome du CRM LCP OFDTI.

Tous les visuels SVG de docs/screenshots/ y sont embarqués en ligne : ouvrir ce fichier
 dans un navigateur (après avoir cloné le dépôt) affiche le rendu final réel des pages,
 avec les vraies polices du navigateur — comme si le CRM était en ligne.

Usage :
    python3 tools/make_presentation.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_screenshots import BASE_URL_ONLINE, PATHS

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SHOTS = os.path.join(DOCS, "screenshots")
OUT = os.path.join(DOCS, "presentation.html")

TITLES = {
    "01-connexion": "Connexion",
    "02-tableau-de-bord-admin": "Tableau de bord admin",
    "03-dossiers": "Liste des dossiers",
    "04-dossier-detail": "Détail d'un dossier",
    "05-certificats": "Registre des certificats OFDTI",
    "06-certificat-imprimable": "Certificat imprimable (V007)",
    "07-factures": "Factures",
    "08-notifications": "Notifications",
    "09-admin-utilisateurs": "Administration (utilisateurs)",
    "10-tableau-de-bord-candidat": "Tableau de bord candidat",
    "11-statistiques": "Statistiques (graphiques)",
    "12-nouveau-dossier": "Nouveau dossier (domaines × types de formation)",
    "13-documents": "Documents de référence",
    "14-profil-organisme": "Profil de l'organisme de formation",
    "15-audit-ecarts": "Phase audit : écarts constatés (vue auditeur)",
    "16-verification-signature": "Vérification de signature du certificat (page publique)",
    "17-inscription": "Inscription OF — bouton « Créer un compte » de ofdti.html",
}

TEMPLATE = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CRM LCP — Certification OFDTI — Présentation</title>
<style>
body{{margin:0;background:#f4f6fa;font-family:Segoe UI,Roboto,Helvetica,Arial,sans-serif;color:#1c2733}}
header{{background:#F0980C;padding:18px 28px;color:#2b1d00}}
header h1{{margin:0;font-size:24px}}
header p{{margin:4px 0 0;font-size:14px;color:#4a3400}}
main{{max-width:1240px;margin:0 auto;padding:24px}}
figure{{margin:0 0 28px;background:#fff;border:1px solid #e2e8f0;border-radius:10px;overflow:hidden;box-shadow:0 2px 8px rgba(28,39,51,.06)}}
.shot svg{{display:block;width:100%;height:auto}}
figcaption{{padding:10px 16px;font-size:14px;border-top:1px solid #e8edf3;color:#5b6b7c}}
figcaption b{{color:#1c2733}}
figcaption code{{background:#f0f3f7;padding:1px 6px;border-radius:4px;color:#b06f00;font-size:13px}}
</style></head><body>
<header><h1>CRM LCP · Certification OFDTI — présentation</h1>
<p>Rendu final des pages tel qu'il sera en ligne sur <b>{base}</b> (cadenas HTTPS) — ouvrir ce fichier dans un navigateur après avoir cloné le dépôt.</p></header>
<main>
{body}
</main></body></html>
"""


def main():
    figures = []
    for fn in sorted(os.listdir(SHOTS)):
        if not fn.endswith(".svg"):
            continue
        name = fn[:-4]
        svg = open(os.path.join(SHOTS, fn)).read().strip()
        url = BASE_URL_ONLINE + PATHS.get(name, "/" + name)
        title = TITLES.get(name, name)
        figures.append(
            f'<figure><div class="shot">{svg}</div>'
            f'<figcaption><b>{name} — {title}</b> &nbsp;·&nbsp; <code>{url}</code></figcaption></figure>'
        )
    html = TEMPLATE.format(base=BASE_URL_ONLINE, body="\n".join(figures))
    with open(OUT, "w") as f:
        f.write(html)
    print(f"{OUT} ({len(html) // 1024} Ko, {len(figures)} écrans)")


if __name__ == "__main__":
    main()
