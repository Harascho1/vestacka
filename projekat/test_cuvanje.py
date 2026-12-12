"""Borba za teritoriju - testovi cuvanja i ucitavanja (cuvanje.py).

Pokretanje: python test_cuvanje.py
"""
import json
import os
import tempfile

from igra import P1, P2, napravi_pocetno_stanje, odigraj_potez, dozvoljeni_potezi
from cuvanje import sacuvaj_stanje, ucitaj_stanje


def primer():
    """Primer datoteke iz PDF-a projekta, str. 25."""
    return {"palette": {"0": "#E96F50", "1": "#F4CA58", "2": "#A7D36A", "3": "#9671C4"},
            "board": [[[1, 1], [2, 0], [3, 0]], [[2, 0], [3, 0], [2, 2]], [[1, 0], [0, 0], [2, 2]]],
            "current_player": 1}


def ucitaj(sadrzaj):
    """Upisuje sadrzaj (tekst ili podatke za JSON) u privremenu datoteku i ucitava je."""
    with tempfile.TemporaryDirectory() as folder:
        putanja = os.path.join(folder, "igra.json")
        with open(putanja, "w", encoding="utf-8") as f:
            f.write(sadrzaj if isinstance(sadrzaj, str) else json.dumps(sadrzaj))
        return ucitaj_stanje(putanja)


def proveri_neispravne(losi):
    for sadrzaj in losi:
        try:
            ucitaj(sadrzaj)
            assert False, sadrzaj
        except ValueError:
            pass


def test_cuvanje_i_ucitavanje():
    s = napravi_pocetno_stanje(6, 5, P2)
    s = odigraj_potez(s, dozvoljeni_potezi(s, P2)[0])
    with tempfile.TemporaryDirectory() as folder:
        putanja = os.path.join(folder, "igra.json")
        sacuvaj_stanje(s, putanja)
        assert ucitaj_stanje(putanja) == s
        with open(putanja, encoding="utf-8") as f:
            podaci = json.load(f)
    assert set(podaci) == {"palette", "board", "current_player"}


def test_primer_iz_pdfa():
    s = ucitaj(primer())
    assert s["palette"][0] == "#E96F50" and s["current_player"] == P1
    assert s["board"] == primer()["board"]


def test_zavrsena_igra():
    s = ucitaj({**primer(), "board": [[[1, 1], [1, 1]], [[1, 1], [1, 1]]], "current_player": 2})
    assert s["current_player"] == P2


def test_datoteka_ne_postoji():
    with tempfile.TemporaryDirectory() as folder:
        try:
            ucitaj_stanje(os.path.join(folder, "nema.json"))
            assert False
        except OSError:
            pass


def test_neispravan_json():
    proveri_neispravne(["", "ovo nije json", "[]", "5", "null"])


def test_neispravni_kljucevi():
    proveri_neispravne([{k: v for k, v in primer().items() if k != kljuc} for kljuc in primer()])


def test_neispravan_igrac():
    proveri_neispravne([{**primer(), "current_player": x} for x in (0, 3, "1", 1.0, True, None)])


def test_neispravna_paleta():
    paleta = primer()["palette"]
    proveri_neispravne([{**primer(), "palette": p} for p in (
        {**paleta, "3": "ljubicasta"},
        {**paleta, "3": "#9671C4\n"},
        {**paleta, "3": 5},
        {**paleta, "5": "#9671C4"},                          # nedostaje "4"
        {str(i): "#9671C4" for i in range(16)},              # K = 16
        {"0": "#9671C4"},                                    # K = 1
        ["#E96F50", "#F4CA58", "#A7D36A", "#9671C4"],
    )])


def test_neispravna_tabla():
    tabla = primer()["board"]
    ostali = tabla[1:]
    proveri_neispravne([{**primer(), "board": t} for t in (
        tabla[:2],                                           # nije kvadrat
        [[[1, 1]]],                                          # N = 1
        [[[1, 0]] * 31] * 31,                                # N = 31
        5,
        [5, 5, 5],
        [[[1, 1], [2, 0], 3]] + ostali,
        [[[1, 1], [2, 0], [3, 0, 0]]] + ostali,
        [[[1, 1], [9, 0], [3, 0]]] + ostali,                 # boja van palete
        [[[1, 1], [-1, 0], [3, 0]]] + ostali,
        [[[1, 1], ["2", 0], [3, 0]]] + ostali,
        [[[1, 1], [2, 3], [3, 0]]] + ostali,                 # vlasnik 3
        [[[1, 1], [2, 1], [3, 0]]] + ostali,                 # region P1 u dve boje
        [[[1, 0], [2, 0], [3, 0]]] + ostali,                 # P1 nema pocetno polje
        tabla[:2] + [[[1, 0], [0, 0], [2, 0]]],              # P2 nema pocetno polje
    )])


if __name__ == "__main__":
    for ime, test in list(globals().items()):
        if ime.startswith("test_"):
            test()
    print("Svi testovi prolaze.")
