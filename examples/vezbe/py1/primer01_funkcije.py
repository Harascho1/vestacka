"""Računske vežbe PY1 – Primer 1: definisanje funkcija

Funkcije sa ključnom reči def (PY1 str. 37): func1 bez argumenata i hello sa
podrazumevanim vrednostima argumenata. hello se poziva bez argumenata, sa
jednim, sa dva i sa imenovanim argumentom.

Napomena: obe funkcije štampaju, jer primer pokazuje sintaksu. U rešenjima je
print samo u bloku main (knowledge/pravila/funkcionalni_stil.md, [F3]).
"""


def func1():
    print("Hello world!")


def hello(param1='hello', param2='world'):
    print('%s, %s!' % (param1, param2))


if __name__ == "__main__":
    func1()
    # očekivano: Hello world!
    hello()
    # očekivano: hello, world!
    hello('Hi')
    # očekivano: Hi, world!
    hello('Nice', 'day')
    # očekivano: Nice, day!
    hello(param2='everyone')
    # očekivano: hello, everyone!
