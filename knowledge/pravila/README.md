# Pravila pisanja koda

Pravila u ovom folderu **moraju** da se poštuju u svakom fajlu u `labs/` i `examples/`, bez izuzetka. Za
kod projekta (`projekat/`) važe ista pravila, osim odstupanja koja je Luka lično prihvatio:
[Odstupanja u projektu](#odstupanja-u-projektu).

Svako pravilo ima izvor: stranu u materijalu predmeta ili oznaku iz `CLAUDE.md` (npr. `[F2]`).
Kad materijal ćuti ili sam sebi protivreči, pravilo je **odluka** repozitorijuma i uz njega piše
zašto je tako odlučeno. Ovde su samo pravila za koja smo sigurni. Šta je slobodno piše na kraju
ovog fajla.

## Osnovno pravilo

Kod se piše kao na računskim vežbama:

1. deo algoritma koji postoji na vežbama piše se **istim imenima i istim naredbama**;
2. izmene i nove funkcije pišu se u istom stilu, sa istim strukturama podataka i idiomima;
3. Python prečica koja na vežbama ne postoji ne koristi se tamo gde vežbe imaju svoj idiom.

Kad se pravilo iz ovog foldera i kod sa vežbi razlikuju, važi pravilo. Takvih mesta je malo i uz
svako piše razlog (npr. `==` umesto `is`, `set()` umesto `set(start)`).

## Fajlovi

| Fajl | Šta pokriva |
|---|---|
| [opste.md](opste.md) | oblik fajla rešenja, importi, komentari, anotacije, klase, ispis |
| [funkcionalni_stil.md](funkcionalni_stil.md) | čiste funkcije, argumenti se ne menjaju, globalne promenljive, rekurzija |
| [zamene.md](zamene.md) | **šta se piše umesto čega**, sve zamene na jednom mestu |
| [imena.md](imena.md) | imena funkcija i promenljivih |
| [lab1.md](lab1.md) | lab 1: jedna funkcija, `map`/`filter`/`reduce`, comprehension |
| [pretraga/kostur.md](pretraga/kostur.md) | kostur `breadth_first_search` i šta je isto u sva četiri algoritma iz AT1 |
| [pretraga/varijante.md](pretraga/varijante.md) | dubina, planinarenje, prvo-najbolji: šta se razlikuje od širine |
| [pretraga/a_star.md](pretraga/a_star.md) | A* nad grafom i nad prostorom stanja |
| [pretraga/izmene.md](pretraga/izmene.md) | kako se kostur menja (lab 3): ceo graf, putevi u redu, novi rečnici |
| [pretraga/prostor_stanja.md](pretraga/prostor_stanja.md) | lab 4: `nova_stanja`, `cilj`, `h_function`, oblik stanja |
| [pretraga/min_max.md](pretraga/min_max.md) | Min-Max i α-β odsecanje (projekat, faza III) |
| [pretraga/csp.md](pretraga/csp.md) | lab 5: backtracking kao izmena dubine, forward checking, MRV, Degree, LCV |
| [genetski.md](genetski.md) | lab 6: genetski algoritam sa slajdova, operatori, kodiranja, ispis i 10 pokretanja |
| [neuronske_mreze.md](neuronske_mreze.md) | lab 7: neuronske mreže u PyTorch-u, predobrada, obučavanje, dozvoljene klase |

Srodno: [dunder.md](../dunder.md) (dozvoljena `__imena__`), [itertools.md](../itertools.md)
(funkcije iz `itertools`), [reference.md](../reference.md) (oznake `[F2]`, `[L3]` i strane).

Kod sa vežbi koji se pokreće (PY1, PY2, AT1–AT3, GA, i primeri sa slajdova CSP, GA i EVO) je u
`examples/`, a spisak sa linkovima ka ovim pravilima je u
[pregled_resenja.md](../pregled_resenja.md).

## Oznake izvora

Strana je redni broj strane u PDF fajlu.

| Oznaka | PDF |
|---|---|
| AT1 | [Algoritmi traženja u Python-u (I deo)](../../docs/refs/vezbe/Algoritmi%20trazenja%20u%20Python-u%20(I%20deo).pdf): širina, dubina, planinarenje, prvo-najbolji |
| AT2 | [Algoritmi traženja u Python-u (II deo)](../../docs/refs/vezbe/VI%20-%204%20-%20Algoritmi%20trazenja%20u%20Python-u%20(II%20deo).pdf): A*, problem konja |
| AT3 | [Algoritmi traženja u Python-u (III deo)](../../docs/refs/vezbe/VI%20-%205%20-%20Algoritmi%20trazenja%20u%20Python-u%20(III%20deo).pdf): Min-Max, α-β, iks-oks |
| CSP | [CSP](../../docs/refs/vezbe/VI%20-%206%20-%20CSP.pdf): bojenje grafa i 4 kraljice, forward checking, MRV, Degree, LCV |
| PZO | [Problem zadovoljenja ograničenja](../../docs/refs/predavanja/CSP.pdf): predavanje o CSP |
| GA | [Genetski algoritmi – primeri](../../docs/refs/vezbe/VI%20-%207%20-%20Genetski%20algoritmi%20-%202026.pdf): koraci GA, ranac (sa kodom), putujući trgovac |
| EVO | [Evolucioni pristupi: genetski algoritmi](../../docs/refs/predavanja/Genetski%20algoritmi.pdf): predavanje o GA, kodiranja i operatori |
| NM | [Neuronske mreže – primeri](../../docs/refs/vezbe/VI%20Neuronske%20mreze%202026.pdf): PyTorch, regresija (primer 1) i klasifikacija (primer 2) |
| PY1 | [Python](../../docs/refs/vezbe/python): osnove jezika |
| PY2 | [Python II](../../docs/refs/vezbe/VI%20-%202%20-%20Python%20II.pdf): funkcionalno programiranje |
| LAB1, LAB3, LAB4, LAB5, LAB6, LAB7 | tekstovi lab vežbi u [docs/refs/lab/](../../docs/refs/lab/) |

## Odstupanja u projektu

U `projekat/` važe sva pravila iz ovog foldera, osim odstupanja iz tabele. Odstupanje važi tek
kad ga Luka lično prihvati. Dok to ne uradi, novo odstupanje se ne uvodi u kod, a kad ga prihvati,
upisuje se ovde.

| Prihvaćeno odstupanje | Pravilo od kog se odstupa |
|---|---|
| Docstring u funkciji, odmah ispod reda `def` | nema docstring-a ([opste.md](opste.md#funkcije)) |
| Klasa `IgraGUI` za tkinter GUI, sa `__init__` i metodama | ne pišu se klase i ne definišu se specijalne metode ([opste.md](opste.md#klase-i-dunder-imena)) |
| Konstante modula: `NEUTRALNO`, `P1`, `P2`, `PALETA`, `VELICINA_TABLE`, `RAZMAK` | konstanta se prosleđuje argumentom `[F1]` ([funkcionalni_stil.md](funkcionalni_stil.md#nema-globalnih-promenljivih-f1)) |
| Biblioteke `tkinter` i `random` | materijal ne pominje biblioteke van liste u `CLAUDE.md` („Biblioteke i alati”) |
| Biblioteka `json` i rad sa datotekom u `cuvanje.py` (`sacuvaj_stanje`, `ucitaj_stanje`), jer PDF projekta traži JSON (str. 25) | isto, i nema ulaza i izlaza u funkciji `[F3]` ([funkcionalni_stil.md](funkcionalni_stil.md#nema-ulaza-i-izlaza-f3)) |
| Biblioteke `os` i `tempfile`, samo u testovima (`test_*.py`) | materijal ne pominje biblioteke van liste u `CLAUDE.md` („Biblioteke i alati”) |

- Konstanta modula se posle dodele ne menja. Promenljive modula, `global` i `nonlocal` i dalje
  nisu dozvoljene.
- Svaka druga klasa ili biblioteka traži novu potvrdu.

## Šta je slobodno

Ovo materijal piše na oba načina, pa nije pravilo. Bira se jedno i drži se u celom fajlu.

- Navodnici: `'A'` ili `"A"`.
- Prazna lista ili rečnik u **novoj pomoćnoj** funkciji: `[]` i `{}` ili `list()` i `dict()`
  (AT2 piše `[]`, AT1 piše `list()`). U kodu izvedenom iz kostura važi oblik kostura
  ([pretraga/kostur.md](pretraga/kostur.md)).
- Provera ispravnosti: jedan logički izraz (`validno`, AT3 str. 122) ili `if` sa
  `return False` i `return True` (`valid_move`, AT2 str. 34).
- Lista iz generatora: `[x for x in ...]` ili `list(x for x in ...)` (AT2 str. 34).
- `lambda x, y: x + y` ili `operator.add` (PY2 str. 45 i 50).
- Susedni parovi: `zip(lista, lista[1:])` ili `pairwise(lista)` (PY2 str. 28 i 54).
- Ispis u `main` bloku: f-string ili `.format` (AT3 str. 130–131).
- Ime pomoćne varijante u lab 1: PY2 koristi `camelCase` (`factorialRR`, `kvadratPP`), AT1–AT3
  `snake_case`.

## Kako je dobijeno

Iz AT1, AT2, AT3, PY1 i PY2 izvučen je tekst (`pdftotext -layout`) i pročitane su sve strane sa
kodom. Za svaku funkciju i metodu zabeleženo je na kojim stranama se javlja. Pravilo je zapisano
kad materijal piše jednu stvar dosledno, kad tekst vežbe nešto traži ili zabranjuje, ili kad je
repozitorijum doneo odluku (tada piše „odluka”). Kod iz [pretraga/kostur.md](pretraga/kostur.md),
[pretraga/a_star.md](pretraga/a_star.md) i [pretraga/min_max.md](pretraga/min_max.md) je pokrenut
nad primerima sa slajdova i daje iste rezultate.
