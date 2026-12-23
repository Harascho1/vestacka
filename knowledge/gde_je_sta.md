# Gde je šta

Mapa repoa. Raspored je isti u svakom predmetu, a pravilo gde ide koji fajl je u
[workflow/beleske.md](workflow/beleske.md). Ono što je u ovom predmetu drugačije piše u
odeljcima na dnu.

```
<predmet>/
  CLAUDE.md              sažetak pravila: zajednički blok i deo predmeta
  README.md              šta je repo i gde je šta, ukratko
  docs/
    refs/                materijali predmeta
      predavanja/        slajdovi sa predavanja
      vezbe/             slajdovi sa računskih vežbi; legacy/ su stare vežbe
      lab/               tekstovi lab vežbi
      projekat/          tekst projekta i rokovi
    crafted/             fajlovi koje mi napravimo
  examples/<oznaka>/     kod sa računskih vežbi
  labs/labN/             rešenja laboratorijskih vežbi
  projekat/              kod i izveštaji projekta
  knowledge/
    README.md            spisak beleški: fajl i šta je u njemu
    gde_je_sta.md        ova mapa
    reference.md         oznake izvora: fajl u docs/refs/ i strana
    pravila/             pravila pisanja koda
    workflow/            git, PR, tipovi, testovi, beleške
    sablon/              o šablonu: šta je zajedničko, novi predmet, usklađivanje
    projekat/            beleške o projektu
  tools/                 skripte
  .githooks/             hook pre-push
  .github/workflows/     provere na GitHubu
  .claude/, .opencode/   komande i agent
```

## Gde je kod

- `labs/labN/zadatakNN_imefunkcije.py`: rešenje zadatka. Lab 2 nema rešenja.
- `labs/vestackaFlesh/`: kopije četiri rešenja iz lab 3 i lab 4.
- `examples/<oznaka>/primerNN_ime.py`: kod sa računskih vežbi. Oznaka je izvor iz
  [reference.md](reference.md), malim slovima (`py1`, `at1`, `csp`, `ga`, ...).
- `projekat/`: kod, testovi i izveštaji projekta ([projekat/README.md](projekat/README.md)).

Šta radi koji fajl: [pregled_resenja.md](pregled_resenja.md).

Folderi `ispiti/` i `knowledge/slike/` se prave kad zatrebaju.

## Kako se pokreće

Treba Python ≥ 3.10. Rešenje i primer se pokreću direktno, a blok `main` poziva primer iz PDF-a:

```bash
python3 labs/lab3/zadatak01_visina_stabla.py
python3 examples/at1/primer01_breadth_first_search.py
```

GUI projekta traži `tkinter`, koji ima Python iz `.venv/` (nije u gitu):

```bash
.venv/bin/python projekat/borba_za_teritoriju.py
```

## Testovi: mesto i odstupanja

`tools/test.sh` pokreće zajedničke testove i `projekat/test_*.py`. GUI
(`projekat/borba_za_teritoriju.py`) nema test.
