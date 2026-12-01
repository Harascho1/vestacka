"""Računske vežbe PY1 – Primer 3: funkcija koja štampa sve elemente liste

Funkcija stampa prolazi kroz listu petljom for i štampa svaki element
(PY1 str. 40).

Napomena: funkcija sa print nije čista ([F3]). U rešenjima funkcija vraća
rezultat, a štampa se u bloku main.
"""


def stampa(lista):
    for x in lista:
        print(x)


if __name__ == "__main__":
    fruits = ["jabuka", "banana", "kruska"]
    stampa(fruits)
    # očekivano:
    # jabuka
    # banana
    # kruska
