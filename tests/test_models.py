import unittest

from denizcilik_vtys.models import Gemi, Liman


class ModelTestleri(unittest.TestCase):
    def test_gemi_max_agirlik_mevcut_agirliktan_kucuk_olamaz(self):
        with self.assertRaises(ValueError):
            Gemi("S-1", "Test", 100, 2020, 50, 90, "Yük")

    def test_liman_negatif_demirleme_ucreti_kabul_etmez(self):
        with self.assertRaises(ValueError):
            Liman("Test Limanı", "Türkiye", 1000, True, -1)

    def test_gecerli_gemi_olusturulur(self):
        gemi = Gemi("S-2", "Akdeniz", 1000, 2021, 200, 1500, "Ro-Ro")
        self.assertEqual(gemi.ad, "Akdeniz")


if __name__ == "__main__":
    unittest.main()
