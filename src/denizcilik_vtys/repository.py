"""Model nesneleri ile veritabanı arasındaki kayıt işlemleri."""

from __future__ import annotations

import sqlite3

from .database import insert_record, list_records
from .models import Gemi, Kaptan, Liman, Murettebat, Sefer


class DenizcilikRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection

    def gemi_ekle(self, gemi: Gemi) -> int:
        return insert_record(
            self.connection,
            "gemiler",
            {
                "seri_numarasi": gemi.seri_numarasi,
                "ad": gemi.ad,
                "agirlik": gemi.agirlik,
                "yapim_yili": gemi.yapim_yili,
                "kapasite": gemi.kapasite,
                "max_agirlik": gemi.max_agirlik,
                "tur": gemi.tur,
            },
        )

    def liman_ekle(self, liman: Liman) -> int:
        return insert_record(
            self.connection,
            "limanlar",
            {
                "liman_adi": liman.liman_adi,
                "ulke": liman.ulke,
                "nufus": liman.nufus,
                "pasaport_istiyor_mu": int(liman.pasaport_istiyor_mu),
                "demirleme_ucreti": liman.demirleme_ucreti,
            },
        )

    def kaptan_ekle(self, kaptan: Kaptan) -> int:
        return insert_record(
            self.connection,
            "kaptanlar",
            {
                "ad": kaptan.ad,
                "soyad": kaptan.soyad,
                "adres": kaptan.adres,
                "vatandaslik": kaptan.vatandaslik,
                "dogum_tarihi": kaptan.dogum_tarihi,
                "ise_giris_tarihi": kaptan.ise_giris_tarihi,
                "lisanslar": kaptan.lisanslar,
            },
        )

    def murettebat_ekle(self, murettebat: Murettebat) -> int:
        return insert_record(
            self.connection,
            "murettebat",
            {
                "ad": murettebat.ad,
                "soyad": murettebat.soyad,
                "adres": murettebat.adres,
                "vatandaslik": murettebat.vatandaslik,
                "dogum_tarihi": murettebat.dogum_tarihi,
                "ise_giris_tarihi": murettebat.ise_giris_tarihi,
                "gorev": murettebat.gorev,
            },
        )

    def sefer_ekle(self, sefer: Sefer) -> int:
        return insert_record(
            self.connection,
            "seferler",
            {
                "gemi_id": sefer.gemi_id,
                "kaptan_id": sefer.kaptan_id,
                "murettebat_id": sefer.murettebat_id,
                "kalkis_tarihi": sefer.kalkis_tarihi,
                "donus_tarihi": sefer.donus_tarihi,
                "kalkis_limani_id": sefer.kalkis_limani_id,
            },
        )

    def listele(self, tablo: str) -> list[dict[str, object]]:
        return list_records(self.connection, tablo)
