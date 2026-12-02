---
description: Izlistaj sva pravila repozitorijuma, podeljena u poglavlja
---

Izlistaj Luki sva pravila koja važe u ovom repozitorijumu, podeljena u poglavlja. Ništa ne menjaj, samo čitaj i izlistaj.

1. Pročitaj izvore iz korena repozitorijuma: `CLAUDE.md`, `knowledge/pravila/README.md` i `knowledge/workflow/README.md`, pa fajlove na koje oni upućuju kad treba detalj (`knowledge/workflow/*.md`, `knowledge/pravila/*.md`, `knowledge/pravila/pretraga/*.md`, `knowledge/projekat/README.md`). Pravila uvek čitaj iz fajlova, a ne iz sećanja, jer se menjaju.
2. Rasporedi pravila u poglavlja, ovim redom:
   1. **Organizacija repozitorijuma**: gde ide koji fajl (PDF, `.md`, rešenja, primeri sa vežbi, projekat).
   2. **Pisanje koda**: stil računskih vežbi, zamene, imena, funkcionalni stil, oblik fajla, importi, dunder imena, verzija Pythona.
   3. **Šta je dozvoljeno**: biblioteke i alati koje predmet obrađuje, šta je slobodno i šta se ne koristi.
   4. **Lab vežbe**: lab 1, lab 3 i lab 4 (algoritmi traženja, formati grafa).
   5. **Projekat**: rokovi, odstupanja koja je Luka prihvatio, izveštaj (ODT).
   6. **Git i grane**: zaštićen `master`, grane, tipovi `fix/`, `docs/` i `feat/`, zip fajlovi, hook.
   7. **Pravljenje PR-a**: naslov, opis (`## Promene`, `## Pravila`), komitovi, bez AI potpisa, squash merge, konflikti, nepovezane izmene.
   8. **Harness**: komande (`/cleanup`, `/pravila`) i napomena na početku sesije.

   Pravilo koje ne pripada nijednom poglavlju ide u poglavlje **Ostalo** na kraju. Ne izostavljaj pravila.
3. Svako pravilo je jedna kratka tačka: šta se radi ili ne radi, a gde pomaže i primer u `backtick`-u. Uz poglavlje ili tačku stavi link na fajl sa detaljima. Ne izmišljaj pravila i ne prepričavaj šire nego što piše u fajlu.
4. Argument komande: `$ARGUMENTS`. Ako nije prazan, prikaži samo poglavlje ili poglavlja koja mu odgovaraju (npr. `pr`, `git`, `kod`, `projekat`, `lab4`). Ako je prazan, prikaži sva poglavlja.
5. Odgovori na srpskom latinici. Poglavlja su naslovi `##`, a pravila tačke ispod njih. Bez uvoda i zaključka.
