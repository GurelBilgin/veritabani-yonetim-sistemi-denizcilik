INSERT INTO gemiler (seri_numarasi, ad, agirlik, yapim_yili, kapasite, max_agirlik, tur)
VALUES ('TR-001', 'Mavi Ufuk', 12000, 2018, 850, 20000, 'Konteyner');

INSERT INTO limanlar (liman_adi, ulke, nufus, pasaport_istiyor_mu, demirleme_ucreti)
VALUES ('İzmit Limanı', 'Türkiye', 200000, 1, 1500);

INSERT INTO kaptanlar (ad, soyad, adres, vatandaslik, dogum_tarihi, ise_giris_tarihi, lisanslar)
VALUES ('Ahmet', 'Yılmaz', 'Kocaeli', 'Türkiye', '1985-03-12', '2014-06-01', 'Uzakyol Kaptanı');

INSERT INTO murettebat (ad, soyad, adres, vatandaslik, dogum_tarihi, ise_giris_tarihi, gorev)
VALUES ('Mehmet', 'Demir', 'İstanbul', 'Türkiye', '1992-09-20', '2020-01-15', 'Makine Zabiti');

INSERT INTO seferler (gemi_id, kaptan_id, murettebat_id, kalkis_tarihi, donus_tarihi, kalkis_limani_id)
VALUES (1, 1, 1, '2026-06-01', '2026-06-10', 1);
