from cryptography.fernet import Fernet
import os


def lire_fichier_binaire(chemin):
    with open(chemin, "rb") as fichier:
        return fichier.read()


def ecrire_fichier_binaire(chemin, contenu):
    with open(chemin, "wb") as fichier:
        fichier.write(contenu)


def obtenir_taille_fichier(chemin):
    return os.path.getsize(chemin)


def generer_cle():
    return Fernet.generate_key()


def chiffrer_message(message, cle):
    fernet = Fernet(cle)
    return fernet.encrypt(message.encode("utf-8"))


def dechiffrer_message(message_chiffre, cle):
    fernet = Fernet(cle)
    return fernet.decrypt(message_chiffre).decode("utf-8")


def chiffrer_fichier(chemin_source, chemin_sortie, cle):
    contenu = lire_fichier_binaire(chemin_source)
    fernet = Fernet(cle)
    contenu_chiffre = fernet.encrypt(contenu)
    ecrire_fichier_binaire(chemin_sortie, contenu_chiffre)


def dechiffrer_fichier(chemin_source, chemin_sortie, cle):
    contenu_chiffre = lire_fichier_binaire(chemin_source)
    fernet = Fernet(cle)
    contenu = fernet.decrypt(contenu_chiffre)
    ecrire_fichier_binaire(chemin_sortie, contenu)


if __name__ == "__main__":
    print("=== TP1 - Chiffrement AES / Fernet ===")

    cle = generer_cle()
    print("Clé générée.")

    message = "Bonjour, ceci est un message sensible."
    message_chiffre = chiffrer_message(message, cle)
    message_dechiffre = dechiffrer_message(message_chiffre, cle)

    print("Message original :", message)
    print("Message chiffré  :", message_chiffre[:40], b"...")
    print("Message restauré :", message_dechiffre)

    with open("test.txt", "w", encoding="utf-8") as fichier:
        fichier.write("Ligne 1 : sauvegarde de test\n")
        fichier.write("Ligne 2 : données importantes\n")
        fichier.write("Ligne 3 : fin du fichier\n")

    chiffrer_fichier("test.txt", "test.enc", cle)
    dechiffrer_fichier("test.enc", "test_restaure.txt", cle)

    original = lire_fichier_binaire("test.txt")
    restaure = lire_fichier_binaire("test_restaure.txt")

    print("Taille fichier original :", obtenir_taille_fichier("test.txt"), "octets")
    print("Taille fichier chiffré  :", obtenir_taille_fichier("test.enc"), "octets")

    if original == restaure:
        print("Vérification : OK, le fichier restauré est identique.")
    else:
        print("Vérification : ERREUR, le fichier restauré est différent.")

    for nom in ["test.txt", "test.enc", "test_restaure.txt"]:
        if os.path.exists(nom):
            os.remove(nom)

    print("Fin du TP1.")
