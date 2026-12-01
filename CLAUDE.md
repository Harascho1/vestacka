# Veštačka inteligencija – Python lab vežbe

Sažetak pravila iz materijala predmeta. Za svaku stavku, oznaka u zagradi (npr. `[F2]`)
vodi na PDF i stranu u [knowledge/REFERENCE.md](knowledge/REFERENCE.md).

## Organizacija rešenja
- Tekstovi lab vežbi: `docs/lab/`. Predavanja (reference): `docs/refs/`.
- U `docs/` su samo PDF-ovi i prezentacije. Beleške i sažeci (`.md`) idu u `knowledge/`
  (`REFERENCE.md`, `pravila/`, `pregled_resenja.md`, `ideje_lab3_lab4.md`,
  `pitanja_lab3_lab4.md`, `dunder.md`, `itertools.md`).
- Šta koje rešenje radi: [knowledge/pregled_resenja.md](knowledge/pregled_resenja.md).
- Rešenja: `examples/labN/zadatakNN_imefunkcije.py`, jedan zadatak po fajlu.
- Svaki fajl sadrži funkciju i blok `if __name__ == "__main__":` koji poziva primer iz PDF-a
  i u komentaru navodi očekivani rezultat.

## Pravila pisanja koda
Sav kod **mora** da poštuje pravila iz [knowledge/pravila/](knowledge/pravila/README.md). Tamo je
za svako pravilo šta se piše, šta se ne piše, primer i strana u materijalu. Pre pisanja ili
menjanja rešenja pročitati fajl za tu oblast. Ukratko:

- Kod se **uvek** piše kao na računskim vežbama: ista imena, strukture i idiomi. Gde vežbe imaju
  svoj idiom, piše se on, a ne Python prečica: `path.reverse()`, a ne `path[::-1]`;
  `queue.LifoQueue`, a ne lista kao stek; `visited = set()` pa `add`, a ne `{start}`.
  Sve zamene: [zamene.md](knowledge/pravila/zamene.md).
- Imena iz koda sa vežbi se ne menjaju (`node`, `dest`, `visited`, `prev_nodes`, `found_dest`).
  Nova imena su srpska, `snake_case`, bez dijakritika: [imena.md](knowledge/pravila/imena.md).
- Lab 1: svaki zadatak se rešava u okviru **jedne funkcije**, sa imenom datim u tekstu zadatka. `[L1]`
  Lab 3 i 4 dozvoljavaju pomoćne funkcije (vidi „Algoritmi traženja”).
  Detalji: [lab1.md](knowledge/pravila/lab1.md).
- Predmet uči funkcionalni stil ([funkcionalni_stil.md](knowledge/pravila/funkcionalni_stil.md)):
  - nema globalnih promenljivih `[F1]`
  - čiste funkcije: ulaz samo kroz argumente, izlaz samo kroz `return`, argumenti se ne menjaju `[F2]`
  - nema `print`/I-O unutar funkcije, to je sporedni efekat `[F3]`
  - `sorted(...)` umesto `lista.sort()`, jer ne menja prosleđenu kolekciju `[F4]`
  - Python nema optimizaciju repne rekurzije, pa se obilazak grafa piše iterativno `[F5]`
- Čvorovi i stanja se porede sa `==`, a `is` samo sa `None` (odluka, AT1 piše `is`).
- Fajl: zaglavlje, importi, funkcije, `main` blok. U funkcijama nema docstring-a, anotacija
  tipova ni klasa: [opste.md](knowledge/pravila/opste.md).
- Dunder imena (`__ime__`): koriste se samo ona iz [knowledge/dunder.md](knowledge/dunder.md).
- Importi: `import m`, `from m import f`, `from m import *`, `from m import f as g`.
  Relativni importi (`from . import ...`) se **ne koriste**. `[I1]`
- Verzija Pythona: **≥ 3.10** (`match`/`case`, `itertools.pairwise`). `[V1]`

## Algoritmi traženja (lab 3 i 4)
- Rešenje je izmena algoritma sa računskih vežbi: `breadth_first_search`, `depth_first_search`,
  `hill_climbing_search`, `best_first_search` `[A1]`, `a_star` `[A2]`. Dozvoljeno je dodati
  argumente, promeniti povratnu vrednost, izmeniti deo koda i dodati funkcije. `[L3]`
- Formati grafa: `{čvor: [sledbenici]}`, sa heuristikom `{čvor: (h, [sledbenici])}` `[A1]`, za A*
  `{čvor: (h, [(sledbenik, cena)])}` `[A2]`.
- Lab 3: svaki zadatak jednim obilaskom grafa, osim ako tekst ne kaže drugačije. U stablu
  traženja se čvor ne ponavlja **unutar puta**, ali može u različitim granama. `[L3]` `[S1]`
- Lab 4: graf stanja se ne pravi unapred. Sledeće stanje daje operator promene stanja, cilj
  proverava posebna funkcija, a ne koriste se formalna pravila koja direktno daju rešenje. `[L4]`
- Kod svakog algoritma, red po red, i pravila za izmene: [knowledge/pravila/pretraga/](knowledge/pravila/pretraga/)
  (`kostur.md`, `varijante.md`, `a_star.md`, `izmene.md`, `prostor_stanja.md`, `min_max.md`).

## Biblioteke i alati koje predmet obrađuje
- Ugrađeno: `lambda` `[T1]`, `min`/`max` (sa `key`, `default`), `sorted`, `zip` `[T2]`,
  generatori (`yield`, `iter`, `next`) `[T3]`, `map`, `filter` `[T4]`,
  list/set/dict comprehensions `[T8]`.
- Standardna biblioteka: `functools` (`reduce`, `cache`, `lru_cache`, `partial`) `[T5]`,
  `operator` `[T6]`, `itertools` (`count`, `cycle`, `repeat`, `accumulate`, `chain`, `compress`,
  `dropwhile`, `filterfalse`, `groupby`, `islice`, `pairwise`, `starmap`, `takewhile`, `tee`,
  `zip_longest`, `product`, `permutations`, `combinations`, `combinations_with_replacement`) `[T7]`,
  `re` `[T9]`, `queue` (`Queue`, `LifoQueue`, `PriorityQueue`) `[A1]`.
- Spoljna biblioteka (pip): jedino `tail-recursive` (`@tail_recursive`, `.tail_call`). `[I2]`
- Nijedan materijal ne zabranjuje druge biblioteke izričito, ali ne pominje ni jednu van ove liste
  (nema numpy, pandas i sl.).

## Projekat I (2026) – Borba za teritoriju
- Uputstvo (ciljevi, rokovi, pravila igre, zadaci po fazama):
  [projekat/UPUTSTVO.md](projekat/UPUTSTVO.md). Ono prenosi sadržaj slike sa sajta `[ROK]` i
  PDF-a projekta `[PRJ]`, pa se oni ne moraju ponovo čitati.
- Rokovi: faza I (formulacija problema i interfejs) **3.12.2026.**, faza II (operator promene
  stanja) **14.12.2026.**, faza III (Min-Max sa alfa-beta odsecanjem i heuristika) **04.01.2027.**
- Rezultat svake faze: dokument sa obrazloženjem rešenja i datoteke sa kodom.
