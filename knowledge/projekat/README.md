# Projekat I (2026) – Borba za teritoriju: gde je šta

## Beleške (ovaj folder)

| Fajl | Sadržaj |
|---|---|
| [UPUTSTVO.md](UPUTSTVO.md) | Ciljevi, rokovi, pravila igre i zadaci po fazama, sa oznakama šta je urađeno. Prenosi PDF projekta i sliku rokova, pa njih ne treba otvarati. **Početi odavde.** |
| [izvestaj_faza_I.md](izvestaj_faza_I.md) | Sadržaj našeg ODT izveštaja faze I i razlike između izveštaja i koda. |
| [PLAN_faza_II_III.md](PLAN_faza_II_III.md) | Plan izrade faza II i III, zadaci 1–9 sa testovima. |

## Izvori predmeta ([`docs/projekat/`](../../docs/projekat/))

| Oznaka | Fajl | Sažetak |
|---|---|---|
| PRJ | [`VI Projekat 2026 - Borba za teritoriju.pdf`](../../docs/projekat/VI%20Projekat%202026%20-%20Borba%20za%20teritoriju.pdf) | [UPUTSTVO.md](UPUTSTVO.md) |
| ROK | [`rokovi_projekat_2026.png`](../../docs/projekat/rokovi_projekat_2026.png) | [UPUTSTVO.md](UPUTSTVO.md), „Rokovi za faze” |

Za Min-Max i heuristiku (faza III): AT3 i predavanje „Heuristika Igre” u
[`docs/refs/`](../../docs/refs/), pravila pisanja u
[`knowledge/pravila/pretraga/min_max.md`](../pravila/pretraga/min_max.md).

## Kod i izveštaji za predaju ([`projekat/`](../../projekat/))

| Fajl | Sadržaj |
|---|---|
| [`borba_za_teritoriju.py`](../../projekat/borba_za_teritoriju.py) | GUI (tkinter): partija čovek–čovek, čuvanje i učitavanje igre. Pokretanje: `.venv/bin/python projekat/borba_za_teritoriju.py` (sistemski Python nema tkinter). |
| [`igra.py`](../../projekat/igra.py) | Logika igre: stanje, dozvoljeni potezi, kraj igre, operator promene stanja (`odigraj_potez`) i naredna stanja (`sledeca_stanja`). Ne uvozi tkinter. |
| [`cuvanje.py`](../../projekat/cuvanje.py) | Čuvanje i učitavanje stanja u JSON, sa proverom ispravnosti podataka. |
| [`test_igra.py`](../../projekat/test_igra.py), [`test_cuvanje.py`](../../projekat/test_cuvanje.py) | Testovi. Pokretanje: `python projekat/test_igra.py`, isto za `test_cuvanje.py`. |
| [`Borba_za_teritoriju_Faza_I.odt`](../../projekat/Borba_za_teritoriju_Faza_I.odt) | Izveštaj faze I. Sadržaj: [izvestaj_faza_I.md](izvestaj_faza_I.md). Menja ga samo Luka; agent ga nikad ne menja ručno. |
