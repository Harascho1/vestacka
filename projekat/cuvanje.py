"""Borba za teritoriju - cuvanje i ucitavanje stanja igre.

Datoteka je JSON u formatu iz PDF-a projekta (str. 25): "palette", "board" i "current_player".
"""
import json
import re

from igra import NEUTRALNO, P1, P2, region


def sacuvaj_stanje(stanje, putanja):
    with open(putanja, "w", encoding="utf-8") as f:
        json.dump(stanje, f, indent=4)


def ceo_broj(x, najmanji, najveci):
    """Da li je x ceo broj u granicama; tekst, 1.0 i true iz JSON-a nisu."""
    return type(x) == int and najmanji <= x <= najveci


def proveri_paletu(paleta):
    if not isinstance(paleta, dict) or not 2 <= len(paleta) <= 15:
        raise ValueError("Paleta mora imati od 2 do 15 boja.")
    for i in range(len(paleta)):
        if str(i) not in paleta:
            raise ValueError(f"U paleti nedostaje boja {i}.")
        boja = paleta[str(i)]
        if not isinstance(boja, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", boja):
            raise ValueError(f"Boja {i} u paleti nije HEX vrednost oblika #RRGGBB.")


def proveri_tablu(tabla, k):
    if not isinstance(tabla, list) or not 2 <= len(tabla) <= 30:
        raise ValueError("Tabla mora imati od 2 do 30 redova.")
    n = len(tabla)
    for red in tabla:
        if not isinstance(red, list) or len(red) != n:
            raise ValueError("Tabla mora biti kvadratna.")
        for polje in red:
            if not isinstance(polje, list) or len(polje) != 2:
                raise ValueError("Svako polje mora biti oblika [boja, vlasnik].")
            boja, vlasnik = polje
            if not ceo_broj(boja, 0, k - 1):
                raise ValueError("Boja polja ne postoji u paleti.")
            if not ceo_broj(vlasnik, NEUTRALNO, P2):
                raise ValueError("Vlasnik polja mora biti 0, 1 ili 2.")


def proveri_regione(stanje):
    tabla = stanje["board"]
    # Posle preuzimanja protivnika oba pocetna polja pripadaju pobedniku.
    pocetna_polja = (tabla[0][0][1], tabla[-1][-1][1])
    if pocetna_polja not in ((P1, P2), (P1, P1), (P2, P2)):
        raise ValueError("Početna polja ne pripadaju igračima.")
    for igrac in (P1, P2):
        if len({tabla[r][c][0] for r, c in region(stanje, igrac)}) > 1:
            raise ValueError(f"Region igrača P{igrac} mora biti u jednoj boji.")


def ucitaj_stanje(putanja):
    """Vraca sacuvano stanje; za neispravne podatke baca ValueError."""
    with open(putanja, encoding="utf-8") as f:
        try:
            podaci = json.load(f)
        except ValueError:
            raise ValueError("Datoteka nije ispravan JSON.")
    kljucevi = ("palette", "board", "current_player")
    if not isinstance(podaci, dict) or not all(x in podaci for x in kljucevi):
        raise ValueError("Datoteka mora imati palette, board i current_player.")
    paleta, tabla, igrac = [podaci[x] for x in kljucevi]
    proveri_paletu(paleta)
    proveri_tablu(tabla, len(paleta))
    if not ceo_broj(igrac, P1, P2):
        raise ValueError("Igrač na potezu mora biti 1 ili 2.")
    # JSON cuva kljuceve palete kao tekst, a u stanju su celi brojevi.
    stanje = {"palette": {i: paleta[str(i)] for i in range(len(paleta))},
              "board": tabla, "current_player": igrac}
    proveri_regione(stanje)
    return stanje
