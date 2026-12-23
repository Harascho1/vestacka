"""Računske vežbe PY2 – Primer 12: match i case

Pretraga po šablonu (PY2 str. 66–69, Python >= 3.10, [V1]). case se proveravaju
odozgo na dole i izvršava se prvi koji se poklopi:
- ('A' | 'B' | 'C') as slovo: više šablona, poklopljeni ide u slovo;
- 'a' if False: šablon sa uslovom, preskače se kad uslov nije ispunjen;
- ('a', _): _ se poklapa sa bilo čim i ne pamti se;
- {'P': x, **ostali}: šablon za rečnik;
- _ : podrazumevani slučaj.

Za 'a' se nijedan od prvih šablona ne poklapa (string se ne poklapa sa
šablonom tuple-a), pa je rezultat Default.

Napomena: na slajdu je match na vrhu programa i u case se štampa. Ovde je svaki
match u funkciji koja vraća tekst, a štampa se u bloku main ([F3]).
"""


def proveri_slovo(vrednost):
    match vrednost:
        case ('A' | 'B' | 'C') as slovo:  # Više od jednog šablona
            return slovo
        case 'a' if False:  # Uslov nije ispunjen, case se zanemaruje
            return "Uslov"
        case ('a', _):  # Podatak poklopljen sa _ se ignoriše
            return "Novi"
        case _:  # Nijedan prethodni šablon se ne poklapa
            return "Default"


def pozdrav(prvi, drugi):
    match (prvi, drugi):
        case ('P', 'P'):  # Podatak može da bude bilo kog tipa
            return "Dobrodošli, Petar Petrović."
        case {'P': x, **ostali}:
            return f"Rečnik, ključ P, vrednosti: {x}"
        case ('P', x):  # Može da bude i *x, ukoliko ima više vrednosti
            return f'Dobrodošli, Petar {x}.'
        case _:  # Ukoliko nije pronašao ništa ranije
            return "Žao nam je, nema Vas na spisku."


if __name__ == "__main__":
    print(proveri_slovo('a'))
    # očekivano: Default
    [prvi, drugi] = input("Unesite inicijale.")
    print(pozdrav(prvi, drugi))
    # očekivano za ulaz PS: Dobrodošli, Petar S.
