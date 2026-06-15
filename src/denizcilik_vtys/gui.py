"""Tkinter tabanlı basit kullanıcı arayüzü."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from .database import connect, initialize_database
from .models import Gemi, Kaptan, Liman, Murettebat, Sefer
from .repository import DenizcilikRepository


class DenizcilikApp(tk.Tk):
    def __init__(self, db_path: str | Path = "data/denizcilik.db") -> None:
        super().__init__()
        self.title("Denizcilik Şirketi Yönetim Sistemi")
        self.geometry("880x620")
        self.connection = connect(db_path)
        initialize_database(self.connection)
        self.repository = DenizcilikRepository(self.connection)

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self._create_gemi_tab(notebook)
        self._create_liman_tab(notebook)
        self._create_kaptan_tab(notebook)
        self._create_murettebat_tab(notebook)
        self._create_sefer_tab(notebook)
        self._create_liste_tab(notebook)

    def _entry_grid(self, parent: ttk.Frame, labels: list[str]) -> dict[str, ttk.Entry]:
        entries: dict[str, ttk.Entry] = {}
        for row, label in enumerate(labels):
            ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", padx=5, pady=4)
            entry = ttk.Entry(parent, width=40)
            entry.grid(row=row, column=1, sticky="ew", padx=5, pady=4)
            entries[label] = entry
        parent.columnconfigure(1, weight=1)
        return entries

    def _create_gemi_tab(self, notebook: ttk.Notebook) -> None:
        frame = ttk.Frame(notebook, padding=10)
        notebook.add(frame, text="Gemi")
        fields = self._entry_grid(
            frame,
            ["Seri Numarası", "Ad", "Ağırlık", "Yapım Yılı", "Kapasite", "Max Ağırlık", "Tür"],
        )

        def save() -> None:
            try:
                gemi = Gemi(
                    seri_numarasi=fields["Seri Numarası"].get(),
                    ad=fields["Ad"].get(),
                    agirlik=float(fields["Ağırlık"].get()),
                    yapim_yili=int(fields["Yapım Yılı"].get()),
                    kapasite=float(fields["Kapasite"].get()),
                    max_agirlik=float(fields["Max Ağırlık"].get()),
                    tur=fields["Tür"].get(),
                )
                record_id = self.repository.gemi_ekle(gemi)
                messagebox.showinfo("Başarılı", f"Gemi eklendi. ID: {record_id}")
            except Exception as exc:  # noqa: BLE001 - kullanıcıya hata gösterimi
                messagebox.showerror("Hata", str(exc))

        ttk.Button(frame, text="Gemi Ekle", command=save).grid(row=8, column=0, columnspan=2, pady=10)

    def _create_liman_tab(self, notebook: ttk.Notebook) -> None:
        frame = ttk.Frame(notebook, padding=10)
        notebook.add(frame, text="Liman")
        fields = self._entry_grid(frame, ["Liman Adı", "Ülke", "Nüfus", "Pasaport İstiyor mu?", "Demirleme Ücreti"])

        def save() -> None:
            try:
                passport_text = fields["Pasaport İstiyor mu?"].get().strip().lower()
                liman = Liman(
                    liman_adi=fields["Liman Adı"].get(),
                    ulke=fields["Ülke"].get(),
                    nufus=int(fields["Nüfus"].get()),
                    pasaport_istiyor_mu=passport_text in {"evet", "e", "true", "1"},
                    demirleme_ucreti=float(fields["Demirleme Ücreti"].get()),
                )
                record_id = self.repository.liman_ekle(liman)
                messagebox.showinfo("Başarılı", f"Liman eklendi. ID: {record_id}")
            except Exception as exc:
                messagebox.showerror("Hata", str(exc))

        ttk.Button(frame, text="Liman Ekle", command=save).grid(row=6, column=0, columnspan=2, pady=10)

    def _create_kaptan_tab(self, notebook: ttk.Notebook) -> None:
        frame = ttk.Frame(notebook, padding=10)
        notebook.add(frame, text="Kaptan")
        fields = self._entry_grid(
            frame,
            ["Ad", "Soyad", "Adres", "Vatandaşlık", "Doğum Tarihi", "İşe Giriş Tarihi", "Lisanslar"],
        )

        def save() -> None:
            try:
                kaptan = Kaptan(*(field.get() for field in fields.values()))
                record_id = self.repository.kaptan_ekle(kaptan)
                messagebox.showinfo("Başarılı", f"Kaptan eklendi. ID: {record_id}")
            except Exception as exc:
                messagebox.showerror("Hata", str(exc))

        ttk.Button(frame, text="Kaptan Ekle", command=save).grid(row=8, column=0, columnspan=2, pady=10)

    def _create_murettebat_tab(self, notebook: ttk.Notebook) -> None:
        frame = ttk.Frame(notebook, padding=10)
        notebook.add(frame, text="Mürettebat")
        fields = self._entry_grid(
            frame,
            ["Ad", "Soyad", "Adres", "Vatandaşlık", "Doğum Tarihi", "İşe Giriş Tarihi", "Görev"],
        )

        def save() -> None:
            try:
                murettebat = Murettebat(*(field.get() for field in fields.values()))
                record_id = self.repository.murettebat_ekle(murettebat)
                messagebox.showinfo("Başarılı", f"Mürettebat eklendi. ID: {record_id}")
            except Exception as exc:
                messagebox.showerror("Hata", str(exc))

        ttk.Button(frame, text="Mürettebat Ekle", command=save).grid(row=8, column=0, columnspan=2, pady=10)

    def _create_sefer_tab(self, notebook: ttk.Notebook) -> None:
        frame = ttk.Frame(notebook, padding=10)
        notebook.add(frame, text="Sefer")
        fields = self._entry_grid(
            frame,
            ["Gemi ID", "Kaptan ID", "Mürettebat ID", "Kalkış Tarihi", "Dönüş Tarihi", "Kalkış Limanı ID"],
        )

        def save() -> None:
            try:
                sefer = Sefer(
                    gemi_id=int(fields["Gemi ID"].get()),
                    kaptan_id=int(fields["Kaptan ID"].get()),
                    murettebat_id=int(fields["Mürettebat ID"].get()),
                    kalkis_tarihi=fields["Kalkış Tarihi"].get(),
                    donus_tarihi=fields["Dönüş Tarihi"].get(),
                    kalkis_limani_id=int(fields["Kalkış Limanı ID"].get()),
                )
                record_id = self.repository.sefer_ekle(sefer)
                messagebox.showinfo("Başarılı", f"Sefer eklendi. ID: {record_id}")
            except Exception as exc:
                messagebox.showerror("Hata", str(exc))

        ttk.Button(frame, text="Sefer Ekle", command=save).grid(row=7, column=0, columnspan=2, pady=10)

    def _create_liste_tab(self, notebook: ttk.Notebook) -> None:
        frame = ttk.Frame(notebook, padding=10)
        notebook.add(frame, text="Listele")
        table_var = tk.StringVar(value="gemiler")
        combo = ttk.Combobox(
            frame,
            textvariable=table_var,
            values=["gemiler", "limanlar", "kaptanlar", "murettebat", "seferler"],
            state="readonly",
        )
        combo.pack(anchor="w", pady=5)
        text = tk.Text(frame, height=25)
        text.pack(fill="both", expand=True)

        def refresh() -> None:
            text.delete("1.0", tk.END)
            for record in self.repository.listele(table_var.get()):
                text.insert(tk.END, f"{record}\n")

        ttk.Button(frame, text="Listele", command=refresh).pack(anchor="w", pady=5)

    def destroy(self) -> None:
        self.connection.close()
        super().destroy()


def main() -> None:
    app = DenizcilikApp()
    app.mainloop()


if __name__ == "__main__":
    main()
