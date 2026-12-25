#!/usr/bin/env python3
"""Vérifie les fiches et prépare les liens projets <-> publications avant la génération du site.

- Signale en français toute erreur de saisie (identifiant de projet inconnu, catégorie qui ne
  correspond pas au dossier, champ obligatoire manquant) et arrête la construction.
- Sur GitHub (variable CI), complète automatiquement :
    * l'identifiant du projet dans les fiches (ligne « projets: auto »),
    * la liste « Projets associés » dans les publications.
  En local, ces deux étapes sont ignorées : les fichiers ne sont jamais modifiés.
"""
import os
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIERS = {
    "recherche": "Recherche et expérimentation",
    "conseil": "Conseil agricole et accompagnement",
    "innovation": "Innovation et conception d'outils",
}
EN_LIGNE = os.environ.get("CI", "").lower() == "true"
erreurs, infos = [], []


def entete(texte):
    m = re.match(r"^---\s*\n(.*?)\n---\s*(\n|$)", texte, re.S)
    return m.group(1) if m else ""


def champ(ent, nom):
    m = re.search(rf"^{re.escape(nom)}:[ \t]*(.*?)[ \t]*$", ent, re.M)
    if not m:
        return None
    return m.group(1).split(" #")[0].strip().strip('"').strip("'")


def liste(ent, nom):
    m = re.search(rf"^{re.escape(nom)}:[ \t]*\[(.*?)\]", ent, re.M)
    if not m:
        return []
    return [x.strip().strip('"').strip("'") for x in m.group(1).split(",") if x.strip()]


def fichiers(dossier):
    return sorted(
        p for p in (RACINE / "realisations" / dossier).glob("*.qmd")
        if p.name != "index.qmd" and not p.name.startswith("_")
    )


# ---------- projets ----------
projets = {}
for dossier, categorie in DOSSIERS.items():
    for f in fichiers(dossier):
        t = f.read_text(encoding="utf-8")
        e = entete(t)
        pid = f.stem
        projets[pid] = {
            "dossier": dossier,
            "titre": champ(e, "title") or pid,
            "brouillon": (champ(e, "draft") or "").lower() == "true",
        }
        for obligatoire in ("title", "description", "categories"):
            if not champ(e, obligatoire):
                erreurs.append(f"Fiche « {dossier}/{f.name} » : le champ « {obligatoire} » est obligatoire.")
        if categorie not in liste(e, "categories"):
            erreurs.append(
                f"Fiche « {dossier}/{f.name} » : la catégorie doit être [{categorie}] "
                f"puisque la fiche est dans le dossier « {dossier} »."
            )
        m = re.search(r"^\s+projets:[ \t]*(\S+)", e, re.M)
        if m and m.group(1) not in ("auto", pid):
            erreurs.append(
                f"Fiche « {dossier}/{f.name} » : la ligne « projets: {m.group(1)} » doit être "
                f"« projets: auto » (ou « projets: {pid} »)."
            )
        if EN_LIGNE and re.search(r"^(\s+projets:[ \t]*)auto\b", t, re.M):
            t = re.sub(r"^(\s+projets:[ \t]*)auto\b", rf"\g<1>{pid}", t, flags=re.M)
            f.write_text(t, encoding="utf-8")

# ---------- publications ----------
MARQUE = re.compile(r"<!-- projets-auto -->.*?<!-- /projets-auto -->", re.S)
for f in sorted(
    p for p in (RACINE / "realisations" / "publications").glob("*.qmd")
    if p.name != "index.qmd" and not p.name.startswith("_")
):
    t = f.read_text(encoding="utf-8")
    e = entete(t)
    for obligatoire in ("title", "categories"):
        if not champ(e, obligatoire):
            erreurs.append(f"Publication « {f.name} » : le champ « {obligatoire} » est obligatoire.")
    if not champ(e, "annee"):
        infos.append(f"Publication « {f.name} » : pas d'année renseignée (champ « annee »).")
    liees = liste(e, "projets")
    for pid in liees:
        if pid not in projets:
            erreurs.append(
                f"Publication « {f.name} » : le projet « {pid} » n'existe pas. "
                f"Identifiants possibles : {', '.join(sorted(projets)) or 'aucun'}."
            )
    if EN_LIGNE and MARQUE.search(t):
        visibles = [p for p in liees if p in projets and not projets[p]["brouillon"]]
        if visibles:
            lignes = "\n".join(
                f"- [{projets[p]['titre']}](../{projets[p]['dossier']}/{p}.qmd)" for p in visibles
            )
            bloc = f"<!-- projets-auto -->\n## Projets associés\n\n{lignes}\n<!-- /projets-auto -->"
        else:
            bloc = "<!-- projets-auto -->\n<!-- /projets-auto -->"
        f.write_text(MARQUE.sub(lambda _: bloc, t), encoding="utf-8")

for i in infos:
    print("INFO  ", i)
if erreurs:
    print("\nLa construction du site est arrêtée : corrige d'abord ces points.\n")
    for er in erreurs:
        print("ERREUR", er)
    sys.exit(1)
print("Vérification des fiches : OK" + (" (liens automatiques complétés)" if EN_LIGNE else " (mode local : aucun fichier modifié)"))
