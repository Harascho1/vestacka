# Projekat I (2026) – Borba za teritoriju: gde je šta

## Beleške (ovaj folder)

| Fajl | Sadržaj |
|---|---|
| [uputstvo.md](uputstvo.md) | Ciljevi, rokovi, pravila igre i zadaci po fazama, sa oznakama šta je urađeno. Prenosi PDF projekta i sliku rokova, pa njih ne treba otvarati. **Početi odavde.** |
| [izvestaj_faza_i.md](izvestaj_faza_i.md) | Sadržaj našeg ODT izveštaja faze I i razlike između izveštaja i koda. |
| [plan_faza_ii_iii.md](plan_faza_ii_iii.md) | Plan izrade faza II i III, zadaci 1–9 sa testovima. |

## Izvori predmeta ([`docs/refs/projekat/`](../../docs/refs/projekat/))

| Oznaka | Fajl | Sažetak |
|---|---|---|
| PRJ | [`VI Projekat 2026 - Borba za teritoriju.pdf`](../../docs/refs/projekat/VI%20Projekat%202026%20-%20Borba%20za%20teritoriju.pdf) | [uputstvo.md](uputstvo.md) |
| ROK | [`rokovi_projekat_2026.png`](../../docs/refs/projekat/rokovi_projekat_2026.png) | [uputstvo.md](uputstvo.md), „Rokovi za faze” |

Za Min-Max i heuristiku (faza III): AT3 i predavanje „Heuristika Igre” u
[`docs/refs/`](../../docs/refs/), pravila pisanja u
[`knowledge/pravila/pretraga/min_max.md`](../pravila/pretraga/min_max.md).

## Kod i izveštaji za predaju ([`projekat/`](../../projekat/))

| Fajl | Sadržaj |
|---|---|
| [`borba_za_teritoriju.py`](../../projekat/borba_za_teritoriju.py) | GUI (tkinter): partija čovek–čovek, čuvanje i učitavanje igre. Pokretanje: `.venv/bin/python projekat/borba_za_teritoriju.py` (sistemski Python nema tkinter). |
| [`igra.py`](../../projekat/igra.py) | Logika igre: stanje, dozvoljeni potezi, kraj igre, operator promene stanja (`odigraj_potez`) i naredna stanja (`sledeca_stanja`). Ne uvozi tkinter. |
| [`cuvanje.py`](../../projekat/cuvanje.py) | Čuvanje i učitavanje stanja u JSON, sa proverom ispravnosti podataka. |
| [`test_igra.py`](../../projekat/test_igra.py), [`test_cuvanje.py`](../../projekat/test_cuvanje.py), [`test_primeri.py`](../../projekat/test_primeri.py) | Testovi. Pokretanje: `python projekat/test_igra.py`, isto za ostale. |
| [`primeri/`](../../projekat/primeri/) | Stanja sa slajdova projekta u JSON-u, vidi [ispod](#stanja-sa-slajdova-primeri). Otvaraju se dugmetom „Učitaj igru”, a proverava ih `test_primeri.py`. |
| [`Borba_za_teritoriju_Faza_I.odt`](../../projekat/Borba_za_teritoriju_Faza_I.odt) | Izveštaj faze I. Sadržaj: [izvestaj_faza_i.md](izvestaj_faza_i.md). Menja ga samo Luka; agent ga nikad ne menja ručno. |
| [`Borba_za_teritoriju_Faza_II.odt`](../../projekat/Borba_za_teritoriju_Faza_II.odt) | Izveštaj faze II. Važi isto pravilo: menja ga samo Luka. |

## Stanja sa slajdova (`primeri/`)

Table 10×10 su pročitane sa slika u PDF-u projekta. Sve su iz iste partije, ovde po redu igranja.

| Datoteka | Strane PDF-a | Na potezu | Region P1 / P2 |
|---|---|---|---|
| `str17_pocetno.json` | 7, 12, 17 | P1 | 1 / 1 |
| `str20_pre_poteza.json` | 20 | P2 | 12 / 8 |
| `str18_u_toku.json` | 9, 18, 21 | P1 | 12 / 11 |
| `str13_u_toku.json` | 13 | P1 | 20 / 17 |
| `str19_kraj.json` | 14, 19 | P2 (kraj, pobedio P1) | 69 / 0 |
| `str25_json.json` | 25 (primer formata, tabla 3×3) | P1 | 1 / 2 |

`los_primer.json` nije sa slajda: to je primer sa str. 25 u kome jedno polje ima vlasnika 3. Služi za
prikaz poruke o grešci pri učitavanju („Vlasnik polja mora biti 0, 1 ili 2.”).

- Igrač na potezu je određen po bojama koje u paleti na slajdu nisu precrtane. Na str. 21 paleta je
  ostala ista kao na str. 20, iako je potez odigran, pa važi paleta sa str. 9 i 18 (ista tabla).
- Na str. 14 i 19 je dole-desno i dalje beli krug „P2”. To je oznaka početnog polja, a polje
  pripada P1, jer P2 više nema nijedno polje. Naš GUI tu crta crnu tačkicu.
- Potezi između slajdova nisu dati u PDF-u. Niz u `test_partija_sa_slajdova` je nađen pretragom i
  jedan je od mogućih.
