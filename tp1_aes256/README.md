# TP1 - Chiffrement AES avec Fernet

## Objectif

Dans ce TP, le but est de :
- lire un fichier en mode binaire
- générer une clé
- chiffrer un message
- déchiffrer un message
- chiffrer un fichier
- restaurer un fichier

## Ce que j'ai retenu

Le module `cryptography.fernet` simplifie beaucoup le travail.
On n'a pas besoin de gérer l'IV, le padding ou l'authentification à la main.

Par contre il faut bien :
- utiliser les fichiers en mode `rb` et `wb`
- garder la même clé entre le chiffrement et le déchiffrement

## Fichiers

- `tp1_chiffrement.py` : script principal du TP1

## Lancement

```bash
python tp1_chiffrement.py
```

## Résultat attendu

Le script :
1. génère une clé
2. chiffre un message
3. le déchiffre
4. crée un fichier de test
5. chiffre le fichier
6. le restaure
7. vérifie que le contenu restauré est identique
