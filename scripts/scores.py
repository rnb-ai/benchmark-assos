"""Affiche le score de chaque modèle à partir de resultats/notes.csv."""
import csv
from collections import defaultdict
from pathlib import Path

racine = Path(__file__).resolve().parent.parent

with open(racine / "data" / "questions.csv", encoding="utf-8") as f:
    ids = {l["id"] for l in csv.DictReader(f)}

notes = defaultdict(dict)
with open(racine / "resultats" / "notes.csv", encoding="utf-8") as f:
    for l in csv.DictReader(f):
        if l["id"] not in ids or l["note"] not in {"0", "1", "2"}:
            raise SystemExit(f"Ligne invalide : {l}")
        cle = f'{l["modele"]} {l["version"]}'
        notes[cle][l["id"]] = int(l["note"])

if not notes:
    print("Aucune note pour le moment.")
for modele, n in sorted(notes.items(), key=lambda x: -sum(x[1].values())):
    print(f"{modele} : {sum(n.values())}/{2 * len(ids)} ({len(n)}/{len(ids)} questions notées)")
