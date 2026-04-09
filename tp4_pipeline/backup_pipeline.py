import os
import json
import hashlib
import shutil
import zipfile
from datetime import datetime
from cryptography.fernet import Fernet


class BackupManager:
    def __init__(self, source_dir, output_dir="sortie_backup"):
        self.source_dir = source_dir
        self.output_dir = output_dir
        self.archive_path = os.path.join(output_dir, "backup.zip")
        self.encrypted_path = os.path.join(output_dir, "backup.zip.enc")
        self.manifest_path = os.path.join(output_dir, "backup.manifest.json")
        self.key_path = os.path.join(output_dir, "backup.key")
        os.makedirs(self.output_dir, exist_ok=True)

    def create_key(self):
        key = Fernet.generate_key()
        with open(self.key_path, "wb") as f:
            f.write(key)
        return key

    def load_key(self):
        with open(self.key_path, "rb") as f:
            return f.read()

    def create_archive(self):
        with zipfile.ZipFile(self.archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for root, _, files in os.walk(self.source_dir):
                for name in files:
                    full_path = os.path.join(root, name)
                    arcname = os.path.relpath(full_path, self.source_dir)
                    archive.write(full_path, arcname=arcname)
        return self.archive_path

    def sha256_file(self, path):
        digest = hashlib.sha256()
        with open(path, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                digest.update(chunk)
        return digest.hexdigest()

    def encrypt_file(self, input_path, output_path, key):
        with open(input_path, "rb") as f:
            data = f.read()
        encrypted = Fernet(key).encrypt(data)
        with open(output_path, "wb") as f:
            f.write(encrypted)

    def decrypt_file(self, input_path, output_path, key):
        with open(input_path, "rb") as f:
            data = f.read()
        decrypted = Fernet(key).decrypt(data)
        with open(output_path, "wb") as f:
            f.write(decrypted)

    def create_manifest(self):
        files = []
        total_size = 0

        for root, _, names in os.walk(self.source_dir):
            for name in names:
                full_path = os.path.join(root, name)
                rel = os.path.relpath(full_path, self.source_dir)
                size = os.path.getsize(full_path)
                total_size += size
                files.append({
                    "path": rel,
                    "size": size,
                    "sha256": self.sha256_file(full_path)
                })

        manifest = {
            "date_backup": datetime.now().isoformat(timespec="seconds"),
            "source_dir": self.source_dir,
            "total_files": len(files),
            "total_size": total_size,
            "archive_sha256": self.sha256_file(self.archive_path) if os.path.exists(self.archive_path) else None,
            "encrypted_sha256": self.sha256_file(self.encrypted_path) if os.path.exists(self.encrypted_path) else None,
            "files": files
        }

        with open(self.manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)

        return manifest

    def verify_manifest(self):
        with open(self.manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)

        results = []
        for entry in manifest["files"]:
            full_path = os.path.join(self.source_dir, entry["path"])
            exists = os.path.exists(full_path)
            if not exists:
                results.append({"path": entry["path"], "status": "absent", "valid": False})
                continue

            current_hash = self.sha256_file(full_path)
            valid = current_hash == entry["sha256"]
            results.append({
                "path": entry["path"],
                "status": "ok" if valid else "modifié",
                "valid": valid
            })

        return results

    def run_backup(self):
        key = self.create_key()
        self.create_archive()
        self.encrypt_file(self.archive_path, self.encrypted_path, key)
        manifest = self.create_manifest()
        return manifest

    def restore_backup(self, restore_dir="restauration_pipeline"):
        key = self.load_key()
        temp_archive = os.path.join(self.output_dir, "backup_restored.zip")
        self.decrypt_file(self.encrypted_path, temp_archive, key)

        os.makedirs(restore_dir, exist_ok=True)
        with zipfile.ZipFile(temp_archive, "r") as archive:
            archive.extractall(restore_dir)

        return restore_dir


if __name__ == "__main__":
    print("=== TP4 - Pipeline de sauvegarde ===")

    os.makedirs("source_demo/docs", exist_ok=True)
    with open("source_demo/notes.txt", "w", encoding="utf-8") as f:
        f.write("Contenu du fichier principal.\n")
    with open("source_demo/docs/rapport.txt", "w", encoding="utf-8") as f:
        f.write("Rapport confidentiel.\n")

    manager = BackupManager("source_demo")
    manifest = manager.run_backup()
    print("Backup terminé.")
    print("Nombre de fichiers sauvegardés :", manifest["total_files"])

    resultats = manager.verify_manifest()
    print("Vérification manifeste :")
    for ligne in resultats:
        print("-", ligne["path"], ":", ligne["status"])

    dossier_restaure = manager.restore_backup()
    print("Restauration effectuée dans :", dossier_restaure)

    shutil.rmtree("source_demo", ignore_errors=True)
    shutil.rmtree("sortie_backup", ignore_errors=True)
    shutil.rmtree("restauration_pipeline", ignore_errors=True)

    print("Fin du TP4.")
