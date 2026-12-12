"""Borba za teritoriju - testovi logike igre (igra.py).

Pokretanje: python test_igra.py
"""
from igra import (P1, P2, ucitaj_paletu, napravi_pocetno_stanje, velicina_regiona,
                  dozvoljeni_potezi, validan_potez, kraj_igre)


def tabla(boje, vlasnici):
    """tabla("012 312", "100 002") -> [[[0, 1], [1, 0], [2, 0]], [[3, 0], [1, 0], [2, 2]]]"""
    return [[[int(b), int(v)] for b, v in zip(rb, rv)]
            for rb, rv in zip(boje.split(), vlasnici.split())]


def stanje(t, igrac=P1, k=4):
    return {"palette": ucitaj_paletu(k), "board": t, "current_player": igrac}


def test_pocetno_stanje():
    s = napravi_pocetno_stanje(5, 4, P2)
    assert len(s["board"]) == 5 and all(len(red) == 5 for red in s["board"])
    assert s["board"][0][0][1] == P1 and s["board"][4][4][1] == P2
    assert velicina_regiona(s, P1) == velicina_regiona(s, P2) == 1
    assert s["current_player"] == P2 and len(s["palette"]) == 4


def test_pocetno_stanje_granice():
    for n, k in ((1, 4), (31, 4), (5, 1), (5, 16)):
        try:
            napravi_pocetno_stanje(n, k, P1)
            assert False, (n, k)
        except ValueError:
            pass


def test_dozvoljeni_bez_dodira():
    s = stanje(tabla("012 312 230", "100 000 002"))
    assert dozvoljeni_potezi(s, P1) == [1, 3]
    assert dozvoljeni_potezi(s, P2) == [2, 3]


def test_dozvoljeni_uz_dodir():
    s = stanje(tabla("002 311 231", "110 022 002"))
    assert dozvoljeni_potezi(s, P1) == [1, 2, 3]
    assert not validan_potez(s, P1, 0)


def test_kraj_igre():
    assert kraj_igre(stanje(tabla("00 00", "11 11"), P2)) == (True, P1)
    assert kraj_igre(stanje(tabla("00 00", "11 22"))) == (False, None)


if __name__ == "__main__":
    for ime, test in list(globals().items()):
        if ime.startswith("test_"):
            test()
    print("Svi testovi prolaze.")
