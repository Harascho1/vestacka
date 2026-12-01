"""Lab vežba 1 – Zadatak 2: numlista

Iz liste sa elementima različitog tipa izdvaja vrednosti po tipu i smešta
ih u rečnik. Naziv tipa se dobija preko atributa __name__ nad tipom.
"""


def numlista(lista):
    tipovi = dict.fromkeys(type(x).__name__ for x in lista)
    return {t: list(filter(lambda x: type(x).__name__ == t, lista)) for t in tipovi}


if __name__ == "__main__":
    print(numlista(["Prvi", "Drugi", 2, 3.0, 4, [3, 5]]))
    # očekivano: {'str': ['Prvi', 'Drugi'], 'int': [2, 4], 'list': [[3, 5]]}
