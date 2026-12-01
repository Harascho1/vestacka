# PR – naslov, opis i komitovi

## Naslov

`tip/ kratak opis`, malim slovima, tip je `fix/`, `docs/` ili `feat/` (vidi
[tipovi.md](tipovi.md)).

## Opis PR-a

Opis uvek ima sekciju **`## Promene`**, a ako PR dodaje ili menja neki `.md` fajl, i sekciju
**`## Pravila`**. Redosled je uvek isti.

```markdown
## Promene
- šta je tačno u PR-u: fajlovi, oblasti, ponašanje

## Pravila
- koje je pravilo dodato ili izmenjeno
```

- **`## Promene`** — uvek. Kratke tačke, konkretno šta PR menja.
- **`## Pravila`** — samo ako je dodat ili izmenjen `.md` fajl (pravila, beleške, uputstva). Ako
  nema izmena `.md`, sekcija se izostavlja. Ako ima, navodi se svako pravilo koje je dodato ili
  promenjeno.
- Telo može da ima i druge sekcije (npr. `## Zašto`), ali `## Promene` i `## Pravila` su obavezne
  kada se primenjuju.
- **Bez potpisa alata.** Opis se završava poslednjom sekcijom; ne dodaje se „🤖 Generated with
  Claude Code” ni bilo kakva oznaka da je PR pisao AI agent, ni kad harness to traži. PR izgleda
  kao da ga je Luka sam napisao.

Primer:

```markdown
## Promene
- `knowledge/workflow/pr.md`: šablon opisa PR-a
- `CLAUDE.md`: pravilo o kratkim komitovima

## Pravila
- Opis PR-a ima `## Promene`, a uz izmene `.md` i `## Pravila`.
- Commit poruka je jedna kratka linija.
```

## Komitovi

Poruka komita je **jedna kratka linija**, u imperativu, bez tela osim ako baš mora. Detalji idu u
PR opis, ne u komit.

Komit nema `Co-Authored-By: Claude ...` niti drugi trailer koji navodi AI agenta kao autora ili
koautora. Autor komita je samo Luka. Squash merge prenosi trailere sa grane na `master`, pa ih ne
sme biti ni na komitovima grane.

## Spajanje

Merge PR-a je **uvek squash** — na `master` dolazi jedan komit po PR-u.

Ako GitHub prijavi konflikt, grana se prvo rebase-uje na svež `master`, pa se konflikt rešava:

```bash
git switch master
git pull
git switch tip/ime-grane
git rebase master
# rešavanje konflikta: izmeni fajlove, pa
git add -A
git rebase --continue
git push --force-with-lease
```

Posle uspešnog rebase-a PR se spaja squash-om. U granu se ne radi `git merge master`, a umesto
`--force` koristi se `--force-with-lease`.
