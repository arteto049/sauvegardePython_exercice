# TP2 - Hash SHA-256 et intégrité

## Objectif

Dans ce TP, le but est de :
- calculer l'empreinte SHA-256 d'un fichier
- comparer deux fichiers
- créer un manifeste JSON
- vérifier si un fichier a été modifié

## Ce que j'ai fait

J'ai utilisé `hashlib` pour calculer les empreintes.
J'ai aussi créé un manifeste simple en JSON pour garder :
- le nom du fichier
- sa taille
- son hash
- la date de création du manifeste

## Fichiers

- `tp2_integrite.py` : script principal du TP2

## Lancement

```bash
python tp2_integrite.py
```
