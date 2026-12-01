"""Borba za teritoriju - Faza I: formulacija problema i interfejs.

Pokretanje: python borba_za_teritoriju.py
"""
import random
import tkinter as tk
from tkinter import messagebox

NEUTRALNO, P1, P2 = 0, 1, 2

# Privremena paleta; kasnije se zamenjuje zvanicnom.
PALETA = (
    "#E96F50", "#F4CA58", "#A7D36A", "#9671C4", "#F39C4A",
    "#42B5C4", "#4E77C4", "#D86AA6", "#8D6E63", "#78909C",
    "#2E7D52", "#1F3A5F", "#9E2A3F", "#B5B82E", "#F7B6A6",
)
VELICINA_TABLE = 560
RAZMAK = 2


def ucitaj_paletu(k):
    return {i: PALETA[i] for i in range(k)}


def napravi_pocetno_stanje(n, k, prvi_igrac):
    if not 2 <= n <= 30:
        raise ValueError("N mora biti od 2 do 30.")
    if not 2 <= k <= 15:
        raise ValueError("K mora biti od 2 do 15.")
    if prvi_igrac not in (P1, P2):
        raise ValueError("Prvi igrač mora biti P1 ili P2.")
    tabla = [[[random.randrange(k), NEUTRALNO] for _ in range(n)] for _ in range(n)]
    tabla[0][0][1] = P1
    tabla[n - 1][n - 1][1] = P2
    return {"palette": ucitaj_paletu(k), "board": tabla, "current_player": prvi_igrac}


def u_granicama(n, poz):
    r, c = poz
    return 0 <= r < n and 0 <= c < n


def susedi(n, poz):
    r, c = poz
    kandidati = ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
    return [p for p in kandidati if u_granicama(n, p)]


def region(stanje, igrac):
    return [(r, c)
            for r, red in enumerate(stanje["board"])
            for c, (_, vlasnik) in enumerate(red)
            if vlasnik == igrac]


def boja_regiona(stanje, igrac):
    polja = region(stanje, igrac)
    if not polja:
        return None
    r, c = polja[0]
    return stanje["board"][r][c][0]


def velicina_regiona(stanje, igrac):
    return len(region(stanje, igrac))


def protivnik(igrac):
    return P2 if igrac == P1 else P1


def dozvoljeni_potezi(stanje, igrac):
    tabla = stanje["board"]
    n = len(tabla)
    boje, dodiruju_se = set(), False
    for poz in region(stanje, igrac):
        for r, c in susedi(n, poz):
            boja, vlasnik = tabla[r][c]
            if vlasnik == NEUTRALNO:
                boje.add(boja)
            elif vlasnik == protivnik(igrac):
                dodiruju_se = True
    if dodiruju_se:
        boje.add(boja_regiona(stanje, protivnik(igrac)))
    return sorted(boje)


def kraj_igre(stanje):
    """Vraca (kraj, pobednik); pobednik je None ako je nereseno ili nije kraj."""
    velicina1 = velicina_regiona(stanje, P1)
    velicina2 = velicina_regiona(stanje, P2)
    if velicina1 == 0:
        return True, P2
    if velicina2 == 0:
        return True, P1
    if dozvoljeni_potezi(stanje, stanje["current_player"]):
        return False, None
    if velicina1 == velicina2:
        return True, None
    return True, P1 if velicina1 > velicina2 else P2


def validan_potez(stanje, igrac, boja):
    return boja in dozvoljeni_potezi(stanje, igrac)


class IgraGUI:
    def __init__(self, prozor):
        self.prozor = prozor
        self.prozor.title("Borba za teritoriju")
        self.prozor.resizable(False, False)
        self.okvir = None
        self.stanje = None
        self.covek = P1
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
        self.ko_var = tk.StringVar(value="covek")
        o = self.okvir
        o.config(padx=30, pady=20)
        o.columnconfigure((1, 2), minsize=110, uniform="izbor")
        tk.Label(o, text="Borba za teritoriju",
                 font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=3, pady=(0, 15))
        natpisi = ("N (2-30):", "K (2-15):", "Prvi na potezu:", "Prvi igrač je:")
        for red, natpis in enumerate(natpisi, start=1):
            tk.Label(o, text=natpis).grid(row=red, column=0, sticky="w", padx=(0, 15), pady=4)
        for red, promenljiva in ((1, self.n_var), (2, self.k_var)):
            tk.Entry(o, textvariable=promenljiva, justify="center").grid(
                row=red, column=1, columnspan=2, sticky="ew", pady=4)
        izbori = (
            (3, self.igrac_var, (("P1 (crni)", P1), ("P2 (beli)", P2))),
            (4, self.ko_var, (("Čovek", "covek"), ("Računar", "racunar"))),
        )
        for red, promenljiva, opcije in izbori:
            for kolona, (tekst, vrednost) in enumerate(opcije, start=1):
                tk.Radiobutton(o, text=tekst, variable=promenljiva, value=vrednost).grid(
                    row=red, column=kolona, sticky="w", pady=4)
        tk.Button(o, text="Start", command=self._start).grid(
            row=5, column=0, columnspan=3, sticky="ew", pady=(15, 0), ipady=3)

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
        self.covek = prvi if self.ko_var.get() == "covek" else protivnik(prvi)
        self._ekran_igre()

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
        tk.Button(self.okvir, text="Nova igra",
                  command=self._ekran_parametara, width=18).pack(pady=(10, 0), ipady=3)
        self._osvezi()

    def _osvezi(self):
        self._crtaj_tablu()
        self._crtaj_paletu()
        igrac = self.stanje["current_player"]
        kraj, pobednik = kraj_igre(self.stanje)
        if kraj:
            tekst = "Kraj igre: nerešeno" if pobednik is None else f"Pobednik: P{pobednik}"
        else:
            ko = "čovek" if igrac == self.covek else "računar"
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

    def _klik_paleta(self, dogadjaj):
        if kraj_igre(self.stanje)[0]:
            return
        k = len(self.stanje["palette"])
        boja = int(dogadjaj.x // (VELICINA_TABLE / k))
        if not 0 <= boja < k:
            return
        igrac = self.stanje["current_player"]
        if igrac != self.covek:
            messagebox.showinfo("Računar", "Na potezu je računar (algoritam dolazi u Fazi III).")
        elif validan_potez(self.stanje, igrac, boja):
            messagebox.showinfo("Potez", "Potez je ispravan. Primena poteza dolazi u Fazi II.")
        else:
            messagebox.showwarning("Potez", "Potez nije ispravan: ta boja nije dozvoljena.")


def main():
    prozor = tk.Tk()
    IgraGUI(prozor)
    prozor.mainloop()


if __name__ == "__main__":
    main()
