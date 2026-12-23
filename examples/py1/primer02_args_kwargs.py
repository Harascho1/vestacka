"""Računske vežbe PY1 – Primer 2: *args i **kwargs

Funkcija prima proizvoljan broj argumenata (PY1 str. 38–39). Neimenovani
argumenti stižu kao tuple a, a imenovani kao rečnik k. Isti primer je i u PY2
str. 31–32.

Napomena: funkcija štampa, jer primer pokazuje šta stiže u a i k. U rešenjima
je print samo u bloku main ([F3]).
"""


def funkcija(*a, **k):
    print("args: ", a)
    print("kwargs: ", k)


if __name__ == "__main__":
    funkcija('Jedan', 'Dva', 'Tri', first="Prvi", second="Drugi")
    # očekivano:
    # args:  ('Jedan', 'Dva', 'Tri')
    # kwargs:  {'first': 'Prvi', 'second': 'Drugi'}
