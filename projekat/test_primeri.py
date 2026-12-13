"""Borba za teritoriju - testovi nad stanjima sa slajdova projekta (folder primeri/).

Broj u imenu datoteke je strana PDF-a projekta na kojoj je prikazano to stanje.
Datoteka los_primer.json nije sa slajda, vec je namerno neispravna.
Pokretanje: python test_primeri.py
"""
import os

from igra import P1, P2, velicina_regiona, dozvoljeni_potezi, kraj_igre, odigraj_potez
from cuvanje import ucitaj_stanje


def folder_primera():
    """Testovi se pokrecu iz foldera projekat/ ili iz korena repozitorijuma."""
    return "primeri" if os.path.isdir("primeri") else os.path.join("projekat", "primeri")


def primer(ime):
    return ucitaj_stanje(os.path.join(folder_primera(), ime + ".json"))


def odigraj_poteze(stanje, boje):
    for boja in boje:
        stanje = odigraj_potez(stanje, boja)
    return stanje


def proveri_stanje(ime, igrac, velicine, boje):
    """Boje su one koje na slajdu nisu precrtane u paleti."""
    s = primer(ime)
    assert s["current_player"] == igrac
    assert (velicina_regiona(s, P1), velicina_regiona(s, P2)) == velicine
    assert dozvoljeni_potezi(s, igrac) == boje
    assert kraj_igre(s) == (False, None)


def test_pocetno_stanje():
    s = primer("str17_pocetno")
    assert len(s["board"]) == 10 and len(s["palette"]) == 8
    proveri_stanje("str17_pocetno", P1, (1, 1), [1, 6])


def test_stanja_u_toku_igre():
    proveri_stanje("str20_pre_poteza", P2, (12, 8), [0, 2, 4, 6])
    proveri_stanje("str18_u_toku", P1, (12, 11), [3, 4, 5, 6])
    proveri_stanje("str13_u_toku", P1, (20, 17), [0, 2, 3, 5, 6, 7])


def test_primer_json_datoteke():
    # Na str. 25 nema palete sa precrtanim bojama; dozvoljena boja sledi iz pravila igre.
    proveri_stanje("str25_json", P1, (1, 2), [2])


def test_kraj_igre():
    s = primer("str19_kraj")
    assert kraj_igre(s) == (True, P1)
    assert velicina_regiona(s, P2) == 0


def test_potez_sa_slajda():
    """Str. 20 i 21: P2 bira zelenu boju (2) i dobija 3 nova polja."""
    assert odigraj_potez(primer("str20_pre_poteza"), 2) == primer("str18_u_toku")


def test_partija_sa_slajdova():
    """Slajdovi prikazuju jednu partiju. Potezi izmedju njih nisu dati, vec su nadjeni pretragom."""
    s = odigraj_poteze(primer("str17_pocetno"), [1, 1, 5, 3, 2, 1, 7])
    assert s == primer("str20_pre_poteza")
    s = odigraj_poteze(primer("str18_u_toku"), [3, 4, 4, 6])
    assert s == primer("str13_u_toku")
    s = odigraj_poteze(primer("str13_u_toku"), [0, 0, 6, 3, 7, 7, 4, 2, 2])
    assert s == primer("str19_kraj")


def test_los_primer():
    """Jedno polje ima vlasnika 3, pa se datoteka ne ucitava."""
    try:
        primer("los_primer")
        assert False
    except ValueError as greska:
        assert str(greska) == "Vlasnik polja mora biti 0, 1 ili 2."


def test_igranje_do_kraja():
    """Svako stanje sa slajdova se ucita i igra se nastavi do kraja."""
    imena = sorted(ime for ime in os.listdir(folder_primera()) if ime.startswith("str"))
    assert len(imena) == 6
    for ime in imena:
        s = ucitaj_stanje(os.path.join(folder_primera(), ime))
        while not kraj_igre(s)[0]:
            igrac = s["current_player"]
            novo = odigraj_potez(s, dozvoljeni_potezi(s, igrac)[0])
            assert velicina_regiona(novo, igrac) > velicina_regiona(s, igrac), ime
            s = novo


if __name__ == "__main__":
    for ime, test in list(globals().items()):
        if ime.startswith("test_"):
            test()
    print("Svi testovi prolaze.")
