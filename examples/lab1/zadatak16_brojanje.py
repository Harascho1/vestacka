"""Lab vežba 1 – Zadatak 16: brojanje

Na osnovu rečnika sa vrednostima različitog tipa kreira listu tuple-ova
(naziv tipa, broj vrednosti tog tipa). Tipovi su poređani po prvom
pojavljivanju u rečniku.
"""


def brojanje(recnik):
    nazivi = [type(x).__name__ for x in recnik.values()]
    return [(t, nazivi.count(t)) for t in dict.fromkeys(nazivi)]


if __name__ == "__main__":
    print(brojanje({1: 4, 2: [2, 3], 3: [5, 6], 4: "test", 5: 9, 6: 8}))
    # očekivano: [('int', 3), ('list', 2), ('str', 1)]
