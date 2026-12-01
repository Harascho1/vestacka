"""Lab vežba 1 – Zadatak 14: unija

Vraća listu svih elemenata (bilo kog tipa) iz obe liste, bez ponavljanja.
Redosled: prvo elementi prve liste, pa novi elementi druge liste onim
redom kojim se u njoj pojavljuju.

Napomena: PDF navodi [5, 4, "1", "8", 7, 9, 1], tj. 9 pre 1, iako je u
drugoj listi 1 pre 9. Elementi su isti, razlikuje se samo redosled.
"""

from functools import reduce


def unija(prva, druga):
    # Element se dodaje u akumulator samo ako već nije u njemu.
    return reduce(
        lambda acc, x: acc if x in acc else acc + [x],
        prva + druga,
        [],
    )


if __name__ == "__main__":
    print(unija([5, 4, "1", "8", 7], [1, 9, "1"]))
    # očekivano: [5, 4, '1', '8', 7, 1, 9]   (PDF: ..., 7, 9, 1 – vidi napomenu)
