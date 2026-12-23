"""Lab vežba 1 – Zadatak 12: presek

Vraća listu elemenata (bilo kog tipa) koji se nalaze u obe liste, bez
ponavljanja.

Napomena: PDF za primer navodi rezultat [1, "1"], ali int 1 ne postoji u
prvoj listi (tamo je samo string "1"). Po definiciji zadatka, i u skladu sa
zadacima 6 i 14 gde se 1 i "1" razlikuju, tačan rezultat je ["1"].
"""

from functools import reduce


def presek(prva, druga):
    # Akumulator kreće od prazne liste; element se dodaje ako je u drugoj
    # listi i još nije dodat.
    return reduce(
        lambda acc, x: acc + [x] if x in druga and x not in acc else acc,
        prva,
        [],
    )


if __name__ == "__main__":
    print(presek([5, 4, "1", "8", 3, 7], [1, 9, "1"]))
    # očekivano po definiciji: ['1']   (PDF navodi [1, '1'] – vidi napomenu)
