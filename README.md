# sauvegardePython

Petit projet Python de sauvegarde sécurisée.

Le but est de faire les exercices du TP1 au TP5 autour de :
- la lecture de fichiers
- le chiffrement AES via Fernet
- la vérification d'intégrité avec SHA-256
- l'archivage ZIP
- un pipeline complet de sauvegarde / restauration
- quelques tests simples inspirés d'ISO 27001

## Structure

```text
sauvegardePython/
├── tp1_aes256/
│   ├── README.md
│   └── tp1_chiffrement.py
├── tp2_sha256/
│   ├── README.md
│   └── tp2_integrite.py
├── tp3_archivage/
│   ├── README.md
│   └── tp3_zip.py
├── tp4_pipeline/
│   ├── README.md
│   └── backup_pipeline.py
├── tp5_iso27001/
│   ├── README.md
│   ├── tests_iso27001.py
│   └── exercices_avances.py
├── data/
│   ├── notes.txt
│   └── rapport.txt
├── .gitignore
├── README.md
├── backup_pipeline.py
├── exercices_avances.py
├── index.py
├── tests_iso27001.py
├── tp1.py
├── tp1_chiffrement.py
├── tp2.py
├── tp2_integrite.py
├── tp3.py
├── tp3_zip.py
└── tp5.py
```

## Installation

```bash
pip install -r requirements.txt
```

## Lancer les scripts

### TP1
```bash
python tp1_aes256/tp1_chiffrement.py
```

### TP2
```bash
python tp2_sha256/tp2_integrite.py
```

### TP3
```bash
python tp3_archivage/tp3_zip.py
```

### TP4
```bash
python tp4_pipeline/backup_pipeline.py
```

### TP5
```bash
python tp5_iso27001/tests_iso27001.py
```

## Résumé

- TP1 : chiffrement / déchiffrement d'un message et d'un fichier
- TP2 : calcul d'empreinte SHA-256 + manifeste JSON
- TP3 : création et extraction d'archive ZIP
- TP4 : pipeline complet de sauvegarde
- TP5 : tests de vérification et petits exercices complémentaires
