# Funkcionalni stil

Predmet uči funkcionalni stil (PY2 str. 2–9). Pravila važe za **sav** kod, a ne samo za lab 1.

## Funkcija je čista `[F2]`

- Ulaz je **samo** kroz argumente, a izlaz **samo** kroz `return` (PY2 str. 8 i 10).
- Funkcija ne menja ništa van svog tela: ni argumente, ni promenljive modula, ni ekran (`print`).

## Argumenti se ne menjaju `[F2]`

Argument (lista, rečnik, skup, graf, stanje) se **nikad** ne menja. Kad je potrebna izmenjena
verzija, pravi se nova vrednost.

| Ne piše se (menja argument) | Piše se (pravi novo) | Izvor ili primer |
|---|---|---|
| `lista.sort()` | `sorted(lista)` | PY2 str. 26–27 `[F4]` |
| `lista.reverse()` nad argumentom | `list(reversed(lista))` | PY1 str. 20, AT1 str. 25 |
| `path.append(dest)` nad putem iz reda | `path + [dest]` | lab 3, zadaci 1, 6, 9, 10 |
| `zabranjeni.add(x)` nad argumentom | `zabranjeni \| {x}`, a argument je `frozenset` | lab 3, zadaci 2, 16, 19 |
| `stanje[i][j] = igrac` | comprehension koji vraća novo stanje | `igraj`, AT3 str. 123 |
| `del recnik[k]` | `{k: v for k, v in recnik.items() if ...}` | PY2 str. 58 |

- **Lokalna** struktura napravljena u funkciji sme da se menja: `visited.add(dest)`,
  `path.append(prev)`, `path.reverse()`. Promena se ne vidi spolja, pa funkcija ostaje čista.
  Tako radi i kod sa vežbi (AT1 str. 9–11).
- Dodela `nova = lista` ne pravi kopiju, nego drugo ime za istu listu (PY1 str. 20). Kad lokalna
  struktura polazi od argumenta, prvo se napravi kopija: `list(lista)` ili `lista.copy()`
  (PY1 str. 20), odnosno `recnik.copy()` (PY1 str. 25).

```python
# Ne: dodaje dest u put koji dele svi sledbenici istog čvora
path.append(dest)
queue_paths.put(path)

# Da: svaki sledbenik dobija svoj, nov put
queue_paths.put(path + [dest])
```

## Nema globalnih promenljivih `[F1]`

- Funkcija ne čita promenljivu definisanu van nje. Sve što joj treba (graf, tabla, ciljno stanje,
  veličina table) dobija kao argument (PY2 str. 2).
- Ne piše se `global` ni `nonlocal`.
- Konstanta problema se prosleđuje argumentom. Sme da ima podrazumevanu vrednost:
  `def zabe(prva, druga, ciljni, broj_lokvanja=8)` (lab 4, zadatak 8).
- Poziv druge funkcije iz istog fajla (`nova_stanja`, `cilj`, `h_function`) nije globalna
  promenljiva i dozvoljen je.
- Jedini izuzetak su oznake igrača `X` i `O` iz iks-oksa: na vežbama su konstante modula koje
  se nikad ne menjaju (AT3 str. 5 i 123). Podaci problema (tabla, veličina, cilj) i dalje idu
  kroz argumente.
- U projektu su prihvaćene i konstante modula `NEUTRALNO`, `P1`, `P2`, `PALETA`,
  `VELICINA_TABLE` i `RAZMAK` ([odstupanja u projektu](README.md#odstupanja-u-projektu)).
- Genetski algoritam (lab 6) zove `random.seed(seed)` i funkcije modula `random`, kao kod sa
  slajdova (GA str. 14–20). Generator slučajnih brojeva je jedino stanje van funkcije koje se
  menja, a `seed` je argument, pa ista vrednost uvek daje isti rezultat (odluka,
  [genetski.md](genetski.md#šta-se-menja-u-rešenjima)). Parametri sa slajda (`N`,
  `VEROVATNOCA_MUTACIJE`, `BROJ_ELITNIH`) se i dalje prosleđuju argumentima.

## Nema ulaza i izlaza `[F3]`

- `print` u funkciji je posledica koja kvari čistu funkciju (PY2 str. 9). Gde sme `print`, piše u
  [opste.md](opste.md#ispis-i-unos-f3).

## `sorted` umesto `sort` `[F4]`

- `sorted(kolekcija, key=..., reverse=...)` vraća novu listu, a kolekciju ne menja. `lista.sort()`
  menja listu (PY2 str. 26–27). Zato se **uvek** piše `sorted`, i nad lokalnom listom.

## Rekurzija `[F5]`

- Python nema optimizaciju repne rekurzije (PY2 str. 5). Podrazumevana granica je oko 1000
  ugnježdenih poziva.
- **Obilazak grafa i prostora stanja je iterativan**, sa redom iz modula `queue`, kao na
  vežbama (AT1, AT2). Ne piše se rekurzivni DFS.
- Rekurzija je dozvoljena kad je dubina mala i poznata:
  - Min-Max i α-β, jer dubinu ograničava argument `dubina` (AT3 str. 11 i 126–128);
  - ugnježdena lista u lab 1, jer je dubina rekurzije jednaka dubini ugnježdavanja
    (lab 1, zadatak 10).
- Kad rekurzija može da bude duboka, koristi se `@tail_recursive` i `f.tail_call(...)`
  (PY2 str. 40–41, `[I2]`).

## Primeri sa vežbi

Kod sa slajdova PY2 koji se pokreće, u `examples/vezbe/py2/`:
[monad](../../examples/vezbe/py2/primer02_monad.py) (čista funkcija i posledica, `[F2]` `[F3]`),
[memoizacija](../../examples/vezbe/py2/primer03_memoizacija.py) (`memo={}` menja stanje van
funkcije), [faktorijel](../../examples/vezbe/py2/primer01_faktorijel.py) (granica rekurzije,
`[F5]`), [`@cache`](../../examples/vezbe/py2/primer08_cache.py) i
[`@tail_recursive`](../../examples/vezbe/py2/primer10_tail_recursive.py). Spisak svih primera:
[pregled_resenja.md](../pregled_resenja.md).
