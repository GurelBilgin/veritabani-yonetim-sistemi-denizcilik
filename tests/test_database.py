import sqlite3
import unittest

from denizcilik_vtys.database import connect, initialize_database, list_records
from denizcilik_vtys.models import Gemi, Kaptan, Liman, Murettebat, Sefer
from denizcilik_vtys.repository import DenizcilikRepository
from denizcilik_vtys.sample_data import demo_verileri_yukle


class DatabaseTestleri(unittest.TestCase):
    def setUp(self):
        self.connection = connect(":memory:")
        initialize_database(self.connection)
        self.repository = DenizcilikRepository(self.connection)

    def tearDown(self):
        self.connection.close()

    def test_tablolar_olusturulur(self):
        rows = self.connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        ).fetchall()
        table_names = {row[0] for row in rows}
        self.assertTrue({"gemiler", "limanlar", "kaptanlar", "murettebat", "seferler"}.issubset(table_names))

    def test_gemi_eklenir_ve_listelenir(self):
        record_id = self.repository.gemi_ekle(Gemi("TR-999", "Test Gemisi", 500, 2022, 100, 700, "Yük"))
        self.assertEqual(record_id, 1)
        gemiler = self.repository.listele("gemiler")
        self.assertEqual(len(gemiler), 1)
        self.assertEqual(gemiler[0]["seri_numarasi"], "TR-999")

    def test_ayni_seri_numarasi_tekrar_eklenemez(self):
        gemi = Gemi("TR-111", "Test", 500, 2022, 100, 700, "Yük")
        self.repository.gemi_ekle(gemi)
        with self.assertRaises(sqlite3.IntegrityError):
            self.repository.gemi_ekle(gemi)

    def test_sefer_iliskili_kayitlarla_eklenir(self):
        gemi_id = self.repository.gemi_ekle(Gemi("TR-001", "Mavi", 100, 2020, 50, 150, "Yük"))
        liman_id = self.repository.liman_ekle(Liman("İzmit", "Türkiye", 100000, True, 1000))
        kaptan_id = self.repository.kaptan_ekle(Kaptan("Ali", "Veli", "Kocaeli", "Türkiye", "1980-01-01", "2010-01-01", "A"))
        murettebat_id = self.repository.murettebat_ekle(Murettebat("Ayşe", "Demir", "İstanbul", "Türkiye", "1990-01-01", "2020-01-01", "Zabit"))
        sefer_id = self.repository.sefer_ekle(Sefer(gemi_id, kaptan_id, murettebat_id, "2026-01-01", "2026-01-10", liman_id))
        self.assertEqual(sefer_id, 1)
        self.assertEqual(len(list_records(self.connection, "seferler")), 1)

    def test_demo_verileri_yuklenir(self):
        ids = demo_verileri_yukle(self.repository)
        self.assertEqual(set(ids), {"gemi_id", "liman_id", "kaptan_id", "murettebat_id", "sefer_id"})
        self.assertEqual(len(self.repository.listele("seferler")), 1)


if __name__ == "__main__":
    unittest.main()
