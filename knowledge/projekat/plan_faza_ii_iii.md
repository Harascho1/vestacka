# Borba za teritoriju – plan implementacije faza II i III

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Cilj:** dovršiti igru prema PDF-u projekta: operator promene stanja, partija čovek–čovek,
čuvanje i učitavanje (faza II), Min-Max sa alfa-beta odsecanjem, heuristika i partija
čovek–računar (faza III).

**Arhitektura:** logika igre prelazi iz `borba_za_teritoriju.py` u `igra.py` (čiste funkcije nad
stanjem). `cuvanje.py` (JSON) i `minimax.py` (algoritam i procena) koriste samo `igra.py`, a
`borba_za_teritoriju.py` ostaje samo GUI. Tako nema kružnih importa (GUI uvozi `minimax`, a
`minimax` uvozi logiku).

**Tehnologije:** Python ≥ 3.10, samo standardna biblioteka (`random`, `tkinter`, `json`, `re`,
`math`). Testovi su obične funkcije sa `assert`, bez pytest-a.

**Specifikacija:** [uputstvo.md](uputstvo.md) (faze II i III) i
[PDF projekta](../../docs/refs/projekat/VI%20Projekat%202026%20-%20Borba%20za%20teritoriju.pdf), str. 22–27.
Min-Max je izmena koda sa računskih vežbi:
[AT3](../../docs/refs/vezbe/VI%20-%205%20-%20Algoritmi%20trazenja%20u%20Python-u%20(III%20deo).pdf), str. 127–129.

**Kada početi:** zadatak 1 tek posle predaje faze I (3.12.2026.), jer ODT izveštaj faze I opisuje
`borba_za_teritoriju.py` u sadašnjem obliku.

## Globalna ograničenja

- N = 2 do 30, K = 2 do 15 (str. 8).
- Susedno polje je samo gore, dole, levo ili desno, ne dijagonalno (str. 8).
- Polje je `[boja, vlasnik]`, vlasnik `0` = neutralno, `1` = P1, `2` = P2 (str. 25).
- Ključevi JSON fajla su tačno `"palette"`, `"board"`, `"current_player"` (str. 25).
- Funkcije logike ne menjaju prosleđeno stanje, već vraćaju novo (CLAUDE.md, F2).
- Samo apsolutni importi (`from igra import ...`), bez relativnih (CLAUDE.md, I1).
- Svaka faza se predaje kao dokument sa obrazloženjem i fajlovi sa kodom (str. 6).
- Za preuzet kod navesti referencu (str. 5). Za Min-Max je to AT3, str. 127–129.

## Na šta paziti pri pregledu

1. **Preuzimanje se proverava pre poteza.** Ako P1 izabere boju c, region mu poraste i tek tada
   dodirne P2 koji je takođe boje c, P2 se **ne** preuzima u tom potezu. Tek P2 sledećim potezom
   može da preuzme P1 (primer sa str. 19). Test: `test_bez_preuzimanja_ako_se_nisu_dodirivali`
   (zadatak 2).
2. **`odigraj_potez` ne sme da menja ulaz.** `sledeca_stanja` pravi sva naredna stanja iz istog
   stanja, pa bi izmena ulaza pokvarila sve naslednike posle prvog. Test:
   `test_potez_ne_menja_ulaz` (zadatak 2).
3. **JSON pretvara ključeve palete u stringove** (`0` → `"0"`). Učitano stanje mora imati `int`
   ključeve, inače GUI pada na `stanje["palette"][boja]` sa `KeyError`. Test:
   `test_cuvanje_i_ucitavanje` (zadatak 3).
4. **Pokvaren fajl** (nedostaje ključ, tabla nije kvadrat, boja van palete, vlasnik 3, region u
   dve boje, nije JSON) daje `ValueError` sa porukom, a ne pad programa. Test:
   `test_neispravni_podaci` (zadatak 3).
5. **Računar mora da vrati dozvoljenu boju i kad svaki potez gubi.** Sa početnim
   alfa = `(None, -POBEDA)` funkcija `max` zadržava `(None, -POBEDA)` i vraća `None`. Ovo je
   provereno na prototipu. Zato početne vrednosti moraju biti `(None, -math.inf)` i
   `(None, math.inf)`. Test: `test_svi_potezi_gube` (zadatak 7).

## Struktura fajlova (`projekat/`)

| Fajl | Odgovornost |
|---|---|
| `igra.py` | stanje, potezi, kraj igre, operator promene stanja, naredna stanja |
| `cuvanje.py` | čuvanje i učitavanje stanja (JSON) sa proverom ispravnosti |
| `minimax.py` | procena stanja i Min-Max sa alfa-beta odsecanjem |
| `borba_za_teritoriju.py` | samo GUI i `main()` |
| `test_igra.py`, `test_cuvanje.py`, `test_minimax.py` | testovi, pokretanje: `python test_igra.py` |

Svaki test fajl se završava ovim blokom:

```python
if __name__ == "__main__":
    for ime, test in list(globals().items()):
        if ime.startswith("test_"):
            test()
    print("Svi testovi prolaze.")
```

---

# Faza II – operator promene stanja (rok 14.12.2026.)

### Zadatak 1: Izdvajanje logike u `igra.py`

**Fajlovi:**
- Napraviti: `projekat/igra.py`, `projekat/test_igra.py`
- Izmeniti: `projekat/borba_za_teritoriju.py` (premestiti linije 9–16 i 21–104, tj. konstante i sve
  funkcije pre `class IgraGUI`)

**Interfejsi:**
- Daje: `NEUTRALNO, P1, P2, PALETA`, `ucitaj_paletu(k)`, `napravi_pocetno_stanje(n, k, prvi_igrac)`,
  `u_granicama(n, poz)`, `susedi(n, poz)`, `region(stanje, igrac) -> list[tuple[int, int]]`,
  `boja_regiona(stanje, igrac)`, `velicina_regiona(stanje, igrac)`, `protivnik(igrac)`,
  `dozvoljeni_potezi(stanje, igrac) -> list[int]` (sortirano),
  `kraj_igre(stanje) -> tuple[bool, int | None]`, `validan_potez(stanje, igrac, boja) -> bool`.
  Potpisi ostaju isti kao sada.

- [x] **Korak 1: Napisati testove postojećeg ponašanja u `test_igra.py`**

```python
from igra import (P1, P2, ucitaj_paletu, napravi_pocetno_stanje, velicina_regiona,
                  dozvoljeni_potezi, validan_potez, kraj_igre)

def tabla(boje, vlasnici):
    """tabla("012 312", "100 002") -> [[[0, 1], [1, 0], [2, 0]], [[3, 0], [1, 0], [2, 2]]]"""
    return [[[int(b), int(v)] for b, v in zip(rb, rv)]
            for rb, rv in zip(boje.split(), vlasnici.split())]

def stanje(t, igrac=P1, k=4):
    return {"palette": ucitaj_paletu(k), "board": t, "current_player": igrac}

def test_pocetno_stanje():
    s = napravi_pocetno_stanje(5, 4, P2)
    assert len(s["board"]) == 5 and all(len(red) == 5 for red in s["board"])
    assert s["board"][0][0][1] == P1 and s["board"][4][4][1] == P2
    assert velicina_regiona(s, P1) == velicina_regiona(s, P2) == 1
    assert s["current_player"] == P2 and len(s["palette"]) == 4

def test_pocetno_stanje_granice():
    for n, k in ((1, 4), (31, 4), (5, 1), (5, 16)):
        try:
            napravi_pocetno_stanje(n, k, P1)
            assert False, (n, k)
        except ValueError:
            pass

def test_dozvoljeni_bez_dodira():
    s = stanje(tabla("012 312 230", "100 000 002"))
    assert dozvoljeni_potezi(s, P1) == [1, 3]
    assert dozvoljeni_potezi(s, P2) == [2, 3]

def test_dozvoljeni_uz_dodir():
    s = stanje(tabla("002 311 231", "110 022 002"))
    assert dozvoljeni_potezi(s, P1) == [1, 2, 3]
    assert not validan_potez(s, P1, 0)

def test_kraj_igre():
    assert kraj_igre(stanje(tabla("00 00", "11 11"), P2)) == (True, P1)
    assert kraj_igre(stanje(tabla("00 00", "11 22"))) == (False, None)
```

- [x] **Korak 2: Pokrenuti `python test_igra.py`.** Očekivano: `ModuleNotFoundError: No module named 'igra'`.
- [x] **Korak 3: Premestiti konstante i funkcije u `igra.py`.** U `borba_za_teritoriju.py` ostaviti
      `VELICINA_TABLE`, `RAZMAK`, `IgraGUI` i `main`, i dodati
      `from igra import NEUTRALNO, P1, P2, napravi_pocetno_stanje, velicina_regiona, protivnik, dozvoljeni_potezi, kraj_igre, validan_potez`.
- [x] **Korak 4: Pokrenuti `python test_igra.py`.** Očekivano: `Svi testovi prolaze.`
      Zatim pokrenuti `python borba_za_teritoriju.py`: igra radi isto kao u fazi I.

### Zadatak 2: Operator promene stanja i naredna stanja (str. 22–23)

**Fajlovi:** izmeniti `projekat/igra.py` i `projekat/test_igra.py`.

**Interfejsi:**
- Koristi: `region`, `boja_regiona`, `susedi`, `protivnik`, `validan_potez`, `dozvoljeni_potezi`
  (zadatak 1).
- Daje:
  - `dodiruju_se(stanje) -> bool`: da li neko polje P1 ima suseda koji pripada P2.
  - `odigraj_potez(stanje, boja) -> dict`: novo stanje posle poteza igrača
    `stanje["current_player"]`. Za nedozvoljenu boju baca
    `ValueError("Potez nije dozvoljen.")`.
  - `sledeca_stanja(stanje) -> list[tuple[int, dict]]`: par `(boja, novo_stanje)` za svaku boju
    iz `dozvoljeni_potezi`, istim redom.

- [x] **Korak 1: Dodati testove u `test_igra.py`** (dopuniti import sa `region`, `odigraj_potez`,
      `sledeca_stanja`, `dodiruju_se`)

```python
def test_potez_osvaja_lanac():
    n = odigraj_potez(stanje(tabla("011 221 233", "100 000 002")), 1)
    assert sorted(region(n, P1)) == [(0, 0), (0, 1), (0, 2), (1, 2)]
    assert all(n["board"][r][c][0] == 1 for r, c in region(n, P1))
    assert region(n, P2) == [(2, 2)] and n["current_player"] == P2

def test_potez_ne_menja_ulaz():
    s = stanje(tabla("011 221 233", "100 000 002"))
    odigraj_potez(s, 1)
    assert s == stanje(tabla("011 221 233", "100 000 002"))

def test_nedozvoljen_potez():
    try:
        odigraj_potez(stanje(tabla("011 221 233", "100 000 002")), 3)
        assert False
    except ValueError:
        pass

def test_preuzimanje_protivnika():
    n = odigraj_potez(stanje(tabla("002 311 231", "110 022 002")), 1)
    assert velicina_regiona(n, P2) == 0 and kraj_igre(n) == (True, P1)

def test_bez_preuzimanja_ako_se_nisu_dodirivali():
    n = odigraj_potez(stanje(tabla("011 221 221", "100 000 002")), 1)
    assert velicina_regiona(n, P2) == 1 and kraj_igre(n) == (False, None)
    assert 1 in dozvoljeni_potezi(n, P2)

def test_dodiruju_se():
    assert dodiruju_se(stanje(tabla("002 311 231", "110 022 002")))
    assert not dodiruju_se(stanje(tabla("011 221 233", "100 000 002")))

def test_sledeca_stanja():
    sledeca = sledeca_stanja(stanje(tabla("011 221 233", "100 000 002")))
    assert [b for b, _ in sledeca] == [1, 2]
    assert all(n["current_player"] == P2 for _, n in sledeca)
```

- [x] **Korak 2: Pokrenuti `python test_igra.py`.** Očekivano: `ImportError` za `odigraj_potez`.
- [x] **Korak 3: Napisati `dodiruju_se`, `odigraj_potez` i `sledeca_stanja` u `igra.py`.**
      Redosled u `odigraj_potez`:
      1. skup novih polja = region igrača;
      2. ako se regioni dodiruju **pre poteza** i `boja` je boja protivnika, dodati ceo region
         protivnika;
      3. iz tog skupa obilaskom (BFS ili DFS) dodavati susedna polja jednaka `[boja, NEUTRALNO]`,
         dok ima novih;
      4. novu tablu napraviti comprehension-om: polje iz skupa postaje `[boja, igrac]`, ostala se
         kopiraju. `current_player` postaje protivnik, a `palette` se prenosi.
- [x] **Korak 4: Pokrenuti `python test_igra.py`.** Očekivano: `Svi testovi prolaze.`

### Zadatak 3: Čuvanje i učitavanje stanja (str. 24–25)

**Fajlovi:** napraviti `projekat/cuvanje.py` i `projekat/test_cuvanje.py`.

**Interfejsi:**
- Koristi: `P1`, `P2`, `NEUTRALNO`, `region` (zadatak 1).
- Daje:
  - `sacuvaj_stanje(stanje, putanja) -> None`: upisuje JSON u formatu sa str. 25.
  - `ucitaj_stanje(putanja) -> dict`: čita JSON, ključeve palete pretvara u `int` i proverava
    podatke. Za neispravne podatke baca `ValueError` sa porukom na srpskom, a za fajl koji ne
    postoji prosleđuje `OSError`.

- [x] **Korak 1: Napisati `test_cuvanje.py`**

```python
import json, os, tempfile
from igra import P1, P2, napravi_pocetno_stanje
from cuvanje import sacuvaj_stanje, ucitaj_stanje

PRIMER = {"palette": {"0": "#E96F50", "1": "#F4CA58", "2": "#A7D36A", "3": "#9671C4"},
          "board": [[[1, 1], [2, 0], [3, 0]], [[2, 0], [3, 0], [2, 2]], [[1, 0], [0, 0], [2, 2]]],
          "current_player": 1}

def upisi(sadrzaj):
    putanja = os.path.join(tempfile.mkdtemp(), "igra.json")
    with open(putanja, "w", encoding="utf-8") as f:
        f.write(sadrzaj if isinstance(sadrzaj, str) else json.dumps(sadrzaj))
    return putanja

def test_cuvanje_i_ucitavanje():
    s = napravi_pocetno_stanje(6, 5, P2)
    putanja = upisi("")
    sacuvaj_stanje(s, putanja)
    assert ucitaj_stanje(putanja) == s
    with open(putanja, encoding="utf-8") as f:
        podaci = json.load(f)
    assert set(podaci) == {"palette", "board", "current_player"}

def test_primer_iz_pdfa():
    s = ucitaj_stanje(upisi(PRIMER))
    assert s["palette"][0] == "#E96F50" and s["current_player"] == P1

def test_neispravni_podaci():
    ostali_redovi = PRIMER["board"][1:]
    losi = [
        "ovo nije json",
        {k: v for k, v in PRIMER.items() if k != "current_player"},
        {**PRIMER, "current_player": 3},
        {**PRIMER, "board": PRIMER["board"][:2]},                              # nije kvadrat
        {**PRIMER, "board": [[[1, 1]]]},                                       # N = 1
        {**PRIMER, "board": [[[1, 1], [9, 0], [3, 0]]] + ostali_redovi},       # boja van palete
        {**PRIMER, "board": [[[1, 1], [2, 3], [3, 0]]] + ostali_redovi},       # vlasnik 3
        {**PRIMER, "board": [[[1, 1], [2, 1], [3, 0]]] + ostali_redovi},       # region P1 u dve boje
        {**PRIMER, "palette": {**PRIMER["palette"], "3": "ljubicasta"}},
    ]
    for sadrzaj in losi:
        try:
            ucitaj_stanje(upisi(sadrzaj))
            assert False, sadrzaj
        except ValueError:
            pass
```

- [x] **Korak 2: Pokrenuti `python test_cuvanje.py`.** Očekivano: `ModuleNotFoundError: No module named 'cuvanje'`.
- [x] **Korak 3: Napisati `sacuvaj_stanje` i `ucitaj_stanje` u `cuvanje.py`.** Provere pri
      učitavanju:
      - postoje sva tri ključa;
      - paleta ima K = 2 do 15 boja, ključeve `"0"` do `"K-1"` i vrednosti koje prolaze
        `re.fullmatch(r"#[0-9A-Fa-f]{6}", ...)`;
      - tabla je N×N, N = 2 do 30, svako polje je `[boja, vlasnik]`, `0 ≤ boja < K` i
        vlasnik ∈ {0, 1, 2};
      - sva polja istog igrača imaju istu boju;
      - početna polja pripadaju igračima: P1 i P2, ili oba pobedniku posle preuzimanja;
      - `current_player` ∈ {1, 2}.

      `json.JSONDecodeError` je podklasa `ValueError`, pa pokvaren JSON ne traži poseban slučaj.
- [x] **Korak 4: Pokrenuti `python test_cuvanje.py`.** Očekivano: `Svi testovi prolaze.`

### Zadatak 4: GUI – partija čovek–čovek, čuvanje i nastavak igre (str. 22–24)

**Fajlovi:** izmeniti `projekat/borba_za_teritoriju.py`.

**Interfejsi:**
- Koristi: `odigraj_potez` (zadatak 2), `sacuvaj_stanje`, `ucitaj_stanje` (zadatak 3).
- Daje: atribut `IgraGUI.racunar: int | None`, tj. igrač koga vodi računar ili `None` za dva
  čoveka. Zamenjuje `self.covek`.

- [x] **Korak 1: Ekran parametara.** Radio dugmad „Prvi igrač je: Čovek / Računar” zameniti
      dugmadima „Režim:” sa tri opcije: „Čovek – čovek”, „Čovek prvi, računar drugi”,
      „Računar prvi, čovek drugi”. U `_start` postaviti `self.racunar` na `None`,
      `protivnik(prvi)` ili `prvi`. Izbor P1 ili P2 ostaje.
- [x] **Korak 2: Primena poteza u `_klik_paleta`.** Ako je na potezu `self.racunar`, ostaje
      postojeća poruka. Ako je potez ispravan, `self.stanje = odigraj_potez(self.stanje, boja)`,
      pa `self._osvezi()`. Za neispravan potez ostaje upozorenje, a na potezu je isti igrač dok ne
      izabere dozvoljenu boju. U statusu „čovek”/„računar” računati iz `self.racunar`.
- [x] **Korak 3: Čuvanje i učitavanje.** Na ekranu igre dodati dugme „Sačuvaj”
      (`filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])`).
      Na ekranu parametara dodati dugme „Učitaj igru”, koje koristi izabrani režim, a
      `self.racunar` računa prema `current_player` iz fajla. Greške `ValueError` i `OSError`
      prikazati kroz `messagebox.showerror` sa porukom izuzetka.
- [x] **Korak 4: Ručna provera.** Pokrenuti `python borba_za_teritoriju.py`:
      - 5×5, K = 3, „Čovek – čovek”: posle svakog poteza region menja boju i raste, a na potezu
        je drugi igrač;
      - klik na precrtanu boju daje upozorenje, a igrač na potezu se ne menja;
      - kad se regioni dodirnu, izbor boje protivnika završava igru sa „Pobednik: P…”;
      - usred partije „Sačuvaj”, pa „Nova igra”, pa „Učitaj igru”: ista tabla i isti igrač na potezu;
      - fajl ručno izmenjen tako da je vlasnik 3: prozor sa greškom, program ne pada;
      - ponovo pokrenuti `python test_igra.py` i `python test_cuvanje.py`.

### Zadatak 5: Izveštaj faze II

- [ ] Dokument u stilu `Borba_za_teritoriju_Faza_I.odt`, sa sledećim sadržajem:
      - nova podela na fajlove (`igra.py`, `cuvanje.py`, `borba_za_teritoriju.py`);
      - opis `odigraj_potez`, `sledeca_stanja`, `dodiruju_se`, `sacuvaj_stanje` i `ucitaj_stanje`;
      - pravilo da se preuzimanje proverava pre poteza (primer sa str. 19);
      - JSON format i spisak provera pri učitavanju;
      - nerešen ishod kad igrač nema potez a regioni su jednaki, jer PDF ne kaže šta tada važi.
- [ ] Predati dokument i kod do **14.12.2026.**

---

# Faza III – Min-Max i heuristika (rok 04.01.2027.)

### Zadatak 6: Procena stanja (str. 27)

**Fajlovi:** napraviti `projekat/minimax.py` i `projekat/test_minimax.py`.

**Interfejsi:**
- Koristi: `kraj_igre`, `dodiruju_se`, `velicina_regiona`, `protivnik` (zadaci 1–2).
- Daje: `POBEDA = 10_000` i `proceni_stanje(stanje, igrac) -> int`, tj. ocenu iz ugla igrača
  `igrac`:
  - kraj igre: `POBEDA` ako je `igrac` pobednik, `-POBEDA` ako je izgubio, `0` za nerešeno;
  - regioni se dodiruju: igrač na potezu sledećim potezom preuzima protivnika, pa je ocena
    `POBEDA - 1` ako je na potezu `igrac`, inače `-(POBEDA - 1)`;
  - inače: `velicina_regiona(igrac) - velicina_regiona(protivnik)`.

- [ ] **Korak 1: Napisati testove u `test_minimax.py`**

```python
from igra import P1, P2
from minimax import POBEDA, proceni_stanje
from test_igra import tabla, stanje

def test_procena_kraj():
    s = stanje(tabla("00 00", "11 11"), P2)
    assert proceni_stanje(s, P1) == POBEDA and proceni_stanje(s, P2) == -POBEDA

def test_procena_dodir():
    s = stanje(tabla("002 311 231", "110 022 002"), P1)
    assert proceni_stanje(s, P1) == POBEDA - 1 and proceni_stanje(s, P2) == -(POBEDA - 1)

def test_procena_razlika_regiona():
    s = stanje(tabla("001 221 233", "110 000 002"))
    assert proceni_stanje(s, P1) == 1 and proceni_stanje(s, P2) == -1
```

- [ ] **Korak 2: Pokrenuti `python test_minimax.py`.** Očekivano: `ModuleNotFoundError: No module named 'minimax'`.
- [ ] **Korak 3: Napisati `proceni_stanje` u `minimax.py`** prema pravilima iz bloka „Interfejsi”.
- [ ] **Korak 4: Pokrenuti `python test_minimax.py`.** Očekivano: `Svi testovi prolaze.`

Ovo je najjednostavnija procena koja ispunjava str. 27. Bolja procena donosi bolji plasman na
turniru (str. 4), ali je to odluka tima i može se uvesti kasnije, uz nove testove.

### Zadatak 7: Min-Max sa alfa-beta odsecanjem (str. 26)

**Fajlovi:** izmeniti `projekat/minimax.py` i `projekat/test_minimax.py`.

**Interfejsi:**
- Koristi: `kraj_igre`, `sledeca_stanja` (zadaci 1–2) i `proceni_stanje` (zadatak 6).
- Daje:
  - `max_value(stanje, dubina, alfa, beta, igrac, potez=None) -> tuple[int | None, float]` i
    `min_value(...)` sa istim potpisom. `alfa` i `beta` su parovi `(boja, vrednost)`, kao na
    vežbama.
  - `minimax_alfa_beta(stanje, igrac, dubina) -> int`: boja koju računar bira. Ulaz su stanje,
    igrač na potezu i maksimalna dubina, kako traži str. 26.

- [ ] **Korak 1: Dodati testove u `test_minimax.py`** (dopuniti import sa `minimax_alfa_beta`)

```python
def test_odmah_preuzima_protivnika():
    s = stanje(tabla("002 311 231", "110 022 002"), P1)
    assert minimax_alfa_beta(s, P1, 1) == 1 and minimax_alfa_beta(s, P1, 3) == 1

def test_bira_vece_osvajanje():
    s = stanje(tabla("0133 2333 2233 2330", "1000 0000 0000 0002"), P1)
    assert minimax_alfa_beta(s, P1, 1) == 2

def test_svi_potezi_gube():
    s = stanje(tabla("01 32", "10 02"), P1)
    assert minimax_alfa_beta(s, P1, 2) in (1, 3)
```

- [ ] **Korak 2: Pokrenuti `python test_minimax.py`.** Očekivano: `ImportError` za `minimax_alfa_beta`.
- [ ] **Korak 3: Prepisati `max_value`, `min_value` i `minimax_alfa_beta` sa AT3, str. 127–129**,
      uz ove zamene:
      - uslov `abs(kraj(stanje)) == 10 or full(stanje)` postaje `kraj_igre(stanje)[0]`, a vraća
        se `(potez, proceni_stanje(stanje, igrac))`;
      - `nova_stanja` i `igraj(s, X, stanje)` zamenjuje `for boja, novo in sledeca_stanja(stanje)`,
        a dalje se prosleđuje `boja if potez is None else potez`;
      - `oceni(stanje)` postaje `proceni_stanje(stanje, igrac)`, gde je `igrac` uvek računar;
      - početne vrednosti su `alfa = (None, -math.inf)` i `beta = (None, math.inf)`, a
        `minimax_alfa_beta` vraća `max_value(...)[0]`.

      U komentaru navesti izvor (AT3, str. 127–129), kako traži str. 5.
- [ ] **Korak 4: Pokrenuti `python test_minimax.py`.** Očekivano: `Svi testovi prolaze.`

### Zadatak 8: GUI – partija čovek–računar (str. 26)

**Fajlovi:** izmeniti `projekat/borba_za_teritoriju.py`.

**Interfejsi:**
- Koristi: `minimax_alfa_beta` (zadatak 7), `odigraj_potez`, `self.racunar` (zadatak 4).
- Daje: konstantu `DUBINA = 4` i metod `IgraGUI._potez_racunara(self) -> None`.

- [ ] **Korak 1: Potez računara.** `_potez_racunara`: ako igra nije gotova i na potezu je
      `self.racunar`, izračunati `boja = minimax_alfa_beta(self.stanje, self.racunar, DUBINA)`,
      zatim `self.stanje = odigraj_potez(self.stanje, boja)` i `self._osvezi()`.
- [ ] **Korak 2: Zakazivanje.** Na kraju `_osvezi`, ako igra nije gotova i na potezu je
      računar, pozvati `self.zakazano = self.prozor.after(300, self._potez_racunara)`, da se
      tabla iscrta pre računanja. Ovo pokriva i igru u kojoj računar igra prvi, kao i učitanu
      igru. U `_ekran_parametara` otkazati zakazani potez (`self.prozor.after_cancel`), da „Nova
      igra” usred računanja ne crta po uništenom platnu. U `_klik_paleta` klik dok je računar na
      potezu ne radi ništa (ukloniti poruku „algoritam dolazi u Fazi III”).
- [ ] **Korak 3: Ručna provera.** Pokrenuti `python borba_za_teritoriju.py`:
      - „Računar prvi”: računar odigra odmah posle starta;
      - „Čovek prvi”: posle svakog poteza čoveka računar odgovara sam;
      - kad se regioni dodirnu dok je računar na potezu, on preuzima protivnika i pobeđuje;
      - na tabli 30×30 sa 15 boja potez računara traje kratko. Na prototipu je dubina 4 trajala
        oko 1 s, a dubina 5 oko 4 s. Ako potez traje duže od 5 s, smanjiti `DUBINA` na 3;
      - ponovo pokrenuti sva tri test fajla.

### Zadatak 9: Izveštaj faze III

- [ ] Dokument sa sledećim sadržajem:
      - opis `proceni_stanje` i obrazloženje svakog dela ocene;
      - opis Min-Max sa alfa-beta odsecanjem i izmene u odnosu na AT3 (referenca);
      - izbor dubine i izmerena vremena;
      - opis partije čovek–računar.
- [ ] Predati dokument i kod do **04.01.2027.** Posle predaje sledi turnir sredinom januara (str. 4).
