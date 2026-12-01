"""Lab vežba 1 – Zadatak 15: izdvoji

Iz svake podliste izdvaja n-ti element, gde je n=0 za prvu podlistu i raste
za 1 sa svakom sledećom. Ako n-ti element ne postoji, upisuje se 0.

Primer iz PDF-a prosleđuje podliste kao zasebne argumente, pa funkcija
prima promenljiv broj argumenata (*args).
"""


def izdvoji(*podliste):
    return [p[n] if n < len(p) else 0 for n, p in enumerate(podliste)]


if __name__ == "__main__":
    print(izdvoji([5, 4, 4], [1, 9, 1], [5, 6], [4, 6, 10, 12]))
    # očekivano: [5, 9, 0, 12]
