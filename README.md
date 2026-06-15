# Denizcilik Veritabanı Yönetim Sistemi

Bu proje, **Veri Tabanı Yönetim Sistemleri** dersi kapsamında geliştirilen denizcilik şirketi yönetim uygulamasının düzenlenmiş ve GitHub'a uygun hâle getirilmiş sürümüdür. Projede gemiler, limanlar, kaptanlar, mürettebat ve seferler ilişkisel veritabanı mantığıyla yönetilir.

Uygulama varsayılan olarak **SQLite** kullanır. Böylece ek bir SQL Server kurulumu yapmadan proje yerel bilgisayarda çalıştırılabilir, test edilebilir ve incelenebilir.

## Özellikler

- Gemi, liman, kaptan, mürettebat ve sefer kayıtlarını yönetme
- İlişkisel tablo yapısı ve foreign key kullanımı
- SQLite veritabanı ile dosya tabanlı çalışma
- Tkinter arayüzü üzerinden kayıt ekleme ve listeleme
- Komut satırı üzerinden veritabanı oluşturma, demo veri ekleme ve tablo listeleme
- Model doğrulama kontrolleri
- Unit test desteği

## Proje Yapısı

```text
veritabani-yonetim-sistemi-denizcilik/
├── README.md
├── pyproject.toml
├── .gitignore
├── data/
├── sql/
│   ├── schema.sql
│   └── sample_data.sql
├── src/
│   └── denizcilik_vtys/
│       ├── __init__.py
│       ├── cli.py
│       ├── database.py
│       ├── gui.py
│       ├── models.py
│       ├── repository.py
│       └── sample_data.py
└── tests/
    ├── test_database.py
    └── test_models.py
```

## Kurulum

```bash
python -m pip install -e .
```

## Testleri Çalıştırma

```bash
python -m unittest discover -s tests -v
```

## Komut Satırı Kullanımı

Veritabanı tablolarını oluşturmak için:

```bash
python -m denizcilik_vtys.cli --init
```

Örnek verileri yüklemek için:

```bash
python -m denizcilik_vtys.cli --demo
```

Gemileri listelemek için:

```bash
python -m denizcilik_vtys.cli --list gemiler
```

Farklı bir veritabanı dosyası kullanmak için:

```bash
python -m denizcilik_vtys.cli --db data/test.db --init --demo --list seferler
```

## Grafik Arayüzü Çalıştırma

```bash
python -m denizcilik_vtys.gui
```

Açılan Tkinter arayüzünde gemi, liman, kaptan, mürettebat ve sefer kayıtları eklenebilir. Listeleme sekmesinden kayıtlar görüntülenebilir.

## Veritabanı Tabloları

- `gemiler`
- `limanlar`
- `kaptanlar`
- `murettebat`
- `seferler`

`seferler` tablosu; gemi, kaptan, mürettebat ve liman tablolarına foreign key ile bağlıdır.

## Hazırlayan

- Gürel Bilgin
