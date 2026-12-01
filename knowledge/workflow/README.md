# Workflow – kako se radi na repou

Ovde su sva uputstva o toku rada: grane, commitovi, push i Pull Request, kao i alati koji se
koriste i zašto. Kratak sažetak je u [CLAUDE.md](../../CLAUDE.md), a ovde je detalj.

## Pravila ukratko

1. `master` je zaštićen: direktan push odbija [`.githooks/pre-push`](../../.githooks/pre-push).
2. Svaka celina ide na svoju granu: `git switch -c ime-grane`.
3. Commit na grani, pa push grane: `git push -u origin ime-grane`.
4. Pull Request ka `master`-u: `gh pr create --base master`, pregled, pa merge.
5. Posle merge-a: `git switch master` i `git pull`.

## Fajlovi

| Fajl | Sadržaj |
|---|---|
| [git.md](git.md) | zašto je `master` zaštićen, kako se uključuje hook, grane, push, PR, izuzeci |
| [alati.md](alati.md) | šta se koristi (Git, GitHub, `gh`, hook, shell) i zašto |

## Uključivanje hooka

Jednom po klonu:

```bash
git config core.hooksPath .githooks
```

Detalji i provera: [git.md](git.md).
