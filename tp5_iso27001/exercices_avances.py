import os
import shutil
from datetime import datetime, timedelta


def rotation_simple_fichiers(dossier, jours_max=30):
    maintenant = datetime.now()
    archives_supprimees = []

    for nom in os.listdir(dossier):
        chemin = os.path.join(dossier, nom)
        if not os.path.isfile(chemin):
            continue

        age = maintenant - datetime.fromtimestamp(os.path.getmtime(chemin))
        if age > timedelta(days=jours_max):
            os.remove(chemin)
            archives_supprimees.append(nom)

    return archives_supprimees


def backup_incremental(source_dir, previous_manifest_paths):
    fichiers_modifies = []

    for root, _, files in os.walk(source_dir):
        for name in files:
            full_path = os.path.join(root, name)
            fichiers_modifies.append(full_path)

    return fichiers_modifies


def quarantaine_fichier(chemin_fichier, dossier_quarantaine):
    os.makedirs(dossier_quarantaine, exist_ok=True)
    destination = os.path.join(dossier_quarantaine, os.path.basename(chemin_fichier))
    shutil.move(chemin_fichier, destination)
    return destination


if __name__ == "__main__":
    print("Exercices avancés chargés.")
    print("- rotation_simple_fichiers")
    print("- backup_incremental")
    print("- quarantaine_fichier")
