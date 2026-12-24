# Dunder imena u materijalu predmeta

„Dunder” (od *double underscore*) je naziv za imena oblika `__ime__`. Materijal predmeta ne
koristi taj naziv. Lab vežba za `__name__` kaže samo „atribut”.

Osim u vežbama „Neuronske mreže” (NM), sva dunder imena u materijalu su **atributi**, a
specijalne metode (`__len__`, `__add__`, `__init__`, `__str__`, ...) se ne pominju.

## Pravilo

U rešenjima lab vežbi koriste se **samo** dunder imena sa liste ispod. Sva ostala (`__dict__`,
`__class__`, `__doc__`, `__len__`, `__eq__`, ...) se ne koriste, ni direktnim pozivom ni
definisanjem.

Izuzetak je lab 7: klase izvedene iz `Dataset` i `nn.Module` definišu `__init__`, `__len__` i
`__getitem__`, kao na slajdovima NM ([neuronske_mreze.md](pravila/neuronske_mreze.md)).

## Lista

| Ime | Izvor | Šta je | Primer iz PDF-a |
|---|---|---|---|
| `__name__` | [Lab 1, str. 1](../docs/refs/lab/Laboratorijska%20vezba%201%20-%202022.pdf#page=1) (napomena uz zadatak 2) | ime tipa (isto i funkcije ili modula) | `type(5).__name__` → `'int'` |
| `__qualname__` | [Python II, str. 6](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=6) | puno ime funkcije | `stampaj = print`, pa `stampaj.__qualname__` → `'print'` |
| `__annotations__` | [Python II, str. 10](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=10) (samo u komentaru) | rečnik anotacija tipova funkcije | `kvadratPP(x: int) -> (int, str)` daje `{'x': int, 'return': (int, str)}` |
| `__code__` | [Python II, str. 33](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=33) (curry) | kompajlirani kod funkcije | `func.__code__.co_argcount` je broj parametara funkcije |
| `__main__` | [Python II, str. 36](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=36) | ime modula koji je pokrenut direktno | ispis `<function __main__.curry.<locals>.<lambda>(*x, **y)>` |

`co_argcount` nije dunder ime, nego običan atribut objekta koji vraća `__code__`.

## Gde se koriste u rešenjima

- `__name__`:
  - [zadatak 2](../labs/lab1/zadatak02_numlista.py) i [zadatak 16](../labs/lab1/zadatak16_brojanje.py):
    `type(x).__name__` za naziv tipa.
  - svaki fajl u `labs/` i `examples/`: `if __name__ == "__main__":`. Ovo je pravilo repozitorijuma
    (`CLAUDE.md`), a ne predmeta. Koristi samo `__name__` i `__main__` sa liste.
- `__qualname__`, `__annotations__`, `__code__`: nijedan zadatak iz lab vežbe 1 ih ne traži.

## Kako je lista dobijena

Iz svih PDF-ova u `docs/refs/` je izvučen tekst (`pdftotext`), pa su u njemu
tražena imena oblika `__ime__`.

- Lab 1: samo `__name__`.
- Predavanje „Python” (`docs/refs/vezbe/python`): nijedno.
- Predavanje „Python II”: `__qualname__`, `__annotations__`, `__code__`, `__main__`.

- Vežbe „Neuronske mreže”: `__init__`, `__len__`, `__getitem__`, `__main__`, `__name__`.

Termini „dunder”, „magic” i „specijalna metoda” se ne pojavljuju ni u jednom PDF-u.
