"""Borba za teritoriju - graficki interfejs (tkinter). Logika igre je u igra.py.

Pokretanje: python borba_za_teritoriju.py
"""
import tkinter as tk
from tkinter import filedialog, messagebox

from igra import (NEUTRALNO, P1, P2, napravi_pocetno_stanje, velicina_regiona,
                  protivnik, dozvoljeni_potezi, kraj_igre, validan_potez, odigraj_potez)
from cuvanje import sacuvaj_stanje, ucitaj_stanje

VELICINA_TABLE = 560
RAZMAK = 2


class IgraGUI:
    def __init__(self, prozor):
        self.prozor = prozor
        self.prozor.title("Borba za teritoriju")
        self.prozor.resizable(False, False)
        self.okvir = None
        self.stanje = None
        self.racunar = None
        self._ekran_parametara()

    def _novi_okvir(self):
        if self.okvir:
            self.okvir.destroy()
        self.okvir = tk.Frame(self.prozor, padx=10, pady=10)
        self.okvir.pack()

    def _ekran_parametara(self):
        self._novi_okvir()
        self.n_var = tk.StringVar(value="10")
        self.k_var = tk.StringVar(value="8")
        self.igrac_var = tk.IntVar(value=P1)
        self.rezim_var = tk.StringVar(value="covek-covek")
        o = self.okvir
        o.config(padx=30, pady=20)
        o.columnconfigure((1, 2), minsize=110, uniform="izbor")
        tk.Label(o, text="Borba za teritoriju",
                 font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=3, pady=(0, 15))
        natpisi = ("N (2-30):", "K (2-15):", "Prvi na potezu:", "Režim:")
        for red, natpis in enumerate(natpisi, start=1):
            tk.Label(o, text=natpis).grid(row=red, column=0, sticky="w", padx=(0, 15), pady=4)
        for red, promenljiva in ((1, self.n_var), (2, self.k_var)):
            tk.Entry(o, textvariable=promenljiva, justify="center").grid(
                row=red, column=1, columnspan=2, sticky="ew", pady=4)
        for kolona, (tekst, vrednost) in enumerate((("P1 (crni)", P1), ("P2 (beli)", P2)), start=1):
            tk.Radiobutton(o, text=tekst, variable=self.igrac_var, value=vrednost).grid(
                row=3, column=kolona, sticky="w", pady=4)
        rezimi = (("Čovek – čovek", "covek-covek"),
                  ("Čovek prvi, računar drugi", "covek-racunar"),
                  ("Računar prvi, čovek drugi", "racunar-covek"))
        for red, (tekst, vrednost) in enumerate(rezimi, start=4):
            tk.Radiobutton(o, text=tekst, variable=self.rezim_var, value=vrednost).grid(
                row=red, column=1, columnspan=2, sticky="w", pady=4)
        tk.Button(o, text="Start", command=self._start).grid(
            row=7, column=0, columnspan=3, sticky="ew", pady=(15, 0), ipady=3)
        tk.Button(o, text="Učitaj igru", command=self._ucitaj).grid(
            row=8, column=0, columnspan=3, sticky="ew", pady=(8, 0), ipady=3)

    def _start(self):
        try:
            n, k = int(self.n_var.get()), int(self.k_var.get())
        except ValueError:
            messagebox.showerror("Greška", "N i K moraju biti celi brojevi.")
            return
        prvi = self.igrac_var.get()
        try:
            self.stanje = napravi_pocetno_stanje(n, k, prvi)
        except ValueError as greska:
            messagebox.showerror("Greška", str(greska))
            return
        self._postavi_racunar()
        self._ekran_igre()

    def _postavi_racunar(self):
        """Prvi igrac iz rezima je onaj koji je u stanju na potezu (i kod ucitane igre)."""
        prvi = self.stanje["current_player"]
        rezim = self.rezim_var.get()
        if rezim == "covek-covek":
            self.racunar = None
        elif rezim == "covek-racunar":
            self.racunar = protivnik(prvi)
        else:
            self.racunar = prvi

    def _ucitaj(self):
        putanja = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if not putanja:
            return
        try:
            self.stanje = ucitaj_stanje(putanja)
        except (ValueError, OSError) as greska:
            messagebox.showerror("Greška", str(greska))
            return
        self._postavi_racunar()
        self._ekran_igre()

    def _sacuvaj(self):
        putanja = filedialog.asksaveasfilename(defaultextension=".json",
                                               filetypes=[("JSON", "*.json")])
        if not putanja:
            return
        try:
            sacuvaj_stanje(self.stanje, putanja)
        except OSError as greska:
            messagebox.showerror("Greška", str(greska))

    def _ekran_igre(self):
        self._novi_okvir()
        self.status = tk.Label(self.okvir, font=("Arial", 12, "bold"))
        self.status.pack(pady=(0, 5))
        self.tabla = tk.Canvas(self.okvir, width=VELICINA_TABLE, height=VELICINA_TABLE,
                               highlightthickness=0)
        self.tabla.pack()
        self.paleta = tk.Canvas(self.okvir, width=VELICINA_TABLE, height=36,
                                highlightthickness=0)
        self.paleta.pack(pady=(10, 0))
        self.paleta.bind("<Button-1>", self._klik_paleta)
        dugmad = tk.Frame(self.okvir)
        dugmad.pack(pady=(10, 0))
        for tekst, komanda in (("Sačuvaj", self._sacuvaj), ("Nova igra", self._ekran_parametara)):
            tk.Button(dugmad, text=tekst, command=komanda, width=18).pack(
                side="left", padx=5, ipady=3)
        self._osvezi()

    def _osvezi(self):
        self._crtaj_tablu()
        self._crtaj_paletu()
        igrac = self.stanje["current_player"]
        kraj, pobednik = kraj_igre(self.stanje)
        if kraj:
            tekst = "Kraj igre: nerešeno" if pobednik is None else f"Pobednik: P{pobednik}"
        else:
            ko = "računar" if igrac == self.racunar else "čovek"
            tekst = f"Na potezu: P{igrac} ({ko})"
        self.status.config(text=f"{tekst}   |   Region P1: {velicina_regiona(self.stanje, P1)}"
                                f"   P2: {velicina_regiona(self.stanje, P2)}")

    def _crtaj_tablu(self):
        self.tabla.delete("all")
        polja = self.stanje["board"]
        n = len(polja)
        d = VELICINA_TABLE / n
        razmak = RAZMAK if n <= 15 else 1
        for r in range(n):
            for c in range(n):
                boja, vlasnik = polja[r][c]
                x, y = c * d, r * d
                self.tabla.create_rectangle(x + razmak, y + razmak,
                                            x + d - razmak, y + d - razmak,
                                            fill=self.stanje["palette"][boja], outline="")
                if vlasnik == NEUTRALNO:
                    continue
                pocetno = (r, c) == ((0, 0) if vlasnik == P1 else (n - 1, n - 1))
                precnik = d * (0.34 if pocetno else 0.12)
                cx, cy = x + d / 2, y + d / 2
                ispuna, ivica = ("black", "white") if vlasnik == P1 else ("white", "black")
                self.tabla.create_oval(cx - precnik, cy - precnik, cx + precnik, cy + precnik,
                                       fill=ispuna, outline=ivica)
                if pocetno and d >= 25:
                    self.tabla.create_text(cx, cy, text=f"P{vlasnik}", fill=ivica,
                                           font=("Arial", -int(d * 0.28), "bold"))

    def _crtaj_paletu(self):
        self.paleta.delete("all")
        k = len(self.stanje["palette"])
        sirina = VELICINA_TABLE / k
        dozvoljeni = dozvoljeni_potezi(self.stanje, self.stanje["current_player"])
        for boja, hex_boja in self.stanje["palette"].items():
            x1, x2 = boja * sirina + RAZMAK, (boja + 1) * sirina - RAZMAK
            self.paleta.create_rectangle(x1, 4, x2, 32, fill=hex_boja, outline="gray")
            if boja not in dozvoljeni:
                self.paleta.create_line(x1 + 6, 8, x2 - 6, 28, width=2)
                self.paleta.create_line(x1 + 6, 28, x2 - 6, 8, width=2)

    def _klik_paleta(self, event):
        if kraj_igre(self.stanje)[0]:
            return
        k = len(self.stanje["palette"])
        boja = int(event.x // (VELICINA_TABLE / k))
        if not 0 <= boja < k:
            return
        igrac = self.stanje["current_player"]
        if igrac == self.racunar:
            messagebox.showinfo("Računar", "Na potezu je računar (algoritam dolazi u Fazi III).")
        elif validan_potez(self.stanje, igrac, boja):
            self.stanje = odigraj_potez(self.stanje, boja)
            self._osvezi()
        else:
            messagebox.showwarning("Potez", "Potez nije ispravan: ta boja nije dozvoljena.")


def main():
    prozor = tk.Tk()
    IgraGUI(prozor)
    prozor.mainloop()


if __name__ == "__main__":
    main()
