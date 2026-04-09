import os
import zipfile


def lister_fichiers_recursif(dossier_source):
    liste = []
    for racine, _, fichiers in os.walk(dossier_source):
        for fichier in fichiers:
            chemin_complet = os.path.join(racine, fichier)
            liste.append(chemin_complet)
    return liste


def creer_archive_zip(dossier_source, archive_sortie):
    with zipfile.ZipFile(archive_sortie, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for chemin in lister_fichiers_recursif(dossier_source):
            arcname = os.path.relpath(chemin, start=dossier_source)
            archive.write(chemin, arcname=arcname)


def afficher_contenu_archive(archive_zip):
    with zipfile.ZipFile(archive_zip, "r") as archive:
        print("Contenu de l'archive :")
        for nom in archive.namelist():
            print("-", nom)


def extraire_archive_zip(archive_zip, dossier_destination):
    with zipfile.ZipFile(archive_zip, "r") as archive:
        archive.extractall(dossier_destination)


if __name__ == "__main__":
    print("=== TP3 - Archivage ZIP ===")

    os.makedirs("donnees/docs", exist_ok=True)
    with open("donnees/notes.txt", "w", encoding="utf-8") as fichier:
        fichier.write("Contenu principal.\n")
    with open("donnees/docs/rapport.txt", "w", encoding="utf-8") as fichier:
        fichier.write("Rapport à archiver.\n")

    creer_archive_zip("donnees", "backup.zip")
    afficher_contenu_archive("backup.zip")
    extraire_archive_zip("backup.zip", "restauration")

    print("Archive créée puis extraite avec succès.")

    import shutil
    shutil.rmtree("donnees", ignore_errors=True)
    shutil.rmtree("restauration", ignore_errors=True)
    if os.path.exists("backup.zip"):
        os.remove("backup.zip")

    print("Fin du TP3.")
