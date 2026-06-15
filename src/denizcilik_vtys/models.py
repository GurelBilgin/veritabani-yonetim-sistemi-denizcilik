"""Denizcilik veritabanı projesinde kullanılan veri modelleri."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Gemi:
    seri_numarasi: str
    ad: str
    agirlik: float
    yapim_yili: int
    kapasite: float
    max_agirlik: float
    tur: str

    def __post_init__(self) -> None:
        if not self.seri_numarasi.strip():
            raise ValueError("Gemi seri numarası boş olamaz.")
        if not self.ad.strip():
            raise ValueError("Gemi adı boş olamaz.")
        if self.agirlik <= 0:
            raise ValueError("Gemi ağırlığı pozitif olmalıdır.")
        if self.kapasite <= 0:
            raise ValueError("Gemi kapasitesi pozitif olmalıdır.")
        if self.max_agirlik < self.agirlik:
            raise ValueError("Maksimum ağırlık, mevcut ağırlıktan küçük olamaz.")


@dataclass(frozen=True)
class Liman:
    liman_adi: str
    ulke: str
    nufus: int
    pasaport_istiyor_mu: bool
    demirleme_ucreti: float

    def __post_init__(self) -> None:
        if not self.liman_adi.strip():
            raise ValueError("Liman adı boş olamaz.")
        if not self.ulke.strip():
            raise ValueError("Ülke boş olamaz.")
        if self.nufus < 0:
            raise ValueError("Nüfus negatif olamaz.")
        if self.demirleme_ucreti < 0:
            raise ValueError("Demirleme ücreti negatif olamaz.")


@dataclass(frozen=True)
class Kaptan:
    ad: str
    soyad: str
    adres: str
    vatandaslik: str
    dogum_tarihi: str
    ise_giris_tarihi: str
    lisanslar: str

    def __post_init__(self) -> None:
        if not self.ad.strip() or not self.soyad.strip():
            raise ValueError("Kaptan adı ve soyadı boş olamaz.")
        if not self.lisanslar.strip():
            raise ValueError("Kaptan lisans bilgisi boş olamaz.")


@dataclass(frozen=True)
class Murettebat:
    ad: str
    soyad: str
    adres: str
    vatandaslik: str
    dogum_tarihi: str
    ise_giris_tarihi: str
    gorev: str

    def __post_init__(self) -> None:
        if not self.ad.strip() or not self.soyad.strip():
            raise ValueError("Mürettebat adı ve soyadı boş olamaz.")
        if not self.gorev.strip():
            raise ValueError("Görev bilgisi boş olamaz.")


@dataclass(frozen=True)
class Sefer:
    gemi_id: int
    kaptan_id: int
    murettebat_id: int
    kalkis_tarihi: str
    donus_tarihi: str
    kalkis_limani_id: int

    def __post_init__(self) -> None:
        if self.gemi_id <= 0:
            raise ValueError("Gemi ID pozitif olmalıdır.")
        if self.kaptan_id <= 0:
            raise ValueError("Kaptan ID pozitif olmalıdır.")
        if self.murettebat_id <= 0:
            raise ValueError("Mürettebat ID pozitif olmalıdır.")
        if self.kalkis_limani_id <= 0:
            raise ValueError("Kalkış limanı ID pozitif olmalıdır.")
        if not self.kalkis_tarihi.strip() or not self.donus_tarihi.strip():
            raise ValueError("Tarih alanları boş olamaz.")
