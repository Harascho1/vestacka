# Veštačka inteligencija – Python lab vežbe

<!-- sablon:pocetak – ovaj deo dolazi iz template-faks i menja se samo tamo -->

## Odgovori
- **Teorijsko pitanje** (šta znači pojam, kako radi algoritam ili alat) dobija odgovor od
  **jedne, najviše dve rečenice**. Više se piše samo kad Luka traži. Ako uz pitanje traži i
  izmenu (npr. „ubaci to u knowledge”), za izmenu se doda jedna kratka rečenica.
- **Pitanje na koje odgovor već postoji u `knowledge/`** ne odgovara glavni model, nego agent
  `odgovor-iz-repoa` na najslabijem modelu: u Claude Code-u `haiku`, u OpenCode-u
  `opencode/deepseek-v4.1-flash-free`. Posao je samo da se odgovor nađe i prepiše, pa se tako
  troši najmanje tokena. Ako agent vrati `NEMA U REPOU`, odgovara glavni model. Novo pitanje, kod
  i izmene radi glavni model.

## Gde ide šta

| Šta | Gde |
|---|---|
| materijal predmeta u bilo kom formatu (`pdf`, `ppt`, `pptx`, `doc`, `docx`, slike): predavanja, vežbe, tekstovi lab vežbi, tekst projekta, rokovi | `docs/refs/` |
| fajl koji mi napravimo za čitanje ili štampu (`pdf`, `azw3`, `html`) | `docs/crafted/` |
| svaki `.md` | `knowledge/` |
| rešenje laboratorijske vežbe N | `labs/labN/` |
| kod sa računskih vežbi: zadaci i njihova rešenja, i primeri koje predmet podeli | `examples/` |
| rešenje ispitnog ili kolokvijumskog zadatka | `ispiti/<rok>/` |
| kod i izveštaji projekta | `projekat/` |
| skripte i alati | `tools/` |

- Jedini `.md` van `knowledge/` su ovaj `CLAUDE.md`, `README.md` u korenu, fajlovi komandi,
  agenata i skillova u `.claude/` i `.opencode/`, i materijal predmeta koji je sam `.md`
  (u `docs/refs/`). Drugi izuzetak predmet upisuje u `knowledge/sablon/izuzeci.txt`, sa razlogom,
  i važi tek kad ga Luka prihvati.
- Podfolderi u `docs/refs/`, kad fajlova ima mnogo, zovu se `predavanja/`, `vezbe/`, `lab/`,
  `projekat/` i `ispiti/`, i nikako drugačije.
- Gde je kod ovog predmeta i kako se pokreće: [knowledge/gde_je_sta.md](knowledge/gde_je_sta.md).
  Predmet koji kod drži drugačije tamo upisuje svoj raspored.
- Detalji: [knowledge/workflow/beleske.md](knowledge/workflow/beleske.md).

## Beleške
- Svaki `.md` je u `knowledge/`. Ime je malim slovima, sa donjim crtama, bez dijakritika
  (`first_follow.md`). Jedini izuzetak je `README.md`.
- Svaka nova beleška dobija red u tabeli u [knowledge/README.md](knowledge/README.md).
- Pravilo u `knowledge/pravila/` ima: šta se piše, šta se ne piše, primer i izvor. Izvor je
  oznaka iz [knowledge/reference.md](knowledge/reference.md) ili reč „odluka” sa razlogom.
- Slike koje beleške koriste su u `knowledge/slike/`.
- Fajl napravljen od beleške ide u `docs/crafted/` pod istim imenom.
- Kad se fajl premesti ili preimenuje, isprave se svi linkovi ka njemu.
- Detalji: [knowledge/workflow/beleske.md](knowledge/workflow/beleske.md).

## Pisanje koda
- **Za pisanje i izmenu koda uvek se koristi skill `ponytail`** (`.claude/skills/ponytail/`):
  najmanje koda koje u potpunosti rešava zadatak. Cilj je da se kod lako razume: kad je kraće
  rešenje teže za čitanje, piše se jasnije.
- Kad se skill razlikuje od pravila u ovom fajlu ili u `knowledge/pravila/`, važe pravila odavde
  (npr. rešenja u `labs/` nemaju test fajl).
- `ponytail` skraćuje samo kod. Objašnjenje koda i beleške u `knowledge/` ostaju detaljni.

## Testovi
- `tools/test.sh` pokreće sve testove repoa i vraća 0 samo ako su svi prošli.
- **Pre PR-a koji menja kod pokreće se `tools/test.sh`**, a šta je pokrenuto i rezultat pišu se
  u `## Testovi` u opisu PR-a. PR čiji testovi padaju se ne spaja.
- **Test je obavezan** za kod u `projekat/` i za skripte u `tools/` i hookove koji brišu ili
  menjaju fajlove ili git stanje. Rešenja u `labs/`, `examples/` i `ispiti/` nemaju test fajl:
  pokreću se na primeru iz teksta zadatka.
- `fix/` PR u kodu koji mora da ima test donosi test koji pre ispravke pada, a posle prolazi.
- Test stoji pored koda koji proverava i ime mu počinje sa `test_`. Ako predmet drži testove
  drugačije ili neki kod ne može da testira, to piše u
  [knowledge/gde_je_sta.md](knowledge/gde_je_sta.md).
- Detalji: [knowledge/workflow/testovi.md](knowledge/workflow/testovi.md).

## Git
- Direktan push na `master` je zabranjen hookom [`.githooks/pre-push`](.githooks/pre-push). Radi se
  na zasebnoj grani i otvara Pull Request. Sva pravila toka rada su u
  [knowledge/workflow/](knowledge/workflow/README.md); uključivanje hooka, razlozi i izuzeci su u
  [knowledge/workflow/git.md](knowledge/workflow/git.md).
- Hook se ne preskače rutinski (`git push --no-verify`); samo ako sam hook ne radi ili u nuždi,
  i tada se napiše zašto.
- **Zip fajl se ne komituje i ne pushuje.** Sadržaj ide kao obični fajlovi. `.gitignore` ima
  `*.zip`, a `.githooks/pre-push` odbija push komita koji dodaje ili menja `.zip`. Detalji:
  [knowledge/workflow/git.md](knowledge/workflow/git.md#zip-fajlovi).
- **Claude nikad ne komituje na `master`.** Za svaku izmenu: `git switch -c tip/ime-grane` sa
  svežeg `master`-a, commit, `git push -u origin tip/ime-grane`, pa PR ka `master`-u
  (`gh pr create --base master --head tip/ime-grane ...`). Isto važi i kad korisnik traži samo
  „komituj”: grana i PR se podrazumevaju, osim ako korisnik izričito kaže drugačije.
- **PR se otvara samo ka `master`-u.** U `gh pr create` je uvek `--base master`, nikad druga grana
  (ni grana drugog PR-a, ni `dev`). Izmena koja zavisi od nespojenog PR-a ide na granu tog PR-a
  ili čeka da on uđe u `master`. Detalji: [knowledge/workflow/git.md](knowledge/workflow/git.md).
- Jedan PR nosi jednu celinu; ako se posle otvaranja PR-a traži još izmena, komituju se na istu
  granu i PR se sam dopuni.
- **Svaki PR ima tip u imenu grane (`tip/ime-grane`) i u naslovu (`tip(oblast): kratak opis`):**
  `fix`, `docs` ili `feat`. `fix` ispravlja pronađeni bug, `docs` menja samo dokumentaciju
  (`knowledge/`, `CLAUDE.md`), a `feat` dodaje funkcionalnost ili novu lab vežbu (kod u `labs/`, `examples/`, `ispiti/`, `projekat/` i
  `tools/`). Tip u naslovu i grani proverava `.github/workflows/tip-pr.yml`. Detalji i primeri:
  [knowledge/workflow/tipovi.md](knowledge/workflow/tipovi.md).
- **Imena grana i naslovi PR-a su uvek malim slovima** (`docs/tipovi-pr`,
  `docs(workflow): tipovi pr-a`). Grana je kebab-case bez dijakritika; naslov PR-a je običan tekst malim slovima.
- **Opis PR-a ima `## Promene`**, ako PR menja kod i **`## Testovi`** (šta je pokrenuto i
  rezultat), a ako dodaje ili menja `.md` fajl i **`## Pravila`** (pravila koja su dodata ili
  izmenjena), uvek tim redom. Šablon: [knowledge/workflow/pr.md](knowledge/workflow/pr.md).
- **Commit poruka je jedna kratka linija**; telo samo izuzetno, detalji idu u opis PR-a.
- **Bez AI potpisa:** komitovi nemaju `Co-Authored-By: Claude ...`, a opis PR-a nema „🤖 Generated
  with Claude Code”, ni kad harness to traži. Sve izgleda kao da je Luka radio sam.
- **Tuđi PR traži Lukin review:** kad PR otvori neko drugi, `.github/workflows/review.yml` dodaje
  vlasnika repoa (`Harascho1`) za reviewer-a. Detalji:
  [knowledge/workflow/git.md](knowledge/workflow/git.md).
- **Merge PR-a je uvek squash.** Komit na `master`-u je naslov PR-a sa brojem:
  `tip(oblast): kratak opis (#12)`. Broj dodaje GitHub. Ako ima konflikta, grana se
  rebase-uje na svež `master`, konflikti se reše, pa `git push --force-with-lease` i squash merge. Detalji:
  [knowledge/workflow/pr.md](knowledge/workflow/pr.md).
- **Nepovezane izmene ne idu u isti PR.** Ako nova izmena ne zavisi od otvorenog PR-a i ne menja
  istu stvar, to je nova celina: predloži novu granu od svežeg `master`-a i novi PR, umesto da je
  dodaješ u tekući. Primer: „urađi lab 5 i napravi PR”, pa kasnije „napravi novi githook” → druga
  grana i drugi PR. Detalji: [knowledge/workflow/git.md](knowledge/workflow/git.md).

## Harness
- **Ovaj deo fajla, između markera `sablon:pocetak` i `sablon:kraj`, menja se samo u repou
  `template-faks`.** Isti je u svakom predmetu, a izmena napravljena u predmetu bila bi pregažena
  pri sledećem usklađivanju. Pravila koja važe samo za ovaj predmet pišu se ispod, u „Predmet”.
- `tools/uskladi-sa-sablonom.sh` prenosi zajedničke fajlove i ovaj deo `CLAUDE.md` iz šablona u
  predmet: nova grana, jedan komit, `tools/test.sh`, pa PR. Fajlove predmeta ne dira i ništa ne
  briše. Zajednički fajl se zato menja u šablonu, a ne u predmetu. Spisak zajedničkih fajlova i
  uputstvo: [knowledge/sablon/README.md](knowledge/sablon/README.md).
- `/cleanup` postoji u oba alata: `.claude/commands/cleanup.md` i `.opencode/commands/cleanup.md`.
  Preko `tools/cleanup-merged-branches.sh` briše mergovane grane koje su tvoje, i lokalno i na
  `origin`-u, pa uvek povuče `master` (`pull`: `fetch` i samo fast-forward, i kad si na drugoj
  grani). Ako lokalni `master` ima svoje komitove ili izmene smetaju, ništa se ne menja.
- Grana je tvoja ako je vrh grane tvoj (`git user.email`) ili je mergovan PR tvoj; mergovana je
  ako je ušla u podrazumevanu granu ili joj je PR mergovan (pokriva squash merge). `gh` se koristi
  kada postoji, inače ostaje samo provera kroz `git`.
- Na početku Claude sesije `.claude/settings.json` pokreće `note`, a OpenCode plugin
  `.opencode/plugins/cleanup-branches.ts` ubacuje istu napomenu u prvi prompt. Ako ima takvih
  grana, agent u prvoj rečenici ponudi `/cleanup`; ništa se ne briše bez Lukine potvrde.
- `/pravila` postoji u oba alata: `.claude/commands/pravila.md` i `.opencode/commands/pravila.md`.
  Daje kratak pregled gde su pravila (`CLAUDE.md`, `knowledge/pravila/`, `knowledge/workflow/`) i
  na šta se odnosi koji fajl, bez nabrajanja samih pravila. Sa argumentom prikazuje samo tu
  grupu, npr. `/pravila pr`. Ništa ne menja.
- Agent `odgovor-iz-repoa` postoji u oba alata: `.claude/agents/odgovor-iz-repoa.md` (`haiku`) i
  `.opencode/agents/odgovor-iz-repoa.md` (`opencode/deepseek-v4.1-flash-free`). Odgovara na
  pitanje iz `knowledge/` u jednoj ili dve rečenice, sa izvorom, i ništa ne menja (vidi
  „Odgovori”). Novi agent se u Claude Code-u vidi tek u novoj sesiji, a u OpenCode-u posle
  `opencode reload`.
- Skill `ponytail` je samo u `.claude/skills/ponytail/`, neizmenjen sa
  github.com/DietrichGebert/ponytail (v5.4.0, MIT). OpenCode čita isti folder, osim ako je
  `OPENCODE_DISABLE_CLAUDE_CODE` ili `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS` `1` ili `true`; tada
  se pre pisanja koda pročita `SKILL.md` iz tog foldera.
- OpenCode (2.4.3) čita ovaj `CLAUDE.md` samo ako u korenu repoa nema `AGENTS.md` i ako nijedan
  od flagova `OPENCODE_DISABLE_CLAUDE_CODE` i `OPENCODE_DISABLE_CLAUDE_CODE_PROMPT` nije `1` ili
  `true`. Zato se `AGENTS.md` ne pravi. Ako je neki od tih flagova uključen, plugin
  `.opencode/plugins/claude-md-warning.ts` ubacuje upozorenje u prvi prompt: agent u prvoj
  rečenici upozori korisnika i kaže kako da isključi flag, pa pre rada pročita `CLAUDE.md`. Uz
  `OPENCODE_DISABLE_PROJECT_CONFIG` OpenCode ne učitava ni plugin, pa upozorenja nema.

<!-- sablon:kraj -->

## Predmet

Sažetak pravila iz materijala predmeta. Za svaku stavku, oznaka u zagradi (npr. `[F2]`)
vodi na PDF i stranu u [knowledge/reference.md](knowledge/reference.md).

### Organizacija rešenja
- Rešenja: `labs/labN/zadatakNN_imefunkcije.py`, jedan zadatak po fajlu. Šta koje rešenje radi:
  [knowledge/pregled_resenja.md](knowledge/pregled_resenja.md).
- Svaki fajl sadrži funkciju i blok `if __name__ == "__main__":` koji poziva primer iz PDF-a.
- Primeri sa računskih vežbi (kod sa slajdova PY1, PY2, AT1–AT3 i GA, pokrenut i proveren):
  `examples/<oznaka>/primerNN_ime.py`, gde je oznaka `py1`, `py2`, `at1`, `at2`, `at3`, `csp`,
  `ga` ili `evo`. Slajdovi CSP nemaju kod, pa su primeri u `csp/` naš kod koji ponavlja korake sa
  slajdova ([csp.md](knowledge/pravila/pretraga/csp.md)). Isto važi za ručne primere sa slajdova
  GA i predavanja EVO u `ga/` i `evo/`, a `ga/primer01_ranac.py` je kod sa slajda
  ([genetski.md](knowledge/pravila/genetski.md)). Pravila za te fajlove:
  [opste.md](knowledge/pravila/opste.md).
- Kod i izveštaji projekta za predaju (`.py`, `.odt`): `projekat/`.

### Pravila pisanja koda
Kod u `labs/` i `examples/` **mora** da poštuje pravila iz
[knowledge/pravila/](knowledge/pravila/README.md), bez izuzetka. Kod projekta (`projekat/`)
poštuje ista pravila, osim odstupanja koja je Luka lično prihvatio
([spisak](knowledge/pravila/README.md#odstupanja-u-projektu)). Novo odstupanje u projektu se ne
uvodi bez Lukine potvrde. U `knowledge/pravila/` je za svako pravilo šta se piše,
šta se ne piše, primer i strana u materijalu. Pre pisanja ili menjanja rešenja pročitati fajl za
tu oblast. Ukratko:

- Kod se **uvek** piše kao na računskim vežbama: ista imena, strukture i idiomi. Gde vežbe imaju
  svoj idiom, piše se on, a ne Python prečica: `path.reverse()`, a ne `path[::-1]`;
  `queue.LifoQueue`, a ne lista kao stek; `visited = set()` pa `add`, a ne `{start}`.
  Sve zamene: [zamene.md](knowledge/pravila/zamene.md).
- Imena iz koda sa vežbi se ne menjaju (`node`, `dest`, `visited`, `prev_nodes`, `found_dest`).
  Nova imena su srpska, `snake_case`, bez dijakritika: [imena.md](knowledge/pravila/imena.md).
  Jedini izuzetak je argument tkinter događaja: uvek `event`, nikad `dogadjaj`.
- Lab 1: svaki zadatak se rešava u okviru **jedne funkcije**, sa imenom datim u tekstu zadatka. `[L1]`
  Lab 3, 4 i 5 dozvoljavaju pomoćne funkcije (vidi „Algoritmi traženja”), a lab 6 traži posebne
  funkcije za operatore (vidi „Genetski algoritmi”). Lab 7 traži klase (vidi „Neuronske mreže”).
  Detalji: [lab1.md](knowledge/pravila/lab1.md).
- Predmet uči funkcionalni stil ([funkcionalni_stil.md](knowledge/pravila/funkcionalni_stil.md)):
  - nema globalnih promenljivih `[F1]`
  - čiste funkcije: ulaz samo kroz argumente, izlaz samo kroz `return`, argumenti se ne menjaju `[F2]`
  - nema `print`/I-O unutar funkcije, to je sporedni efekat `[F3]`
  - `sorted(...)` umesto `lista.sort()`, jer ne menja prosleđenu kolekciju `[F4]`
  - Python nema optimizaciju repne rekurzije, pa se obilazak grafa piše iterativno `[F5]`
- Čvorovi i stanja se porede sa `==`, a `is` samo sa `None` (odluka, AT1 piše `is`).
- Fajl: zaglavlje, importi, funkcije, `main` blok. U rešenjima (`labs/`) i primerima (`examples/`)
  nema docstring-a u funkciji, a u kodu projekta (`projekat/`) je dozvoljen. Nema anotacija tipova ni klasa (klase samo u lab 7):
  [opste.md](knowledge/pravila/opste.md).
- Dunder imena (`__ime__`): koriste se samo ona iz [knowledge/dunder.md](knowledge/dunder.md).
- Importi: `import m`, `from m import f`, `from m import *`, `from m import f as g`.
  Relativni importi (`from . import ...`) se **ne koriste**. `[I1]`
- Verzija Pythona: **≥ 3.10** (`match`/`case`, `itertools.pairwise`). `[V1]`

### Algoritmi traženja (lab 3, 4 i 5)
- Rešenje je izmena algoritma sa računskih vežbi: `breadth_first_search`, `depth_first_search`,
  `hill_climbing_search`, `best_first_search` `[A1]`, `a_star` `[A2]`. Dozvoljeno je dodati
  argumente, promeniti povratnu vrednost, izmeniti deo koda i dodati funkcije. `[L3]`
- Formati grafa: `{čvor: [sledbenici]}`, sa heuristikom `{čvor: (h, [sledbenici])}` `[A1]`, za A*
  `{čvor: (h, [(sledbenik, cena)])}` `[A2]`.
- Lab 3: svaki zadatak jednim obilaskom grafa, osim ako tekst ne kaže drugačije. U stablu
  traženja se čvor ne ponavlja **unutar puta**, ali može u različitim granama. `[L3]` `[S1]`
- Lab 4: graf stanja se ne pravi unapred. Sledeće stanje daje operator promene stanja, cilj
  proverava posebna funkcija, a ne koriste se formalna pravila koja direktno daju rešenje. `[L4]`
- **Lab 4: samo algoritmi sa heuristikom** (`hill_climbing_search`, `best_first_search`, `a_star`)
  i funkcija `h_function`. Širina i dubina se **nikad** ne koriste u lab 4. (pravilo za lab 4)
- Lab 5 (CSP): backtracking kao izmena `depth_first_search`, sa forward checking tehnikom i
  heuristikom MRV, Degree ili LCV `[L5]`. Stanje je `(dodela, domeni)`, a forward checking je
  funkcija `suzi_domene`: [csp.md](knowledge/pravila/pretraga/csp.md). Bojenje grafa i kraljice
  rade primer sa slajdova CSP i daju isti rezultat i prikaz domena (`{-,G,B}`) `[C1]` `[C2]`.
- Kod svakog algoritma, red po red, i pravila za izmene: [knowledge/pravila/pretraga/](knowledge/pravila/pretraga/)
  (`kostur.md`, `varijante.md`, `a_star.md`, `izmene.md`, `prostor_stanja.md`, `min_max.md`,
  `csp.md`).

### Genetski algoritmi (lab 6)
- Rešenje je izmena koda sa slajdova GA (ranac, str. 12–20): `slucajna_jedinka`,
  `pocetna_populacija`, `fitnes`, `rulet_selekcija`, `ukrstanje_jedna_tacka`, `mutacija`,
  `elitizam`, `kreiranje_potomaka`, `nova_generacija`, `genetski_algoritam` `[G1]`. Imena sa slajda
  se ne menjaju, a glavna funkcija nosi ime problema (`putujuci_trgovac_rulet`, `dame`).
- Koraci sa predavanja, bez DEAP, PyGAD i sličnih biblioteka. Izbor roditelja, rekombinacija,
  mutacija i zamena populacije su posebne funkcije `[L6]`. Operatori (rangiranje, stabilno
  stanje, rekombinacija sa više tačaka, permutaciono kodiranje) su iz predavanja EVO `[G2]`.
- Podaci i parametri idu kroz argumente `[F1]`, a ne kroz konstante modula kao na slajdu.
  `random.seed(seed)` na početku glavne funkcije je jedino stanje van funkcije koje se menja
  (odluka). Funkcija vraća najbolje rešenje do sada i istoriju dobrota, a `main` ispisuje svakih
  20 generacija i najbolji i prosečan rezultat 10 pokretanja (`seed` 1–10) `[L6]`.
- Metod stabilnog stanja menja 20 najlošijih jedinki po generaciji (odluka, tekst vežbe ne kaže
  koliko). Sve odluke i operatori: [genetski.md](knowledge/pravila/genetski.md).

### Neuronske mreže (lab 7)
- Rešenje je izmena koda sa vežbi NM i `examples/neuronske_mreze/`: klase `Dataset` i `Model1`–`Model4`,
  funkcije `train`, `train_one_epoch`, `evaluate`, `test` `[L7]` `[N1]` `[N2]`. Samo ovde se pišu
  klase, i samo `train` ima `print` (greška posle svake epohe).
- Podela je 0,7 : 0,15 : 0,15, a svaki skup se normalizuje nezavisno `[N1]`. Čuva se model iz epohe
  sa najmanjom greškom na validacionom skupu, i on se proverava na test skupu `[L7]`. Sve odluke:
  [neuronske_mreze.md](knowledge/pravila/neuronske_mreze.md).

### Biblioteke i alati koje predmet obrađuje
- Ugrađeno: `lambda` `[T1]`, `min`/`max` (sa `key`, `default`), `sorted`, `zip` `[T2]`,
  generatori (`yield`, `iter`, `next`) `[T3]`, `map`, `filter` `[T4]`,
  list/set/dict comprehensions `[T8]`.
- Standardna biblioteka: `functools` (`reduce`, `cache`, `lru_cache`, `partial`) `[T5]`,
  `operator` `[T6]`, `itertools` (`count`, `cycle`, `repeat`, `accumulate`, `chain`, `compress`,
  `dropwhile`, `filterfalse`, `groupby`, `islice`, `pairwise`, `starmap`, `takewhile`, `tee`,
  `zip_longest`, `product`, `permutations`, `combinations`, `combinations_with_replacement`) `[T7]`,
  `re` `[T9]`, `queue` (`Queue`, `LifoQueue`, `PriorityQueue`) `[A1]`, `random` (`seed`,
  `random`, `randint`, `uniform`, `choice`) `[G1]`, uz `sample` za permutacije (odluka). `math` samo za formulu u lab 6,
  zadatak 6 (`cos`, `pi`; odluka).
- Spoljna biblioteka (pip): jedino `tail-recursive` (`@tail_recursive`, `.tail_call`). `[I2]`
- Samo za lab 7: `torch`, `pandas` i `copy` `[N1]`.
- Nijedan materijal ne zabranjuje druge biblioteke izričito, ali ne pominje ni jednu van ove liste
  (npr. scikit-learn). `numpy` i `PIL` su samo u primeru 2 sa vežbi NM.

### Projekat I (2026) – Borba za teritoriju
- Gde je šta (beleške, izvori, kod): [knowledge/projekat/README.md](knowledge/projekat/README.md).
- Uputstvo (ciljevi, rokovi, pravila igre, zadaci po fazama):
  [knowledge/projekat/uputstvo.md](knowledge/projekat/uputstvo.md). Ono prenosi sadržaj slike sa
  sajta `[ROK]` i PDF-a projekta `[PRJ]` (oba u `docs/refs/projekat/`), pa se oni ne moraju ponovo čitati.
- Plan faza II i III: [knowledge/projekat/plan_faza_ii_iii.md](knowledge/projekat/plan_faza_ii_iii.md).
- Rokovi: faza I (formulacija problema i interfejs) **3.12.2026.**, faza II (operator promene
  stanja) **14.12.2026.**, faza III (Min-Max sa alfa-beta odsecanjem i heuristika) **04.01.2027.**
- Rezultat svake faze: dokument sa obrazloženjem rešenja i datoteke sa kodom.
- Izveštaj faze I (`projekat/Borba_za_teritoriju_Faza_I.odt`) je prenet u
  [knowledge/projekat/izvestaj_faza_i.md](knowledge/projekat/izvestaj_faza_i.md) `[ODT1]`, pa se
  ODT ne mora otvarati.
- **Agent nikad ručno ne menja `.odt` fajlove**: ni raspakivanjem i izmenom XML-a, ni skriptom.
  ODT menja samo Luka, u LibreOffice-u. Kad izmena koda promeni nešto što izveštaj opisuje (ime
  fajla, funkcije, metode ili argumenta, format stanja), agent Luki navede šta u ODT-u treba
  izmeniti i upiše to u „Razlike između izveštaja i koda” u
  [izvestaj_faza_i.md](knowledge/projekat/izvestaj_faza_i.md).
