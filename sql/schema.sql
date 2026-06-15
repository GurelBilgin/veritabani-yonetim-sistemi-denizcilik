PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS gemiler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    seri_numarasi TEXT NOT NULL UNIQUE,
    ad TEXT NOT NULL,
    agirlik REAL NOT NULL CHECK (agirlik > 0),
    yapim_yili INTEGER NOT NULL,
    kapasite REAL NOT NULL CHECK (kapasite > 0),
    max_agirlik REAL NOT NULL CHECK (max_agirlik >= agirlik),
    tur TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS limanlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    liman_adi TEXT NOT NULL,
    ulke TEXT NOT NULL,
    nufus INTEGER NOT NULL CHECK (nufus >= 0),
    pasaport_istiyor_mu INTEGER NOT NULL CHECK (pasaport_istiyor_mu IN (0, 1)),
    demirleme_ucreti REAL NOT NULL CHECK (demirleme_ucreti >= 0)
);

CREATE TABLE IF NOT EXISTS kaptanlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL,
    soyad TEXT NOT NULL,
    adres TEXT NOT NULL,
    vatandaslik TEXT NOT NULL,
    dogum_tarihi TEXT NOT NULL,
    ise_giris_tarihi TEXT NOT NULL,
    lisanslar TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS murettebat (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL,
    soyad TEXT NOT NULL,
    adres TEXT NOT NULL,
    vatandaslik TEXT NOT NULL,
    dogum_tarihi TEXT NOT NULL,
    ise_giris_tarihi TEXT NOT NULL,
    gorev TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS seferler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gemi_id INTEGER NOT NULL,
    kaptan_id INTEGER NOT NULL,
    murettebat_id INTEGER NOT NULL,
    kalkis_tarihi TEXT NOT NULL,
    donus_tarihi TEXT NOT NULL,
    kalkis_limani_id INTEGER NOT NULL,
    FOREIGN KEY (gemi_id) REFERENCES gemiler(id) ON DELETE CASCADE,
    FOREIGN KEY (kaptan_id) REFERENCES kaptanlar(id) ON DELETE RESTRICT,
    FOREIGN KEY (murettebat_id) REFERENCES murettebat(id) ON DELETE RESTRICT,
    FOREIGN KEY (kalkis_limani_id) REFERENCES limanlar(id) ON DELETE RESTRICT
);
