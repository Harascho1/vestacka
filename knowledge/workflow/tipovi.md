# Tipovi PR-a

Svaki PR ima tačno jedan tip, i to u imenu grane i na početku naslova PR-a:
**`fix/`**, **`docs/`** ili **`feat/`**. Imena grana i naslovi PR-a su **uvek malim slovima**.

| Tip | Kada se koristi | Primer grane | Primer naslova PR-a |
|---|---|---|---|
| `fix/` | PR ispravlja bug koji je pronađen: kod se ponašao pogrešno, a posle PR-a ne | `fix/a-star-bez-puta` | `fix/ a* ne vraća put` |
| `docs/` | PR menja **samo dokumentaciju** (`knowledge/`, `CLAUDE.md`) i prateće poruke/linkove (npr. putanju u poruci hooka), bez promene ponašanja koda | `docs/tipovi-pr` | `docs/ tipovi pr-a` |
| `feat/` | PR dodaje novu funkcionalnost ili novu lab vežbu; uglavnom kada u komitu ima koda (`examples/`, `projekat/`) | `feat/lab5` | `feat/ lab 5 – rešenja` |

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

## Provera na GitHubu

[`.github/workflows/tip-pr.yml`](../../.github/workflows/tip-pr.yml) proverava PR kad se otvori,
ponovo otvori, kad mu se izmeni naslov i kad dobije nov komit:

- naslov počinje sa `fix/ `, `docs/ ` ili `feat/ `: tip, kosa crta, razmak, pa opis;
- ime grane počinje sa `fix/`, `docs/` ili `feat/`;
- tip u naslovu i u imenu grane je isti.

Ako nešto ne valja, PR dobija crveni ✗ i poruku šta treba ispraviti.

- **Pogrešan naslov:** ispravlja se na GitHubu ili komandom
  `gh api -X PATCH repos/Harascho1/vestacka/pulls/<broj> -f title="docs/ opis"`, a izmena naslova
  sama ponovo pokreće proveru. `gh pr edit` trenutno pada na grešci „Projects (classic) is being
  deprecated”, pa se koristi `gh api`.
- **Pogrešno ime grane:** pravi se grana sa ispravnim imenom i otvara novi PR, a stari se zatvara.
  Preimenovanje grane na GitHubu zatvara PR otvoren sa te grane.
- Provera ne može da blokira merge, jer na Free planu nema branch protection-a
  ([git.md](git.md#prava-zaštita-na-githubu)). PR sa crvenim ✗ se ne spaja dok se ne ispravi.
