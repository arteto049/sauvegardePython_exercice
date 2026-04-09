import os
import shutil
import tempfile
import unittest

from tp4_pipeline.backup_pipeline import BackupManager


class TestSauvegarde(unittest.TestCase):
    def setUp(self):
        self.temp_root = tempfile.mkdtemp(prefix="backup_test_")
        self.source = os.path.join(self.temp_root, "source")
        os.makedirs(os.path.join(self.source, "docs"), exist_ok=True)

        with open(os.path.join(self.source, "a.txt"), "w", encoding="utf-8") as f:
            f.write("Bonjour\n")
        with open(os.path.join(self.source, "docs", "b.txt"), "w", encoding="utf-8") as f:
            f.write("Document\n")

        self.output = os.path.join(self.temp_root, "output")
        self.restore = os.path.join(self.temp_root, "restore")
        self.manager = BackupManager(self.source, self.output)

    def tearDown(self):
        shutil.rmtree(self.temp_root, ignore_errors=True)

    def test_backup_cree_les_fichiers_attendus(self):
        self.manager.run_backup()
        self.assertTrue(os.path.exists(os.path.join(self.output, "backup.zip")))
        self.assertTrue(os.path.exists(os.path.join(self.output, "backup.zip.enc")))
        self.assertTrue(os.path.exists(os.path.join(self.output, "backup.manifest.json")))
        self.assertTrue(os.path.exists(os.path.join(self.output, "backup.key")))

    def test_verification_manifeste_ok(self):
        self.manager.run_backup()
        resultats = self.manager.verify_manifest()
        self.assertTrue(all(item["valid"] for item in resultats))

    def test_verification_manifeste_detecte_modification(self):
        self.manager.run_backup()
        with open(os.path.join(self.source, "a.txt"), "a", encoding="utf-8") as f:
            f.write("modifié")
        resultats = self.manager.verify_manifest()
        self.assertTrue(any(not item["valid"] for item in resultats))

    def test_restauration(self):
        self.manager.run_backup()
        self.manager.restore_backup(self.restore)
        self.assertTrue(os.path.exists(os.path.join(self.restore, "a.txt")))
        self.assertTrue(os.path.exists(os.path.join(self.restore, "docs", "b.txt")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
