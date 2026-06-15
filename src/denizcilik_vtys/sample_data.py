"""Örnek veri yükleme yardımcıları."""

from __future__ import annotations

from .models import Gemi, Kaptan, Liman, Murettebat, Sefer
from .repository import DenizcilikRepository


def demo_verileri_yukle(repository: DenizcilikRepository) -> dict[str, int]:
    """Veritabanına küçük bir demo veri seti ekler."""
    gemi_id = repository.gemi_ekle(
        Gemi(
            seri_numarasi="TR-001",
            ad="Mavi Ufuk",
            agirlik=12000,
            yapim_yili=2018,
            kapasite=850,
            max_agirlik=20000,
            tur="Konteyner",
        )
    )
    liman_id = repository.liman_ekle(
        Liman(
            liman_adi="İzmit Limanı",
            ulke="Türkiye",
            nufus=200000,
            pasaport_istiyor_mu=True,
            demirleme_ucreti=1500,
        )
    )
    kaptan_id = repository.kaptan_ekle(
        Kaptan(
            ad="Ahmet",
            soyad="Yılmaz",
            adres="Kocaeli",
            vatandaslik="Türkiye",
            dogum_tarihi="1985-03-12",
            ise_giris_tarihi="2014-06-01",
            lisanslar="Uzakyol Kaptanı",
        )
    )
    murettebat_id = repository.murettebat_ekle(
        Murettebat(
            ad="Mehmet",
            soyad="Demir",
            adres="İstanbul",
            vatandaslik="Türkiye",
            dogum_tarihi="1992-09-20",
            ise_giris_tarihi="2020-01-15",
            gorev="Makine Zabiti",
        )
    )
    sefer_id = repository.sefer_ekle(
        Sefer(
            gemi_id=gemi_id,
            kaptan_id=kaptan_id,
            murettebat_id=murettebat_id,
            kalkis_tarihi="2026-06-01",
            donus_tarihi="2026-06-10",
            kalkis_limani_id=liman_id,
        )
    )
    return {
        "gemi_id": gemi_id,
        "liman_id": liman_id,
        "kaptan_id": kaptan_id,
        "murettebat_id": murettebat_id,
        "sefer_id": sefer_id,
    }
