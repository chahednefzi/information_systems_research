import os
import sys

# Allow running from project root
sys.path.insert(0, os.path.dirname(__file__))

from indexation.indexeur import Indexeur
from moteur import Moteur
from interface.app import Interface

def find_collection():
    """Find the document collection directory."""
    candidates = [
        "collections",
        "TP2-Indexation-main/pdfs-main",
        "../TP2-Indexation-main/pdfs-main",
        "pdfs-main",
    ]
    for c in candidates:
        if os.path.isdir(c) and any(
            f.lower().endswith(('.pdf', '.txt', '.html', '.docx'))
            for f in os.listdir(c)
        ):
            print(f"[MAIN] Collection trouvée : {c}")
            return c
    return None

def main():
    print("=" * 50)
    print("  TP5 — Système de Recherche d'Information")
    print("=" * 50)

    dossier = find_collection()
    if not dossier:
        print("[ERREUR] Aucune collection de documents trouvée.")
        print("Placez vos documents dans le dossier 'collections/'")
        print("OU copiez 'TP2-Indexation-main/pdfs-main/' ici.")
        sys.exit(1)

    print(f"[MAIN] Indexation de : {dossier}")
    index = Indexeur()
    index.construire(dossier)

    if not index.docs:
        print("[ERREUR] Aucun document indexé. Vérifiez votre collection.")
        sys.exit(1)

    print(f"[MAIN] {len(index.docs)} documents indexés. Lancement interface...")
    moteur = Moteur(index)
    Interface(moteur)

if __name__ == "__main__":
    main()
