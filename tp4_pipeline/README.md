# TP4 - Pipeline complet de sauvegarde

## Objectif

Dans ce TP, j'ai regroupé les étapes précédentes :
1. création d'une archive ZIP
2. calcul d'un hash SHA-256
3. chiffrement du fichier ZIP
4. création d'un manifeste
5. restauration du backup

## Fonctionnement

Le script crée un backup chiffré d'un dossier.
Ensuite il vérifie le manifeste, déchiffre l'archive et l'extrait.

## Fichier

- `backup_pipeline.py`

## Lancement

```bash
python backup_pipeline.py
```
