import hashlib
import json
import os
from datetime import datetime


def calculer_hash_fichier(chemin):
    hasher = hashlib.sha256()
    with open(chemin, "rb") as fichier:
        while True:
            bloc = fichier.read(4096)
            if not bloc:
                break
            hasher.update(bloc)
    return hasher.hexdigest()


def fichiers_identiques(chemin1, chemin2):
    return calculer_hash_fichier(chemin1) == calculer_hash_fichier(chemin2)


def creer_manifeste(dossier_source, liste_fichiers, chemin_manifeste="backup.manifest.json"):
    manifeste = {
        "date_creation": datetime.now().isoformat(timespec="seconds"),
        "total_fichiers": len(liste_fichiers),
        "fichiers": []
    }

    total_octets = 0

    for nom_fichier in liste_fichiers:
        chemin = os.path.join(dossier_source, nom_fichier)
        if not os.path.isfile(chemin):
            continue

        taille = os.path.getsize(chemin)
        hash_fichier = calculer_hash_fichier(chemin)
        manifeste["fichiers"].append({
            "nom": nom_fichier,
            "taille": taille,
            "hash_sha256": hash_fichier
        })
        total_octets += taille

    manifeste["total_octets"] = total_octets

    with open(chemin_manifeste, "w", encoding="utf-8") as fichier:
        json.dump(manifeste, fichier, indent=2, ensure_ascii=False)

    return manifeste


def verifier_manifeste(dossier_source, chemin_manifeste):
    with open(chemin_manifeste, "r", encoding="utf-8") as fichier:
        manifeste = json.load(fichier)

    resultats = []

    for entree in manifeste["fichiers"]:
        chemin = os.path.join(dossier_source, entree["nom"])

        if not os.path.exists(chemin):
            resultats.append({
                "fichier": entree["nom"],
                "etat": "absent",
                "valide": False
            })
            continue

        hash_calcule = calculer_hash_fichier(chemin)
        valide = hash_calcule == entree["hash_sha256"]

        resultats.append({
            "fichier": entree["nom"],
            "etat": "ok" if valide else "modifié",
            "valide": valide,
            "hash_attendu": entree["hash_sha256"],
            "hash_calcule": hash_calcule
        })

    return resultats


def afficher_rapport(resultats):
    print("=== Rapport de vérification ===")
    for resultat in resultats:
        print("-", resultat["fichier"], ":", resultat["etat"])

    tout_valide = all(resultat["valide"] for resultat in resultats)
    print("Statut global :", "OK" if tout_valide else "ERREUR")
    return tout_valide


if __name__ == "__main__":
    print("=== TP2 - Intégrité SHA-256 ===")

    os.makedirs("dossier_test", exist_ok=True)

    with open("dossier_test/a.txt", "w", encoding="utf-8") as fichier:
        fichier.write("Bonjour\n")

    with open("dossier_test/b.txt", "w", encoding="utf-8") as fichier:
        fichier.write("Bonjour\n")

    print("Hash a.txt :", calculer_hash_fichier("dossier_test/a.txt"))
    print("Hash b.txt :", calculer_hash_fichier("dossier_test/b.txt"))
    print("Fichiers identiques :", fichiers_identiques("dossier_test/a.txt", "dossier_test/b.txt"))

    manifeste = creer_manifeste("dossier_test", ["a.txt", "b.txt"])
    print("Manifeste créé avec", manifeste["total_fichiers"], "fichiers.")

    with open("dossier_test/b.txt", "a", encoding="utf-8") as fichier:
        fichier.write("Modification.\n")

    resultats = verifier_manifeste("dossier_test", "backup.manifest.json")
    afficher_rapport(resultats)

    import shutil
    shutil.rmtree("dossier_test", ignore_errors=True)
    if os.path.exists("backup.manifest.json"):
        os.remove("backup.manifest.json")

    print("Fin du TP2.")
