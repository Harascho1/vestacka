# Modul `itertools` u materijalu predmeta

`itertools` je obrađen u predavanju „Python II” (PY2), na
[str. 51–56](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=51). Van te celine koristi se još samo
na [str. 61](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=61) (`islice` u lenjom Fibonačiju).
Predavanje „Python” i tekst Lab vežbe 1 ga ne pominju.

Na slajdu 51 import je `from itertools import *`. Može i `from itertools import pairwise, starmap`
(dozvoljeni načini importa su u `CLAUDE.md`, `[I1]`).

Predavanje deli funkcije u tri grupe. Ukupno ih ima **19**, i to su jedine funkcije iz `itertools`
koje se pominju u materijalu.

## Važi za sve funkcije

- Svaka funkcija vraća **iterator** (lenj), a ne listu. Zato primeri na slajdovima stavljaju `list(...)`
  oko poziva. Kad zadatak traži listu, i rešenje vraća `list(...)`.
- Iterator se može proći samo jednom.

## 1. Beskonačni iteratori

| Funkcija | Potpis sa slajda | Str. | Šta radi | Primer iz PDF-a |
|---|---|---|---|---|
| `count` | `count(start=0, step=1)` | [51](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=51) | brojevi od `start` sa korakom `step`, bez kraja | `count(10, 3)` → 10, 13, 16, 19, … |
| `cycle` | `cycle(iterable)` | [52](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=52) | ponavlja elemente kolekcije u krug | `cycle([1, 2, 3])` → 1, 2, 3, 1, 2, 3, … |
| `repeat` | `repeat(object[, times])` | [52](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=52) | isti objekat `times` puta; bez `times` beskonačno | `list(repeat([1, 2], 10))` → `[1, 2]` deset puta |

Napomene:
- Slajdovi pišu `list(count(10, 3))` i `list(cycle([1, 2, 3]))`, ali `list` nad beskonačnim
  iteratorom se nikad ne završava. Konačan deo se uzima sa `islice` ili `takewhile`, kao na str. 55
  i 61: `list(islice(count(10, 3), 4))` → `[10, 13, 16, 19]`.
- Slajd 52 prikazuje rezultat `cycle` kao `[1, 2, 3], [1, 2, 3] ...`. U stvarnosti su to pojedinačni
  elementi `1, 2, 3, 1, 2, 3, ...`, a ne liste.

## 2. Iteratori koji se prekidaju kada se prva kolekcija završi

| Funkcija | Potpis sa slajda | Str. | Šta radi | Primer iz PDF-a |
|---|---|---|---|---|
| `accumulate` | `accumulate(iterable[, func, initial=None])` | [53](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=53) | međurezultati: zbirovi, ili primena `func` na prethodni rezultat i sledeći element | `accumulate(range(1, 11), lambda x, y: x * y, initial=1)` → `[1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800]` |
| `chain` | `chain(*iterables)` | [53](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=53) | nadovezuje kolekcije jednu na drugu | `chain("ABC", "DEF")` → `['A', 'B', 'C', 'D', 'E', 'F']` |
| `compress` | `compress(data, selectors)` | [53](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=53) | zadržava elemente iz `data` čiji je selektor istinit | `compress("ABCDEF", [1, 1, 0, 1, 0, 1])` → `['A', 'B', 'D', 'F']` |
| `dropwhile` | `dropwhile(predicate, iterable)` | [53](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=53) | preskače elemente dok predikat važi, a posle vraća sve ostale | `dropwhile(lambda x: x < 5, [1, 3, 5, 1, 12, 4, 15])` → `[5, 1, 12, 4, 15]` |
| `filterfalse` | `filterfalse(predicate, iterable)` | [54](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=54) | suprotno od `filter`: elementi za koje predikat **ne** važi | `filterfalse(lambda x: x < 5, [1, 3, 5, 1, 12, 4, 15])` → `[5, 12, 15]` |
| `groupby` | `groupby(iterable, key=None)` | [54](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=54) | grupiše **uzastopne** jednake elemente u parove (ključ, grupa) | `groupby('AAAABBBCCDAABBB')`, sa dužinom grupe: `('A', 4) ('B', 3) ('C', 2) ('D', 1) ('A', 2) ('B', 3)` |
| `islice` | `islice(iterable, stop)`, `islice(iterable, start, stop[, step])` | [54](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=54) | isečak kao `[start:stop:step]`, ali radi i nad iteratorima | `islice("ABCDEF", 1, 4, 2)` → `['B', 'D']` |
| `pairwise` | `pairwise(iterable)` | [54](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=54) | parovi susednih elemenata | `pairwise("ABCD")` → `[('A', 'B'), ('B', 'C'), ('C', 'D')]` |
| `starmap` | `starmap(function, iterable)` | [55](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=55) | kao `map`, ali svaki tuple raspakuje u argumente funkcije | `starmap(lambda x, y: x ** y, [(2, 5), (2, 3)])` → `[32, 8]` |
| `takewhile` | `takewhile(predicate, iterable)` | [55](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=55) | uzima elemente dok predikat važi, pa staje | `takewhile(lambda x: x < 20, count(10, 3))` → `[10, 13, 16, 19]` |
| `tee` | `tee(iterable, n=2)` | [55](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=55) | `n` nezavisnih iteratora nad istom kolekcijom | `tee(range(1, 10), 2)` → dva puta `[1, 2, 3, 4, 5, 6, 7, 8, 9]` |
| `zip_longest` | `zip_longest(*iterables, fillvalue=None)` | [55](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=55) | kao `zip`, ali ide do kraja najduže kolekcije i dopunjuje sa `fillvalue` | `zip_longest('ABCD', 'xy', fillvalue='-')` → `[('A', 'x'), ('B', 'y'), ('C', '-'), ('D', '-')]` |

Napomene:
- `pairwise` postoji tek od Pythona 3.10. Zbog toga i zbog `match`/`case` je u `CLAUDE.md` zahtev
  za verziju ≥ 3.10 (`[V1]`).
- `groupby` spaja samo elemente koji stoje jedan do drugog. Zato se u primeru `'A'` i `'B'` javljaju
  po dva puta. Primer na slajdu koristi `for` sa `print`, a u rešenju se isto dobija comprehension-om:
  `[(k, len(list(g))) for k, g in groupby(s)]`.
- `dropwhile` i `takewhile` gledaju samo početak kolekcije. Kad predikat prvi put ne važi, više se ne
  proverava. U tome se razlikuju od `filter`/`filterfalse`, koji proveravaju svaki element.

## 3. Kombinatorički iteratori

| Funkcija | Potpis sa slajda | Str. | Šta radi | Primer iz PDF-a |
|---|---|---|---|---|
| `product` | `product(*iterables, repeat=1)` | [56](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=56) | Dekartov proizvod kolekcija | `product("AB", "AB")` → `[('A', 'A'), ('A', 'B'), ('B', 'A'), ('B', 'B')]` |
| `permutations` | `permutations(iterable, r=None)` | [56](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=56) | permutacije dužine `r`; bez `r` dužine cele kolekcije | `permutations("ABC", 2)` → `[('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]` |
| `combinations` | `combinations(iterable, r)` | [56](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=56) | kombinacije dužine `r`, bez ponavljanja (redosled nije bitan) | `combinations("ABCD", 2)` → `[('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'D'), ('C', 'D')]` |
| `combinations_with_replacement` | `combinations_with_replacement(iterable, r)` | [56](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=56) | kombinacije dužine `r` sa ponavljanjem | `combinations_with_replacement('ABC', 2)` → `[('A', 'A'), ('A', 'B'), ('A', 'C'), ('B', 'B'), ('B', 'C'), ('C', 'C')]` |

## Upotreba van str. 51–56

- [Str. 61](../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf#page=61), lenji Fibonači:
  `list(islice(fibonacci_numbers(), 0, 10))` → `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`.
  `fibonacci_numbers()` je beskonačan generator, pa `islice` uzima samo prvih 10 brojeva.

## Gde se koriste u rešenjima

- [Zadatak 4](../labs/lab1/zadatak04_zbir.py) (`zbir`): `pairwise(lista)` za parove susednih
  elemenata.
- [Zadatak 8](../labs/lab1/zadatak08_izmeni.py) (`izmeni`): `accumulate(lista)`.
- Ostali zadaci lab vežbe 1 ne koriste `itertools`.

## Kako je lista dobijena

Iz svih PDF-ova u `docs/refs/` je izvučen tekst (`pdftotext`), pa su u njemu tražena
reč `itertools` i imena funkcija.

- Lab 1: nijedna.
- Predavanje „Python” (`docs/refs/vezbe/python`): nijedna.
- Predavanje „Python II”: str. 51–56 (sve funkcije iz tabela) i str. 61 (`islice`).

Svi primeri iz tabela su pokrenuti i daju rezultate navedene u tabelama. Beskonačni iteratori su
pokrenuti preko `islice`.
