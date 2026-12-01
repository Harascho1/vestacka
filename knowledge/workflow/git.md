# Git hookovi – zaštita `master` grane

Kratko: [`.githooks/pre-push`](../../.githooks/pre-push) odbija svaki `git push` koji bi pisao u
`master`. Izmene idu na zasebnu granu, pa kroz Pull Request.

## Zašto je hook dodat

- `master` mora uvek da bude grana koja radi. Direktan push zaobilazi pregled i može da unese
  grešku u kod koji svi koriste.
- Pull Request daje mesto za pregled izmena i komentar pre spajanja.
- Hook hvata i običnu grešku: kad se zaboravi `git switch -c`, push se zaustavlja pre nego što
  izmena ode na `master`.
- Istorija ostaje čitljiva: svaka celina dolazi kao jedna grana i jedan PR.

Hook ne zamenjuje dogovor, samo ga sprovodi. Nije sigurnosna zaštita, jer se može zaobići
(vidi „Kada se sme preskočiti”).

## Šta hook radi

`pre-push` dobija redove oblika `<lokalna grana> <sha> <udaljena grana> <sha>`. Ako je udaljena
grana `refs/heads/master`, ispisuje uputstvo i vraća `1`, pa Git odustaje od pusha.

- Push na bilo koju drugu granu prolazi.
- `fetch`/`pull` i merge PR-a na GitHubu nisu push, pa ih hook ne dira.
- Blokirano je i brisanje `master` grane preko pusha.

## Kako se uključuje (jednom po klonu)

Podešavanje je lokalno za klon i **ne prenosi se** kloniranjem, pa ga svako pokrene sam:

```bash
git config core.hooksPath .githooks
```

Provera:

```bash
git config --get core.hooksPath   # ispisuje .githooks
```

Ako ova komanda nije pokrenuta, fajl postoji u repou ali Git ga ne izvršava.

## Kako se radi sa uključenim hookom

```bash
git switch master
git pull
git switch -c ime-grane
# izmene i commit
git push -u origin ime-grane
# zatim Pull Request ka master na GitHubu; posle merge-a:
git switch master
git pull
```

Ako su komitovi već napravljeni na lokalnom `master`:

```bash
git branch ime-grane            # komitovi prelaze na novu granu
git reset --hard origin/master  # lokalni master se vraća na stanje sa GitHuba
git switch ime-grane
git push -u origin ime-grane
```

## Claude i commitovi

Isto pravilo važi i za Claude: **nijedan commit ne ide direktno na `master`**. Kad se traži
„komituj”, podrazumeva se grana i PR, osim ako korisnik izričito kaže drugačije. Postupak:

```bash
git switch master
git pull
git switch -c ime-grane
# izmene
git add -A
git commit -m "kratak opis"
git push -u origin ime-grane
gh pr create --base master --head ime-grane --title "kratak opis" --body "šta i zašto"
```

PR ostaje otvoren za pregled; spajanje na `master` je odluka vlasnika repoa. Ako se posle
otvaranja PR-a traži još izmena, komituju se na istu granu i PR se automatski dopuni.

## Kada se sme preskočiti

**Rutinski rad se ne preskače** – ni sitna izmena, ni popravka dokumentacije. Push na `master`
preko `--no-verify` je izuzetak, ne prečica.

Sme se samo ako:

1. hook sam ne radi (npr. Git ga ne pokreće, a posao hitno ne može da čeka), ili
2. je potrebna hitna popravka `master` grane koja blokira sve ostale, a PR se ne može sačekati.

Tada se koristi `git push --no-verify` i **obavezno napiše zašto** (u commit poruci ili issue-u),
da se zna da izuzetak nije slučajan. Ako je uzrok hook, prvo se popravi hook.

## Prava zaštita na GitHubu

Repo je privatan i nalog je na GitHub Free planu, pa GitHub odbija branch protection i rulesets
(„Upgrade to GitHub Pro or make this repository public”). Kada se pređe na Pro ili repo postane
javan, uključiti pravilo „Require a pull request before merging” i zabranu zaobilaska. Do tada je
ovaj hook dogovor tima, a ne garancija. Besplatna alternativa je da saradnici nemaju write
pristup i rade preko forka.
