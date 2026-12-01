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
