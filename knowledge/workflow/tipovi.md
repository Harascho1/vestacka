# Tipovi PR-a

Svaki PR ima tačno jedan tip, i to u imenu grane i na početku naslova PR-a:
**`fix/`**, **`docs/`** ili **`feat/`**.

| Tip | Kada se koristi | Primer grane | Primer naslova PR-a |
|---|---|---|---|
| `fix/` | PR ispravlja bug koji je pronađen: kod se ponašao pogrešno, a posle PR-a ne | `fix/a-star-bez-puta` | `fix/ A* ne vraća put` |
| `docs/` | PR menja **samo dokumentaciju** (`knowledge/`, `CLAUDE.md`) i prateće poruke/linkove (npr. putanju u poruci hooka), bez promene ponašanja koda | `docs/tipovi-pr` | `docs/ Tipovi PR-a` |
| `feat/` | PR dodaje novu funkcionalnost ili novu lab vežbu; uglavnom kada u komitu ima koda (`examples/`, `projekat/`) | `feat/lab5` | `feat/ Lab 5 – rešenja` |

## Kako se bira

1. Ako PR ispravlja grešku u ponašanju → `fix/`.
2. Ako menja samo dokumentaciju → `docs/`. „Samo” znači bez promene ponašanja koda; izmene `.md`
   fajlova u `knowledge/` ili `CLAUDE.md`, kao i poruke i linkovi koji pokazuju na njih, su
   `docs/`.
3. Ako dodaje nešto novo što ranije nije postojalo (funkcija, lab vežba, algoritam, fajl sa
   kodom) → `feat/`.
4. Ako PR menja i ponašanje koda i dokumentaciju, tip određuje suština: `feat/` za novo, `fix/` za
   ispravku. Dokumentacija tada ide uz taj PR, ne u poseban `docs/` PR.
5. Ako nijedno ne odgovara (npr. čist refaktor bez promene ponašanja), dogovori se pre otvaranja
   PR-a; do tada se koristi `feat/`.

## Šta ne treba

- Ne stavljati dva tipa (`fix/feat/`) — uvek tačno jedan.
- Ne birati tip po veličini PR-a, nego po tome šta PR menja.
- Ne otvarati `docs/` PR koji menja ponašanje koda, niti `fix/` PR koji samo dopunjuje
  dokumentaciju.
