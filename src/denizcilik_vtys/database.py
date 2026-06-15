"""SQLite tabanlı veritabanı katmanı."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Iterable, Mapping, Sequence

SCHEMA_SQL = """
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
"""

TABLES = {"gemiler", "limanlar", "kaptanlar", "murettebat", "seferler"}


def connect(db_path: str | Path) -> sqlite3.Connection:
    """Verilen dosya yolu için SQLite bağlantısı döndürür."""
    path = Path(db_path)
    if path != Path(":memory:"):
        path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database(connection: sqlite3.Connection) -> None:
    """Gerekli tabloları oluşturur."""
    connection.executescript(SCHEMA_SQL)
    connection.commit()


def row_to_dict(row: sqlite3.Row) -> dict[str, object]:
    return {key: row[key] for key in row.keys()}


def insert_record(
    connection: sqlite3.Connection,
    table: str,
    fields: Mapping[str, object],
) -> int:
    """Belirtilen tabloya kayıt ekler ve oluşan id değerini döndürür."""
    if table not in TABLES:
        raise ValueError(f"Bilinmeyen tablo: {table}")
    if not fields:
        raise ValueError("Eklenecek alan bulunamadı.")

    columns = ", ".join(fields.keys())
    placeholders = ", ".join("?" for _ in fields)
    values = tuple(fields.values())
    cursor = connection.execute(
        f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
        values,
    )
    connection.commit()
    return int(cursor.lastrowid)


def list_records(connection: sqlite3.Connection, table: str) -> list[dict[str, object]]:
    """Tablodaki tüm kayıtları id sırasına göre listeler."""
    if table not in TABLES:
        raise ValueError(f"Bilinmeyen tablo: {table}")
    rows = connection.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()
    return [row_to_dict(row) for row in rows]


def delete_record(connection: sqlite3.Connection, table: str, record_id: int) -> int:
    """Belirtilen id değerine sahip kaydı siler ve etkilenen satır sayısını döndürür."""
    if table not in TABLES:
        raise ValueError(f"Bilinmeyen tablo: {table}")
    cursor = connection.execute(f"DELETE FROM {table} WHERE id = ?", (record_id,))
    connection.commit()
    return int(cursor.rowcount)


def execute_many(
    connection: sqlite3.Connection,
    statement: str,
    rows: Iterable[Sequence[object]],
) -> None:
    connection.executemany(statement, rows)
    connection.commit()
