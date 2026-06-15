"""Komut satırı arayüzü."""

from __future__ import annotations

import argparse
from pathlib import Path

from .database import connect, initialize_database
from .repository import DenizcilikRepository
from .sample_data import demo_verileri_yukle

VALID_TABLES = ["gemiler", "limanlar", "kaptanlar", "murettebat", "seferler"]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Denizcilik VTYS komut satırı aracı")
    parser.add_argument(
        "--db",
        default="data/denizcilik.db",
        help="SQLite veritabanı dosyası yolu",
    )
    parser.add_argument("--init", action="store_true", help="Veritabanı tablolarını oluştur")
    parser.add_argument("--demo", action="store_true", help="Örnek verileri yükle")
    parser.add_argument(
        "--list",
        choices=VALID_TABLES,
        dest="list_table",
        help="Belirtilen tabloyu listele",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    db_path = Path(args.db)

    with connect(db_path) as connection:
        repository = DenizcilikRepository(connection)
        if args.init or args.demo or args.list_table:
            initialize_database(connection)

        if args.demo:
            ids = demo_verileri_yukle(repository)
            print("Demo verileri yüklendi:", ids)

        if args.list_table:
            records = repository.listele(args.list_table)
            if not records:
                print("Kayıt bulunamadı.")
            for record in records:
                print(record)

        if not any([args.init, args.demo, args.list_table]):
            print("Kullanım için --help komutunu çalıştırın.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
