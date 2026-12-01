# Moguća pitanja za odbranu – lab vežbe 3 i 4

Pitanja su podeljena u sedam delova:

1. algoritmi sa računskih vežbi,
2. detalji koda i Pythona,
3. lab 3, opšta pitanja,
4. lab 3, po zadacima,
5. lab 4, opšta pitanja,
6. lab 4, po zadacima,
7. izmene koje asistent može da traži na odbrani.

Odgovor je sakriven ispod „Odgovor”, pa prvo odgovori sam. Odgovori se odnose na rešenja u
[`examples/lab3`](../examples/lab3) i [`examples/lab4`](../examples/lab4). Protivprimeri u
odgovorima su provereni pokretanjem tih rešenja.

---

## 1. Algoritmi sa računskih vežbi

**1.1. Po čemu se u kodu sa vežbi razlikuju `breadth_first_search` i `depth_first_search`?**

<details><summary>Odgovor</summary>

Razlikuju se samo po strukturi koja čuva čvorove za obradu. BFS koristi `queue.Queue` (FIFO, red), a
DFS `queue.LifoQueue` (LIFO, stek). Ostatak koda je isti: `visited`, `prev_nodes`, `found_dest` i
sastavljanje puta unazad. DFS još dodaje sledbenike u obrnutom redosledu (`reversed`).

</details>

**1.2. Zašto DFS sa vežbi prolazi kroz `reversed(graph[node])`?**

<details><summary>Odgovor</summary>

Stek prvo vraća ono što je poslednje stavljeno. Bez `reversed` bi se prvo obradio poslednji
sledbenik, pa bi obilazak išao zdesna nalevo. Sa `reversed` na vrhu steka je prvi sledbenik, pa
obilazak ide sleva nadesno, kao na ilustraciji sa vežbi.

</details>

**1.3. Kompletnost, optimalnost i složenost traženja po širini?**

<details><summary>Odgovor</summary>

- Kompletan je ako je faktor grananja b konačan.
- Optimalan je kad svaki korak košta isto (npr. 1). Tada nalazi najplići cilj.
- Vreme i prostor su O(b^(d+1)), gde je d dubina rešenja. Glavni problem je memorija, jer se čuva
  ceo nivo.

</details>

**1.4. Kompletnost, optimalnost i složenost traženja po dubini?**

<details><summary>Odgovor</summary>

- Nije kompletan u beskonačnim prostorima ili kad se ne izbegavaju petlje. Na konačnom grafu sa
  izbegavanjem ponavljanja jeste kompletan.
- Nije optimalan.
- Vreme je O(b^m), gde je m najveća dubina, a prostor O(b·m), dakle linearan. To je njegova glavna
  prednost.

</details>

**1.5. Čemu služi `prev_nodes` i kako se iz njega dobija put?**

<details><summary>Odgovor</summary>

To je rečnik čvor → prethodnik, tj. čvor iz koga je čvor otkriven. Polazni čvor ima prethodnika
`None`. Put se sastavlja od cilja unazad, praćenjem prethodnika dok se ne dođe do `None`. Na kraju se
lista obrne.

</details>

**1.6. Zašto BFS proverava cilj kad čvor *otkrije*, a A* tek kad čvor *izabere za obradu*?**

<details><summary>Odgovor</summary>

Kod BFS-a svaki korak košta 1. Kad se čvor prvi put otkrije, to je već najkraćim putem, pa raniji
prekid ne kvari optimalnost, a štedi obradu celog nivoa.

Kod A* cene grana se razlikuju, pa se do cilja kasnije može naći jeftiniji put. Tek kad cilj ima
najmanje f od svih čvorova za obradu, sigurno je da jeftiniji put ne postoji (uz dopustivu
heuristiku).

</details>

**1.7. Po čemu se razlikuju planinarenje (`hill_climbing_search`) i prvo-najbolji (`best_first_search`)?**

<details><summary>Odgovor</summary>

- **Planinarenje** uređuje samo sledbenike tekućeg čvora po heuristici i stavlja ih na stek, tako da
  je najbolji na vrhu. Izbor je lokalan, pa je to DFS vođen heuristikom.
- **Prvo-najbolji** drži sve kandidate u jednom redu sa prioritetom (`queue.PriorityQueue`). Uvek
  bira globalno najbolji čvor po h, bez obzira iz koje grane potiče.

</details>

**1.8. Zašto planinarenje sortira sledbenike sa `reverse=True`?**

<details><summary>Odgovor</summary>

Lista se sortira opadajuće po h i tim redom stavlja na stek. Poslednji stavljen ima najmanje h, pa
je na vrhu i prvi se obrađuje.

</details>

**1.9. Da li prvo-najbolji nalazi optimalan put?**

<details><summary>Odgovor</summary>

Ne. Gleda samo procenu do cilja h, a ne i već pređeni put g. Zato može da izabere put koji deluje
blizu cilja, a ukupno je skuplji.

</details>

**1.10. Šta je A* i po čemu bira čvor?**

<details><summary>Odgovor</summary>

A* bira iz skupa za obradu čvor sa najmanjim f(n) = g(n) + h(n). g je stvarna cena puta od starta
do n, a h procena cene od n do cilja. Kombinuje uniformnu cenu (g) i prvo-najbolji (h).

</details>

**1.11. Kad A* garantuje optimalno rešenje? Šta je dopustiva, a šta konzistentna heuristika?**

<details><summary>Odgovor</summary>

- **Dopustiva** heuristika nikad ne precenjuje: h(n) ≤ h\*(n), gde je h\* stvarna najmanja cena do
  cilja. Važi i h(G) = 0. Uz dopustivu heuristiku A* nalazi optimalan put.
- **Konzistentna** heuristika zadovoljava h(n) ≤ c(n, m) + h(m) za svaku granu n → m. Tada se
  obrađen čvor nikad ne vraća na obradu.

</details>

**1.12. Čemu služi deo a_star koji vraća čvor iz `closed_set` u `open_set` (na slajdu označen sa `!!!`)?**

<details><summary>Odgovor</summary>

Ako se do već obrađenog čvora nađe jeftiniji put, ažuriraju se `g` i prethodnik, a čvor se vraća na
obradu. Tako se nova, manja cena prenosi i na njegove potomke. To se dešava samo kad heuristika nije
konzistentna.

</details>

**1.13. Šta radi A* ako je h = 0 za sve čvorove? A ako je h tačna (h = h\*)?**

<details><summary>Odgovor</summary>

- h = 0: f = g, pa je A* isto što i traženje sa uniformnom cenom (Dijkstra).
- h = h\*: A* ide pravo ka cilju i obrađuje samo čvorove na optimalnom putu (ako nema jednakih f).
  Takve heuristike prave zadaci 4, 7, 17 i 20 iz lab 3.

</details>

**1.14. Šta je traženje sa uniformnom cenom?**

<details><summary>Odgovor</summary>

To je traženje po širini u kome se iz reda ne uzima najstariji čvor, nego čvor sa najmanjom cenom
puta g(n). Red je zato red sa prioritetom. Optimalno je ako cene grana nisu negativne. Koristi se u
lab 3, zadaci 17 i 20.

</details>

**1.15. Šta je grananje i ograničavanje (Branch and Bound)?**

<details><summary>Odgovor</summary>

Lista ne čuva čvorove, nego cele puteve. Uzima se prvi put i produžava ka svim susedima, putevi sa
petljom se odbacuju, a lista se sortira po ceni. Ideja „lista puteva umesto čvorova” je iskorišćena u
lab 3 (zadaci 1, 6, 9, 10, 12).

</details>

**1.16. Šta je bidirekciono traženje i zašto je brže?**

<details><summary>Odgovor</summary>

Pokreću se dve pretrage, jedna od starta i jedna od cilja, i zaustavljaju se kad se sretnu. Svaka
ide do dubine oko d/2, pa je posao oko 2·b^(d/2), što je mnogo manje od b^d. Uslov je da se od cilja
može ići unazad (neusmeren graf ili poznati prethodnici) i da je cilj konkretan čvor, a ne uslov.

</details>

**1.17. Šta je iterativno produbljivanje?**

<details><summary>Odgovor</summary>

To je DFS sa ograničenjem dubine koji se ponavlja za granice 0, 1, 2, … dok se ne nađe rešenje.
Memorija je kao kod DFS-a, O(b·d). Kompletan je i optimalan (za jediničnu cenu) kao BFS. Gornji
nivoi se obilaze više puta, ali to malo košta jer je najviše čvorova na poslednjem nivou.

</details>

**1.18. Koja je razlika između prostora stanja i stabla traženja?**

<details><summary>Odgovor</summary>

Prostor stanja je graf svih stanja i prelaza. Stablo traženja se pravi dinamički, od početnog stanja,
i svaki njegov put odgovara jednom putu u grafu. Isto stanje se zato može pojaviti u više grana
stabla. Na predavanju piše: „prostor traženja i stablo traženja se razlikuju!”

</details>

---

## 2. Detalji koda i Pythona

**2.1. Kod sa vežbi piše `if dest is end:`. Zašto je to problem?**

<details><summary>Odgovor</summary>

`is` poredi da li su dva objekta isti objekat, a ne da li su jednaki. Za kratke stringove radi
slučajno, jer ih Python čuva kao jedan objekat. Za tuple stanja iz lab 4 dva jednaka stanja su
različiti objekti, pa `is` vraća `False` i cilj se nikad ne pronađe. Zato rešenja koriste `==` ili
funkciju `cilj`.

</details>

**2.2. a_star sa vežbi počinje sa `open_set = set(start)`. Šta tu nije u redu?**

<details><summary>Odgovor</summary>

`set(x)` pravi skup *elemenata* od x. `set("A")` daje `{'A'}` i zato primer radi, ali `set("AB")`
daje `{'A', 'B'}`, a `set((3, 2, 3))` daje `{2, 3}`. Ispravno je `open_set = set()`, pa
`open_set.add(start)`, kao u a_star za problem konja (AT2, str. 30). Tako rade i rešenja u lab 4.

</details>

**2.3. Obični BFS pravi `queue.Queue(len(graph))`, a BFS nad putevima (lab 3, zadaci 1, 6, 9, 10) `queue.Queue()`. Zašto?**

<details><summary>Odgovor</summary>

Argument je najveći broj elemenata u redu. Uz `visited` svaki čvor ulazi u red najviše jednom, pa ih
nikad nema više od `len(graph)`. Puteva u redu može biti mnogo više od broja čvorova. `put` na pun
red čeka da neko isprazni red, a pošto druge niti nema, program se zaglavi zauvek. Isto važi za
`PriorityQueue` u lab 3 (zadaci 17, 20) i lab 4 (zadatak 2), gde isti čvor može više puta da uđe u red.

</details>

**2.4. Zašto `path + [dest]`, a ne `path.append(dest)`?**

<details><summary>Odgovor</summary>

`append` menja postojeću listu. Svi sledbenici dele isti roditeljski put, pa bi svi dobili sve nove
čvorove. `+` pravi novu listu, a stari put ostaje nepromenjen. To je i pravilo čistih funkcija:
podaci se ne menjaju, prave se novi.

</details>

**2.5. Zašto su stanja u lab 4 `tuple`, `str` ili `frozenset`, a ne `list` ili `set`?**

<details><summary>Odgovor</summary>

Stanja se stavljaju u `visited` (skup) i koriste kao ključevi u `prev_nodes` i `g` (rečnici). Za to
moraju imati heš, a imaju ga samo nepromenljivi tipovi. `list`, `set` i `dict` su promenljivi i nemaju
ga.

</details>

**2.6. Kako `PriorityQueue` poredi elemente `(f, stanje)` kad je f isto?**

<details><summary>Odgovor</summary>

Tuple se porede redom po elementima. Kad su f jednaki, porede se stanja, pa ona moraju biti uporediva
(tuple i string jesu, rečnik nije). Dobra strana je da je izbor uvek isti, pa i rezultat.

</details>

**2.7. Zašto a_star u lab 4 u petlji za izbor čvora poredi parove `(g + h, stanje)`, a ne samo f?**

<details><summary>Odgovor</summary>

Skup nema redosled. Kad više stanja ima isto f, petlja sa vežbi zadržava ono na koje prvo naiđe, a
to zavisi od heševa. Rezultat bi mogao da se razlikuje između pokretanja. Drugi član para, samo
stanje, bira uvek isto.

</details>

**2.8. Zašto lab 3, zadaci 2, 16 i 19, koriste `frozenset` i `|` za zabranjene čvorove?**

<details><summary>Odgovor</summary>

`frozenset` se ne može promeniti, a `a | b` pravi nov skup i ne menja stari. Argument prosleđen
pretrazi zato ostaje isti, kako traže čiste funkcije.

</details>

**2.9. Zašto lab 3, zadaci 13 i 14, koriste stek (`queue.LifoQueue`), a ne rekurzivni DFS?**

<details><summary>Odgovor</summary>

Python nema optimizaciju repne rekurzije, pa je dubina rekurzije ograničena (podrazumevano oko 1000
poziva). Na dugačkom putu rekurzivni DFS pada sa `RecursionError`. `depth_first_search` sa vežbi je
takođe iterativan, sa `queue.LifoQueue`.

</details>

**2.10. Šta su oznake `(čvor, None)` i `(roditelj, čvor, True)` na steku u lab 3, zadaci 13 i 14?**

<details><summary>Odgovor</summary>

Kad se uđe u čvor, na stek se prvo stavlja oznaka, pa grane ka sledbenicima. Stek je LIFO, pa se
oznaka skida tek kad su obrađene sve te grane i sve ispod njih. Tada je čvor završen: u zadatku 13
izlazi iz `na_putu`, a u zadatku 14 prenosi `najmanji` roditelju. Oznaka u zadatku 13 radi zato što
nijedan čvor nije `None`.

</details>

**2.11. Gde se koristi `itertools.pairwise` i šta vraća?**

<details><summary>Odgovor</summary>

Vraća susedne parove: `pairwise([a, b, c])` daje `(a, b), (b, c)`. U lab 3, zadatak 2, to su grane
pronađenog puta. U lab 4, zadatak 5, to su susedne kuglice, da bi se izbrojale promene boje. Postoji
od Pythona 3.10.

</details>

**2.12. Funkcije prave lokalni `set()` i menjaju ga. Da li su i dalje čiste?**

<details><summary>Odgovor</summary>

Jesu. Čista funkcija ne menja argumente ni globalno stanje i nema ulaz/izlaz. Lokalne strukture
napravljene unutar funkcije smeju da se menjaju, jer se te promene ne vide spolja. `print` je samo u
bloku `if __name__ == "__main__":`.

</details>

---

## 3. Lab 3 – opšta pitanja

**3.1. Kako tekst vežbe definiše stablo traženja i kako se to razlikuje od BFS-a sa `visited`?**

<details><summary>Odgovor</summary>

Svaki put u stablu odgovara jednom putu u grafu, a unutar puta se čvor ne ponavlja. Isti čvor grafa
se može pojaviti u više grana stabla. Zato se umesto globalnog `visited` proverava `dest not in path`,
a red čuva cele puteve. BFS sa `visited` pravi stablo najkraćih puteva, u kome je svaki čvor tačno
jednom.

</details>

**3.2. Koliko košta red puteva umesto reda čvorova?**

<details><summary>Odgovor</summary>

Broj prostih puteva može da raste eksponencijalno sa veličinom grafa, pa i vreme i memorija rastu
eksponencijalno. Za male grafove iz zadataka to nije problem.

</details>

**3.3. Šta znači „sve probleme rešiti u okviru jednog obilaska grafa”?**

<details><summary>Odgovor</summary>

Prilagođeni algoritam obilaska poziva se jednom, a ne npr. za svaki čvor ili par čvorova. Izuzeci
navedeni u tekstu:

- zadaci 2 i 5: dozvoljeno više poziva,
- zadaci 7, 16, 19 i 20: najviše dva poziva.

</details>

**3.4. Šta su disjunktni putevi, a šta disjunktni podgrafovi?**

<details><summary>Odgovor</summary>

- Disjunktni putevi nemaju zajedničkih čvorova, osim eventualno početnog i krajnjeg.
- Disjunktni podgrafovi nemaju nijednu granu između čvora jednog i čvora drugog podgrafa. To su
  komponente povezanosti.

</details>

**3.5. Kad si koristio BFS, kad DFS, a kad red sa prioritetom?**

<details><summary>Odgovor</summary>

| Algoritam | Zadaci | Razlog |
|---|---|---|
| BFS | 3, 4, 7, 8, 10, 16, 18, 19 | najkraće udaljenosti ili najkraći put (broj grana) |
| BFS nad putevima | 1, 6, 9, 10 | rad po nivoima, svi prosti putevi |
| BFS bez cilja | 5, 11, 15 | samo obilazak (komponente, razapinjuće stablo, povezanost) |
| DFS nad putevima | 12 | svi putevi, malo memorije |
| DFS sa stekom grana i oznakom kraja čvora | 13, 14 | zna se kad je čvor završen, pa se vidi trenutni put |
| Uniformna cena (`PriorityQueue`) | 17, 20 | grane imaju težine |
| BFS sa zabranjenim čvorovima | 2, 16, 19 | više poziva, delovi puta se ne smeju preklapati |

</details>

**3.6. Šta funkcija vraća kad rešenje ne postoji?**

<details><summary>Odgovor</summary>

Kao na vežbama, praznu listu `[]`. Za heuristiku čvora iz koga se ne stiže do cilja vraća se
`float("inf")`.

</details>

---

## 4. Lab 3 – po zadacima

### Zadatak 1 – visina stabla traženja ([rešenje](../examples/lab3/zadatak01_visina_stabla.py))

**4.1.1. Zašto je visina jednaka dužini poslednjeg izvađenog puta?**

<details><summary>Odgovor</summary>

BFS vadi puteve po rastućoj dužini, pa je poslednji izvađeni put najduži. Broj nivoa stabla je broj
čvorova na najdužem putu, pa je visina `len(path)`, a ne `len(path) - 1`.

</details>

**4.1.2. Šta bi se dobilo da je ostao `visited`?**

<details><summary>Odgovor</summary>

Za usmereni primer 4 umesto 5. To je visina stabla najkraćih puteva (najveća udaljenost + 1), a ne
visina stabla traženja iz teksta. Put A B E G J ne bi postojao, jer bi G već bio posećen preko C.

</details>

**4.1.3. Da li bi DFS dao drugačiju visinu?**

<details><summary>Odgovor</summary>

Ne. Uz proveru unutar puta stablo sadrži sve proste puteve iz starta, bez obzira na algoritam, a
menja se samo redosled. Kod DFS-a poslednji put nije nužno najduži, pa bi trebalo pamtiti maksimum.

</details>

**4.1.4. Zašto neusmereni primer daje 9?**

<details><summary>Odgovor</summary>

U neusmerenom grafu put sme da ide i „nagore”, pa je najduži prost put A C F J G E B D H, sa 9
čvorova.

</details>

### Zadatak 2 – broj disjunktnih puteva ([rešenje](../examples/lab3/zadatak02_broj_disjunktnih_puteva.py))

**4.2.1. Kako se nalazi više disjunktnih puteva?**

<details><summary>Odgovor</summary>

BFS se poziva više puta (tekst to dozvoljava). Posle svakog pronađenog puta njegovi unutrašnji
čvorovi postaju zabranjeni, pa ih sledeći put ne može koristiti. Broji se dok pretraga ne vrati
prazan put.

</details>

**4.2.2. Zašto se pored čvorova zabranjuju i grane?**

<details><summary>Odgovor</summary>

Zbog direktne grane start → end. Taj put nema unutrašnjih čvorova, pa bez zabrane grane BFS bi ga
nalazio uvek iznova i petlja se ne bi završila.

</details>

**4.2.3. Da li je rezultat uvek najveći mogući broj?**

<details><summary>Odgovor</summary>

Ne, i tekst kaže da ne mora. Protivprimer: putevi S–a–x–b–T i S–c–y–d–T, plus prečica a–d. BFS prvo
nađe najkraći put S–a–d–T i zauzme a i d, pa drugi put više ne postoji. Funkcija vraća 1, a tačno je
2. Tačan broj daje maksimalni protok (Mengerova teorema), što je van gradiva.

</details>

**4.2.4. Zašto baš BFS?**

<details><summary>Odgovor</summary>

Najkraći put zauzima najmanje čvorova, pa ostavlja najviše mesta za sledeće puteve. To je dobra
pohlepna strategija, iako ne garantuje optimum.

</details>

### Zadatak 3 – udaljenosti od čvora ([rešenje](../examples/lab3/zadatak03_udaljenosti.py))

**4.3.1. Zašto BFS daje najkraću udaljenost?**

<details><summary>Odgovor</summary>

Obilazi po nivoima: prvo sve na udaljenosti 1, pa 2 itd. Kad prvi put stigne do čvora, stigao je
najmanjim brojem grana.

</details>

**4.3.2. Zašto rečnik `udaljenost` zamenjuje i `visited` i `prev_nodes`?**

<details><summary>Odgovor</summary>

Čvor je posećen ako ima upisanu udaljenost. Prethodnik nije potreban, jer se ne traži put nego samo
broj grana.

</details>

**4.3.3. Šta bi DFS dao?**

<details><summary>Odgovor</summary>

Pogrešne udaljenosti. DFS može prvo stići do čvora dugačkim putem i upisati veću vrednost, a čvor se
posle više ne ažurira.

</details>

**4.3.4. Šta je sa čvorovima do kojih se ne može stići?**

<details><summary>Odgovor</summary>

Nemaju udaljenost, pa ih nema u rezultatu. Ako treba da budu u rezultatu, dodaju se sa
`float("inf")`.

</details>

### Zadatak 4 – graf sa heuristikom ([rešenje](../examples/lab3/zadatak04_graf_sa_heuristikom.py))

**4.4.1. Zašto je dovoljan jedan BFS iz G, a ne BFS iz svakog čvora?**

<details><summary>Odgovor</summary>

Graf je neusmeren, pa je udaljenost od C do G jednaka udaljenosti od G do C. Jedan BFS iz G daje
udaljenosti svih čvorova odjednom.

</details>

**4.4.2. Šta bi trebalo promeniti da je graf usmeren?**

<details><summary>Odgovor</summary>

Heuristika je udaljenost *do* G. Treba napraviti obrnuti graf (svaka grana u suprotnom smeru) i na
njemu pokrenuti BFS iz G.

</details>

**4.4.3. Da li je ova heuristika dopustiva?**

<details><summary>Odgovor</summary>

Jeste, i to tačna (h = h\*) kad sve grane koštaju 1. Pa je i konzistentna.

</details>

**4.4.4. Za koje algoritme je ovaj format?**

<details><summary>Odgovor</summary>

`{čvor: (h, [sledbenici])}` koriste `hill_climbing_search` i `best_first_search` sa vežbi.

</details>

### Zadatak 5 – broj disjunktnih podgrafova ([rešenje](../examples/lab3/zadatak05_broj_podgrafova.py))

**4.5.1. Koliko se puta poziva obilazak?**

<details><summary>Odgovor</summary>

Tačno onoliko puta koliko ima podgrafova. Pokreće se samo iz čvora koji nijedan raniji obilazak nije
posetio, a svaki poziv obiđe ceo jedan podgraf.

</details>

**4.5.2. Zašto ovo radi samo za neusmeren graf?**

<details><summary>Odgovor</summary>

U usmerenom grafu obilazak iz čvora ne vidi čvorove iz kojih se u njega stiže. Rezultat bi zavisio
od redosleda čvorova. Tamo bi trebalo razlikovati slabo i jako povezane komponente.

</details>

### Zadatak 6 – stablo traženja ([rešenje](../examples/lab3/zadatak06_stablo_trazenja.py))

**4.6.1. Kako radi ugnježden rečnik?**

<details><summary>Odgovor</summary>

U redu je par (put, podstablo poslednjeg čvora). Podstablo je referenca na rečnik koji je već deo
stabla. `podstablo[dest] = {}` zato menja i samo stablo, jer je to isti objekat.

</details>

**4.6.2. Da li je funkcija čista iako menja `stablo`?**

<details><summary>Odgovor</summary>

Jeste. `stablo` je napravljeno unutar funkcije i vraća se. Argumenti se ne menjaju.

</details>

**4.6.3. Zašto u trouglu postoje i A→B→C i A→C→B?**

<details><summary>Odgovor</summary>

Ponavljanje je zabranjeno samo unutar jednog puta. C se ne ponavlja na putu A B C, a B se ne ponavlja
na putu A C B.

</details>

**4.6.4. Kakvo bi stablo dao DFS?**

<details><summary>Odgovor</summary>

Isto stablo, jer ono sadrži sve proste puteve iz starta. Menja se samo redosled kojim se gradi.
Razlika bi postojala tek uz `visited`.

</details>

### Zadatak 7 – heuristika za dva cilja ([rešenje](../examples/lab3/zadatak07_graf_sa_heuristikom_dva_cilja.py))

**4.7.1. Kako se rešava jednim obilaskom, iako su dozvoljena dva?**

<details><summary>Odgovor</summary>

Oba cilja se na početku stave u red sa udaljenošću 0. BFS se tako širi iz oba istovremeno, a do
svakog čvora prvo stigne talas bližeg cilja. Upisana udaljenost je baš udaljenost do bližeg cilja.

</details>

**4.7.2. Kako bi izgledalo rešenje sa dva poziva?**

<details><summary>Odgovor</summary>

BFS iz G1 i BFS iz G2 (kao u zadatku 4), pa za svaki čvor `min(d1, d2)`.

</details>

**4.7.3. Zašto `if goal2 != goal1`?**

<details><summary>Odgovor</summary>

Ako su ciljevi isti čvor, on ne treba da uđe u red dvaput i bude obrađen dva puta.

</details>

### Zadatak 8 – bidirekciono traženje ([rešenje](../examples/lab3/zadatak08_bidirekciono_trazenje.py))

**4.8.1. Kako se prepoznaje zajednički čvor?**

<details><summary>Odgovor</summary>

Svaka pretraga ima svoj rečnik prethodnika, koji je ujedno i skup posećenih. Kad jedna pretraga
otkrije čvor koji je već u rečniku druge, to je zajednički čvor.

</details>

**4.8.2. Kako se sastavlja put?**

<details><summary>Odgovor</summary>

Od zajedničkog čvora unazad do starta, preko prethodnika iz prve pretrage, pa se taj deo obrne.
Nastavlja se od zajedničkog čvora do cilja, preko prethodnika iz druge pretrage. Zajednički čvor se
uzima samo jednom (`[1:]`).

</details>

**4.8.3. Da li je vraćeni put uvek najkraći?**

<details><summary>Odgovor</summary>

**Ne.** Primer: neusmeren graf A–C, A–E, B–D, B–E, B–F, C–D, C–E, D–E, put od A do F. Funkcija vraća
A C D B F (4 grane), a najkraći je A E B F (3 grane). Pretraga od F obrađuje B i prvo otkrije D, koji
je pretraga od A već videla, i tu se zaustavlja. Tekst traži prekid kod prvog zajedničkog čvora, pa
je to po zadatku. Za garantovano najkraći put treba završiti tekući nivo i izabrati zajednički čvor
sa najmanjim zbirom udaljenosti.

</details>

**4.8.4. Zašto se pretrage smenjuju po jedan čvor?**

<details><summary>Odgovor</summary>

Da obe rastu ravnomerno i sretnu se oko sredine. U tome je ušteda (b^(d/2) umesto b^d).

</details>

### Zadatak 9 – broj čvorova na zadatoj dužini ([rešenje](../examples/lab3/zadatak09_broj_cvorova_na_duzini.py))

**4.9.1. Zašto red puteva, a ne `visited`?**

<details><summary>Odgovor</summary>

Tekst kaže da se čvor ne ponavlja unutar puta, pa isti čvor može biti kraj puta dužine k iako do
njega postoji i kraći put. U primeru za A i dužinu 3 rešenje daje 4 čvora (H, G, I, J). Sa `visited`
bilo bi 3 (H, I, J), jer je G na najkraćoj udaljenosti 2, ali do njega postoji i put A B E G dužine 3.

</details>

**4.9.2. Šta znači „obići samo neophodne čvorove”?**

<details><summary>Odgovor</summary>

Put koji je već dužine k se ne produžava, pa se ništa dublje od k ne generiše.

</details>

**4.9.3. Zašto se krajevi skupljaju u skup?**

<details><summary>Odgovor</summary>

Isti čvor može biti kraj više puteva iste dužine, a broje se različiti čvorovi.

</details>

### Zadatak 10 – put preko zadatog čvora ([rešenje](../examples/lab3/zadatak10_put_preko_cvora.py))

**4.10.1. Zašto se put koji je stigao do `end` bez `via` odbacuje?**

<details><summary>Odgovor</summary>

Da bi se nastavio, morao bi da prođe kroz `end`, a `end` bi se onda ponovio na putu.

</details>

**4.10.2. Zašto ne dva BFS-a, start → via i via → end?**

<details><summary>Odgovor</summary>

Tekst ovde ne dozvoljava više poziva. Uz to, dva nezavisna najkraća puta mogu imati zajednički čvor,
pa spojeni put ne bi bio prost.

</details>

**4.10.3. Da li je rezultat najkraći?**

<details><summary>Odgovor</summary>

Jeste. BFS vadi puteve po dužini, pa je prvi put koji zadovolji uslov najkraći prost put kroz `via`.

</details>

### Zadatak 11 – grane koje se mogu izbaciti ([rešenje](../examples/lab3/zadatak11_grane_za_izbacivanje.py))

**4.11.1. Zašto su to baš grane koje nisu u BFS stablu?**

<details><summary>Odgovor</summary>

Svaki čvor je otkriven preko tačno jedne grane, a te grane čine razapinjuće stablo koje povezuje sve
čvorove. Ostale grane su višak i mogu se izbaciti zajedno.

</details>

**4.11.2. Koliko ih ima?**

<details><summary>Odgovor</summary>

E − (V − 1). U primeru je 12 − 9 = 3.

</details>

**4.11.3. Da li se traže grane koje se mogu izbaciti *zajedno* ili *pojedinačno*?**

<details><summary>Odgovor</summary>

Rešenje vraća skup koji se može izbaciti zajedno. Pojedinačno se može izbaciti svaka grana koja je na
nekom ciklusu (svaka koja nije most). U ciklusu A–B–C svaka od tri grane može da se izbaci, ali ne sve
odjednom. Dobro je reći kako si protumačio tekst.

</details>

**4.11.4. Zašto uslov `dest not in obradjeni`?**

<details><summary>Odgovor</summary>

Da se grana ne upiše dvaput (jednom iz svakog kraja) i da se preskoči grana ka roditelju, koji je već
obrađen.

</details>

**4.11.5. Šta ako graf nije povezan?**

<details><summary>Odgovor</summary>

Obiđe se samo podgraf prvog čvora. Tekst pretpostavlja povezan graf („i dalje ostane povezan”).

</details>

### Zadatak 12 – putevi zadate dužine ([rešenje](../examples/lab3/zadatak12_putevi_zadate_duzine.py))

**4.12.1. Zašto DFS?**

<details><summary>Odgovor</summary>

Traže se svi putevi, pa se ionako obilazi sve do dubine k. DFS na steku drži samo puteve iz trenutne
grane, a BFS ceo nivo. Rezultat bi bio isti, ali BFS troši više memorije.

</details>

**4.12.2. Koja su dva odsecanja?**

<details><summary>Odgovor</summary>

1. Put koji je stigao do `end` se ne produžava, jer bi se `end` ponovio. Upisuje se ako ima tačno k
   grana.
2. Put koji već ima k grana se ne produžava.

</details>

### Zadatak 13 – grane za brisanje ciklusa ([rešenje](../examples/lab3/zadatak13_grane_za_brisanje.py))

**4.13.1. Šta je povratna grana i zašto se brišu baš one?**

<details><summary>Odgovor</summary>

Povratna grana vodi ka čvoru koji je na trenutnom putu (na steku), pa zatvara ciklus. Svaki ciklus ima
bar jednu povratnu granu. Ostale grane vode „naniže” u odnosu na redosled završavanja čvorova, pa bez
povratnih grana ciklus ne može da se zatvori.

</details>

**4.13.2. Zašto su na steku grane i oznaka kraja, a ne samo čvorovi kao na vežbama?**

<details><summary>Odgovor</summary>

DFS sa vežbi skida čvor sa steka čim ga uzme, pa ne zna kad je obrada čvora gotova ni ko je na
trenutnom putu. Ovde oznaka `(čvor, None)` ostaje ispod grana čvora i skida se tek kad su sve
obrađene. Do tada je čvor u `na_putu`. Grana se proverava tek kad se skine sa steka, pa je redosled
isti kao u rekurzivnom DFS-u.

</details>

**4.13.3. Po čemu se razlikuju `na_putu` i `visited`?**

<details><summary>Odgovor</summary>

`na_putu` su čvorovi na trenutnom putu od korena, a `visited` svi čvorovi u koje se ušlo. Čvor iz
`visited` koji nije `na_putu` je završen. Grana ka završenom čvoru (poprečna ili unapred) ne zatvara
ciklus, jer iz njega nema puta nazad do trenutnog.

</details>

**4.13.4. Da li je broj obrisanih grana najmanji mogući?**

<details><summary>Odgovor</summary>

Ne mora biti. Za A→B, B→C, C→A, C→B rešenje briše (C, A) i (C, B), a dovoljno je obrisati samo B→C.
Najmanji takav skup grana je težak problem (NP-težak). Ako asistent pita šta znači „neophodno”, dobro
je pomenuti to tumačenje.

</details>

**4.13.5. Zašto se obilazak pokreće iz svakog neobrađenog čvora?**

<details><summary>Odgovor</summary>

Iz jednog čvora se ne mora stići do svih ciklusa grafa.

</details>

### Zadatak 14 – jako povezan graf ([rešenje](../examples/lab3/zadatak14_jako_povezan.py))

**4.14.1. Koja je ideja?**

<details><summary>Odgovor</summary>

Graf je jako povezan ako se iz S stiže do svih čvorova i ako se iz svakog čvora može vratiti u S.

</details>

**4.14.2. Šta su `redni_broj` i `najmanji`?**

<details><summary>Odgovor</summary>

`redni_broj[v]` je redosled u kome je DFS otkrio čvor v. `najmanji[v]` je najmanji redni broj do koga
se stiže iz podstabla čvora v (podstablo plus jedna grana). Ako je posle obrade `najmanji[v] ==
redni_broj[v]` za v ≠ S, iz v se ne može vratiti ni do jednog ranijeg čvora, pa ni u S. To je ideja
Tarjanovog algoritma.

</details>

**4.14.3. Kako bi izgledalo jednostavnije rešenje?**

<details><summary>Odgovor</summary>

Dva obilaska: BFS iz S na grafu (da li se stiže do svih) i BFS iz S na obrnutom grafu (da li svi
stižu do S). Jednostavnije je, ali tekst traži jedan obilazak.

</details>

**4.14.4. Čemu služi `len(redni_broj) == len(graph)` na kraju?**

<details><summary>Odgovor</summary>

Proverava da je DFS iz S otkrio sve čvorove, tj. da se iz S stiže do svih.

</details>

### Zadatak 15 – Ojlerov put ([rešenje](../examples/lab3/zadatak15_ima_ojlerov_put.py))

**4.15.1. Koji su uslovi za Ojlerov put u neusmerenom grafu?**

<details><summary>Odgovor</summary>

1. Svi čvorovi koji imaju bar jednu granu su u istom povezanom delu grafa.
2. Broj čvorova neparnog stepena je 0 ili 2.

</details>

**4.15.2. A za Ojlerov ciklus?**

<details><summary>Odgovor</summary>

Povezanost i nijedan čvor neparnog stepena.

</details>

**4.15.3. A za usmeren graf?**

<details><summary>Odgovor</summary>

Najviše jedan čvor ima izlazni stepen za 1 veći od ulaznog (početak), najviše jedan ima ulazni za 1
veći od izlaznog (kraj), a svi ostali imaju jednake stepene. Uz to, čvorovi sa granama moraju biti
povezani.

</details>

**4.15.4. Zašto se izolovani čvorovi ne proveravaju?**

<details><summary>Odgovor</summary>

Ojlerov put obilazi grane, a ne čvorove. Čvor bez grana mu ne smeta.

</details>

**4.15.5. Kako se predstavlja više grana između ista dva čvora?**

<details><summary>Odgovor</summary>

Sused se navodi više puta u listi, kao kod Kenigsberških mostova u primeru.

</details>

### Zadatak 16 – put S → M → G ([rešenje](../examples/lab3/zadatak16_put_s_m_g.py))

**4.16.1. Zašto se u prvom pozivu zabranjuje G?**

<details><summary>Odgovor</summary>

G sme da bude samo na kraju celog puta. Ako najkraći put S → M ide kroz G (primer `zamka`), drugi
deo bi morao opet da prođe kroz G.

</details>

**4.16.2. Šta je zabranjeno u drugom pozivu?**

<details><summary>Odgovor</summary>

Svi čvorovi prvog dela osim M (`prvi[:-1]`), jer od M drugi deo počinje.

</details>

**4.16.3. Da li rešenje uvek nađe put ako on postoji?**

<details><summary>Odgovor</summary>

Ne. Primer: S→X, S→Y, X→M, X→G, Y→W, W→M, M→X. Prvi deo je najkraći put S X M, a onda drugi deo M →
G ne može da prođe kroz X. Funkcija vraća `[]`, a postoji put S Y W M X G. Uz samo dva poziva to se
ne može izbeći. Sigurno rešenje bi bila pretraga nad putevima, kao u zadatku 10.

</details>

### Zadatak 17 – težinski graf sa heuristikom ([rešenje](../examples/lab3/zadatak17_tezinski_graf_sa_heuristikom.py))

**4.17.1. Zašto ne obični BFS?**

<details><summary>Odgovor</summary>

Grane imaju težine. Put sa najmanje grana nije nužno najjeftiniji.

</details>

**4.17.2. Šta radi `if node in obradjeni: continue`?**

<details><summary>Odgovor</summary>

`PriorityQueue` ne može da smanji prioritet elementa koji je već u redu. Kad se nađe jeftiniji put,
čvor se stavlja u red ponovo, sa novom cenom. Kad se kasnije izvadi stari, skuplji zapis, on se
preskače.

</details>

**4.17.3. Kakva je dobijena heuristika?**

<details><summary>Odgovor</summary>

Tačna (h = h\*), pa i dopustiva i konzistentna. A* sa njom ide pravo ka cilju.

</details>

**4.17.4. Šta ako postoje negativne težine?**

<details><summary>Odgovor</summary>

Uniformna cena (Dijkstra) tada ne radi. Čvor izvađen iz reda možda nema najmanju cenu, jer neka
kasnija negativna grana može da je smanji.

</details>

### Zadatak 18 – najudaljeniji čvorovi ([rešenje](../examples/lab3/zadatak18_najudaljeniji_cvorovi.py))

**4.18.1. Kako se nalaze najudaljeniji čvorovi?**

<details><summary>Odgovor</summary>

BFS daje najkraće udaljenosti (kao u zadatku 3), pa se uzme najveća i izdvoje svi čvorovi sa njom.

</details>

**4.18.2. Zašto se nedostižni čvorovi ne računaju?**

<details><summary>Odgovor</summary>

Do njih ne postoji put, pa ni udaljenost. Ako se računaju kao beskonačno udaljeni, rezultat bi uvek
bili oni. To je stvar tumačenja, pa ga treba reći.

</details>

### Zadatak 19 – ciklus kroz S i M ([rešenje](../examples/lab3/zadatak19_ciklus_preko_cvora.py))

**4.19.1. Zašto se u drugom pozivu zabranjuje `prvi[1:-1]`, a ne i S?**

<details><summary>Odgovor</summary>

S je cilj drugog dela, pa mora biti dozvoljen, a M je početak drugog dela. Zabranjuju se samo
unutrašnji čvorovi prvog dela.

</details>

**4.19.2. Da li može da promaši postojeći ciklus?**

<details><summary>Odgovor</summary>

Može, isto kao zadatak 16. Primer: S→X, S→Y, X→M, X→S, Y→W, W→M, M→X. Najkraći prvi deo S X M zauzme
X, pa se iz M ne može nazad. Funkcija vraća `[]`, a postoji ciklus S Y W M X S.

</details>

### Zadatak 20 – težinski graf, dva cilja ([rešenje](../examples/lab3/zadatak20_tezinski_graf_sa_heuristikom_dva_cilja.py))

**4.20.1. Kako se ovo rešava jednim obilaskom?**

<details><summary>Odgovor</summary>

Uniformna cena kao u zadatku 17, ali oba cilja na početku uđu u red sa cenom 0. To je ista ideja kao
zadatak 7, samo sa redom sa prioritetom umesto običnog reda.

</details>

---

## 5. Lab 4 – opšta pitanja

**5.1. Kako se problem zapisuje kao traženje?**

<details><summary>Odgovor</summary>

- **Stanje**: sve što je bitno za nastavak igre, kao nepromenljiv tip.
- **Početno stanje**.
- **Operator promene stanja** (`nova_stanja`): iz trenutnog stanja pravi sva sledeća.
- **Funkcija cilja** (`cilj`): da li je stanje ciljno.
- Po potrebi **cena** koraka i **heuristika**.

</details>

**5.2. Zašto se graf stanja ne pravi unapred?**

<details><summary>Odgovor</summary>

Tekst to zabranjuje, a i graf je prevelik. Kod piona ima 8^8 ≈ 16,7 miliona stanja. Pretraga
generiše samo stanja do kojih zaista stigne.

</details>

**5.3. Šta znači „ne koristiti formalna pravila koja direktno određuju konačno rešenje”?**

<details><summary>Odgovor</summary>

Rešenje se dobija pretragom, a ne formulom. Primeri pravila koja bi direktno dala rešenje:

- domine u krug: Ojlerov ciklus (svi brojevi imaju paran stepen),
- pioni: sortiranje i dodela kolona,
- kuglice: najmanji broj inverzija po svih 6 redosleda boja (daje tačno 23),
- tabla 3×3: formula za magični kvadrat.

</details>

**5.4. Kako biraš algoritam?**

<details><summary>Odgovor</summary>

U lab 4 se koriste samo algoritmi sa heuristikom (pravilo za lab 4), pa se bira jedan od tri:

| Algoritam | Kada | Zadaci |
|---|---|---|
| A* | treba najmanji broj koraka, a postoji heuristika koja ne precenjuje | 1, 2, 6, 8 |
| Prvo-najbolji | dovoljno je bilo koje rešenje, a heuristika dobro procenjuje udaljenost od cilja | 5, 7 |
| Planinarenje | treba postaviti sve delove, a heuristika uređuje sledbenike i odbacuje ćorsokake | 3, 4, 9, 10 |

</details>

**5.4a. Zašto se u lab 4 ne koriste širina i dubina?**

<details><summary>Odgovor</summary>

To je pravilo za lab 4: zadaci se rešavaju samo algoritmima sa heuristikom. Širina i dubina ne znaju
ništa o cilju i obilaze stanja redom kojim nastaju. Algoritam sa heuristikom prvo obrađuje stanja
koja su po proceni bliža cilju. Kod slagalice (zadatak 9), na primer, planinarenje obradi 9 stanja, a
dubina 20.

</details>

**5.5. Zašto lab 4 koristi globalni `visited`, a lab 3 proveru unutar puta?**

<details><summary>Odgovor</summary>

Lab 3 traži stablo traženja i sve puteve, pa se isti čvor sme ponoviti u različitim granama. Lab 4
traži jedno rešenje. Stanje sadrži sve što je bitno, pa ponovno istraživanje već viđenog stanja ne
može dati ništa novo.

</details>

**5.6. Zašto posebna funkcija `cilj`?**

<details><summary>Odgovor</summary>

Tekst to traži, a i ciljno stanje često nije poznato unapred (domine, tabla, slagalica). Zna se samo
uslov koji ono mora da zadovolji.

</details>

**5.7. Kako se pamte koraci do rešenja?**

<details><summary>Odgovor</summary>

Preko `prev_nodes`: stanje → prethodno stanje. Na kraju se ide unazad od ciljnog stanja i lista se
obrne.

</details>

**5.8. Zašto se u zadacima 7, 9 i 10 uvek popunjava *prvo prazno* polje?**

<details><summary>Odgovor</summary>

Isti krajnji raspored bi se inače dobijao na mnogo redosleda (kod table 3×3 na 7! načina), pa bi
prostor stanja bio mnogo veći. Prvo prazno polje ionako mora nešto da pokrije, pa se ovim ne gubi
nijedno rešenje.

</details>

---

## 6. Lab 4 – po zadacima

### Zadatak 1 – Master mind ([rešenje](../examples/lab4/zadatak01_master_mind.py))

**6.1.1. Stanje, operator, cilj?**

<details><summary>Odgovor</summary>

- Stanje: tuple od 4 boje.
- Operator: na jednom mestu kuglica se menja kuglicom druge boje (4 mesta × 4 druge boje = 16
  sledbenika).
- Cilj: stanje je jednako ciljnom.

</details>

**6.1.2. Koja je heuristika i zašto je dopustiva?**

<details><summary>Odgovor</summary>

Broj mesta sa pogrešnom bojom. Jedna zamena popravlja najviše jedno mesto, pa heuristika ne
precenjuje broj koraka. Zapravo je tačna (h = h\*), jer se svako pogrešno mesto može popraviti jednom
zamenom.

</details>

**6.1.3. Da li uslov `stanje.count(boja) < 4` ikad odbije potez?**

<details><summary>Odgovor</summary>

Ne. Ako je nova boja različita od boje na mestu i, ta boja je na tabli na najviše 3 mesta, pa je
uslov uvek ispunjen. Ostavljen je da zapiše pravilo iz teksta. Uticao bi na rezultat tek kad bi mesta
bilo više od 4.

</details>

**6.1.4. Zašto A*, a ne BFS?**

<details><summary>Odgovor</summary>

Oba nalaze najmanji broj zamena, ali A* zbog heuristike obradi mnogo manje stanja.

</details>

### Zadatak 2 – pioni ([rešenje](../examples/lab4/zadatak02_pioni.py))

**6.2.1. Stanje i operator?**

<details><summary>Odgovor</summary>

Stanje je tuple od 8 brojeva, gde je i-ti broj kolona piona u i-tom redu. Operator pomera jednog
piona za jedno polje levo ili desno, ako ne izlazi sa table.

</details>

**6.2.2. Zašto pion ne može da stane na zauzeto polje?**

<details><summary>Odgovor</summary>

U svakom redu je tačno jedan pion i on se kreće samo u svom redu.

</details>

**6.2.3. Zašto je heuristika dopustiva?**

<details><summary>Odgovor</summary>

Iz kolone sa k piona bar k − 1 mora da se prenese u prazne kolone. Takav prenos može ići i lancem
(pion A u kolonu piona B, B dalje), ali lanac od kolone c do prazne kolone e košta bar |c − e|, a to
je bar rastojanje do najbliže prazne kolone. Lanci ne dele pione, pa je zbir tih rastojanja donja
granica.

</details>

**6.2.4. Zašto `PriorityQueue` umesto petlje kroz `open_set` kao na vežbama?**

<details><summary>Odgovor</summary>

Stanja ima mnogo, pa bi prolazak kroz ceo skup za svaki izbor bio prespor. Red sa prioritetom daje
najmanje f odmah. Već obrađeno stanje se preskače kad se ponovo izvadi (lenjo brisanje). Ako se do
obrađenog stanja nađe kraći put, ono se uklanja iz `closed_set` i vraća na obradu, kao `!!!` deo na
vežbama.

</details>

**6.2.5. Zašto se rezultat (5 pomeranja) razlikuje od PDF-a (11)?**

<details><summary>Odgovor</summary>

Tekst ne traži određeni raspored, nego bilo koji sa po jednim pionom u koloni. A* nalazi raspored do
koga je najmanje pomeranja.

</details>

### Zadatak 3 – pogađanje broja ([rešenje](../examples/lab4/zadatak03_pogadjanje_broja.py))

**6.3.1. Zašto stanje sadrži i niz pokušaja, a ne samo otkrivene pozicije?**

<details><summary>Odgovor</summary>

Iz tri razloga:

1. Izbor cifre koje nema u broju ne menja otkrivene pozicije, pa bi to bilo isto, već posećeno
   stanje.
2. Niz pokušaja je ono što zadatak traži da se zapamti.
3. Potreban je za ograničenje od 9 pokušaja.

</details>

**6.3.2. Zašto planinarenje uspeva?**

<details><summary>Odgovor</summary>

Heuristika je broj neotkrivenih pozicija, pa se prvo biraju cifre koje otkrivaju najviše. Cifre
kojih nema ne otkrivaju ništa i biraju se tek ako boljeg izbora nema. Broj nema svih 10 cifara, pa
je dovoljno najviše 9 izbora. Primer ima 8 različitih cifara, pa rešenje ima 8 pokušaja.

</details>

**6.3.3. Funkcija zna broj. Da li je to varanje?**

<details><summary>Odgovor</summary>

Broj je „orakl” igre: operator ga koristi da simulira otkrivanje pozicija posle izbora cifre. Zadatak
traži da se *unapred odredi* redosled sa manje od 10 pokušaja, a to bez gledanja unapred ne ide. Bez
toga bi se u najgorem slučaju prvo birale cifre kojih nema (6 i 9), pa bi trebalo 10 pokušaja.

</details>

### Zadatak 4 – domine u krug ([rešenje](../examples/lab4/zadatak04_domine_u_krug.py))

**6.4.1. Stanje i operator?**

<details><summary>Odgovor</summary>

- Stanje: (niz okrenutih domina, `frozenset` preostalih).
- Operator: preostala domina se stavlja na desni ili na levi kraj, okrenuta tako da se uklopi.

</details>

**6.4.2. Zašto `if`/`elif` pri okretanju?**

<details><summary>Odgovor</summary>

Dupla domina (a, a) okrenuta daje isto. `elif` sprečava da se isto stanje doda dvaput.

</details>

**6.4.3. Zašto planinarenje i šta meri heuristika?**

<details><summary>Odgovor</summary>

Sva rešenja su na dubini 15, pa je dovoljno bilo koje. Planinarenje ide u dubinu kao stek, a
sledbenike uređuje po heuristici. Heuristika je broj preostalih domina do kojih se od krajeva niza ne
može doći preko drugih preostalih domina. Od brojeva na krajevima niza se šire „dostupni” brojevi:
domina sa dostupnim brojem čini dostupnim i svoj drugi broj. Domina koja ostane nedostupna nikad se
neće nadovezati, pa se sledbenici sa heuristikom većom od 0 obrađuju poslednji.

</details>

**6.4.3a. Nije li ta heuristika „formalno pravilo” (Ojlerov ciklus)?**

<details><summary>Odgovor</summary>

Nije. Heuristika ne daje redosled domina, nego samo procenjuje koliko je stanje loše. Rešenje i dalje
nalazi pretraga: proba nastavke, a vraća se kad zapne. Formalno pravilo bi bilo da se niz napravi
algoritmom za Ojlerov ciklus, bez traženja.

</details>

**6.4.4. Da li bi zadatak imao rešenje sa skupom do duple trojke (10 domina)?**

<details><summary>Odgovor</summary>

Nema, i rešenje tada vraća `[]` (planinarenje obiđe sva stanja i ne nađe cilj). Domine su grane grafa čiji su čvorovi brojevi. Do duple trojke svaki
broj ima stepen 5 (neparan), pa Ojlerov ciklus, a ni put, ne postoji. Do duple četvorke svaki broj
ima stepen 6, pa krug postoji. To je baš ono „formalno pravilo” koje se ne sme koristiti za
rešavanje, ali objašnjava zašto rešenje postoji.

</details>

### Zadatak 5 – kuglice ([rešenje](../examples/lab4/zadatak05_poredjaj_kuglice.py))

**6.5.1. Zašto prvo-najbolji i koja je heuristika?**

<details><summary>Odgovor</summary>

Zadatak traži redosled zamena koji vodi rešenju, a ne najmanji broj zamena. Heuristika: za svaku boju
se broji koliko kuglica druge boje stoji između njene prve i poslednje kuglice, pa se zbir sabere.
Zbir je 0 tačno kad su boje grupisane. Prvo-najbolji uvek uzima stanje sa najmanjim zbirom i nalazi
rešenje sa 27 zamena posle samo 27 obrađenih stanja.

</details>

**6.5.2. Kako `cilj` prepoznaje da su boje grupisane?**

<details><summary>Odgovor</summary>

Boja se u nizu menja tačno (broj boja − 1) puta, pa se broje susedni parovi različite boje
(`pairwise`).

</details>

**6.5.3. Zašto se ne menjaju dve kuglice iste boje?**

<details><summary>Odgovor</summary>

Takva zamena daje isti niz, pa je beskoristan potez.

</details>

**6.5.4. Zašto ne A*, kad bi dao najmanji broj zamena (23)?**

<details><summary>Odgovor</summary>

Prostor ima 12! / (4!·4!·4!) = 34 650 stanja. A* sa vežbi bira čvor prolaskom kroz ceo `open_set`, a
heuristika koja ne precenjuje je ovde slaba (jedna zamena menja broj promena boje za najviše 2). A*
tako obradi većinu stanja, a svaki izbor prolazi kroz hiljade otvorenih, pa radi više minuta. Ako se
traži najmanji broj zamena, A* bi trebalo pisati sa redom sa prioritetom, kao u zadatku 2.

</details>

### Zadatak 6 – najkraći put na tabli ([rešenje](../examples/lab4/zadatak06_najkraci_put.py))

**6.6.1. Zašto je Menhetn rastojanje dopustivo?**

<details><summary>Odgovor</summary>

Svaki korak menja jednu koordinatu za 1, pa treba bar |Δv| + |Δk| koraka. Zabranjena polja mogu samo
da produže put. Heuristika je i konzistentna, pa se obrađeno polje nikad ne otvara ponovo.

</details>

**6.6.2. Šta ako je dozvoljeno i dijagonalno kretanje?**

<details><summary>Odgovor</summary>

Menhetn bi precenjivao (dijagonalni korak menja obe koordinate), pa A* ne bi garantovao najkraći put.
Treba koristiti max(|Δv|, |Δk|) (Čebišev), a operatoru dodati 4 dijagonalna suseda.

</details>

**6.6.3. Da li bi BFS dao isti rezultat?**

<details><summary>Odgovor</summary>

Dužina bi bila ista, ali BFS obradi više polja. A* se usmerava ka cilju.

</details>

**6.6.4. Odakle `validno` i tabla 0/1?**

<details><summary>Odgovor</summary>

Iz primera sa konjem sa vežbi (`valid_move`): polje mora biti na tabli i slobodno.

</details>

### Zadatak 7 – tabla 3×3 sa zbirom 15 ([rešenje](../examples/lab4/zadatak07_popuni_tablu.py))

**6.7.1. Kako `validno` seče loše grane?**

<details><summary>Odgovor</summary>

Popunjena vrsta ili kolona mora imati zbir tačno 15. Nepopunjena mora imati zbir manji od 15, jer
svaka preostala cifra dodaje bar 1. Tako se loše table odbacuju čim nastanu.

</details>

**6.7.2. Zašto rešenje nije magični kvadrat?**

<details><summary>Odgovor</summary>

Tekst traži samo vrste i kolone, ne i dijagonale. Rešenje 1 6 8 / 9 2 4 / 5 7 3 ima dijagonalu
1 + 2 + 3 = 6, a ispravno je po tekstu.

</details>

**6.7.3. Koliko ima koraka?**

<details><summary>Odgovor</summary>

7, jer je 7 polja prazno.

</details>

### Zadatak 8 – žabe ([rešenje](../examples/lab4/zadatak08_zabe.py))

**6.8.1. Koliko ima stanja i zašto A*?**

<details><summary>Odgovor</summary>

Stanje je (prva, druga), pa ima 8 · 8 = 64 stanja. Svaki skok prve žabe košta 1. Heuristika ne
precenjuje, pa A* daje najmanji broj skokova prve žabe (6).

</details>

**6.8.1a. Koja je heuristika i zašto ne precenjuje?**

<details><summary>Odgovor</summary>

Druga žaba ide samo u smeru kazaljke, pa do cilja ima još d = (ciljni − druga) mod 8 lokvanja. Jedan
njen skok je najviše 4 lokvanja, pa mora da skoči bar ⌈d / 4⌉ puta, a svaki njen skok izaziva jedan
skok prve žabe. Prava cena je zato bar ⌈d / 4⌉. U kodu: `(preostalo + 3) // 4`.

</details>

**6.8.2. Kako je zapisan krug?**

<details><summary>Odgovor</summary>

Pozicije se računaju po modulu broja lokvanja: `(prva + skok) % 8`.

</details>

**6.8.3. Šta ako se do cilja ne može stići?**

<details><summary>Odgovor</summary>

Zbog `visited` se svako od 64 stanja obradi najviše jednom, pa pretraga staje i vraća `[]`.

</details>

### Zadatak 9 – slagalica 5×5 ([rešenje](../examples/lab4/zadatak09_slagalica.py))

**6.9.1. Kako se dobijaju orijentacije figure?**

<details><summary>Odgovor</summary>

Rotacija za 90° je (v, k) → (k, −v), i ponavlja se 4 puta. Posle svake rotacije figura se pomeri da
počinje od (0, 0) i polja se sortiraju. Skup uklanja iste oblike, npr. kod simetričnih figura.

</details>

**6.9.2. Zašto prvo polje figure (`oblik[0]`) ide na prvo prazno polje?**

<details><summary>Odgovor</summary>

Polja figure su sortirana red po red, pa je `oblik[0]` njeno najgornje-najlevlje polje. Sva polja pre
prvog praznog su zauzeta, pa figura koja ga pokriva ne može imati polje pre njega. Zato ga pokriva
baš svojim prvim poljem.

</details>

**6.9.2a. Koja je heuristika?**

<details><summary>Odgovor</summary>

Broj praznih polja koja nemaju nijednog praznog suseda. Figura zauzima 5 povezanih polja, pa takvo
polje ne može da pokrije i tabla se više ne može popuniti. Planinarenje prvo obrađuje table bez
takvih polja: obradi 9 stanja, a dubina bez heuristike 20.

</details>

**6.9.3. Kako dozvoliti prevrtanje?**

<details><summary>Odgovor</summary>

Orijentacijama se dodaju rotacije odraza u ogledalu `[(v, -k) for v, k in oblik]`.

</details>

### Zadatak 10 – domine na tabli ([rešenje](../examples/lab4/zadatak10_domine_na_tabli.py))

**6.10.1. Zašto domina ide samo desno ili dole od prvog nepokrivenog polja?**

<details><summary>Odgovor</summary>

Levi i gornji sused su već pokriveni, jer su pre njega red po red.

</details>

**6.10.2. Zašto se pokrivena polja označavaju rednim brojem domine, a ne samo sa 1?**

<details><summary>Odgovor</summary>

Da se zna koja dva polja čine jednu dominu, za prikaz koraka i krajnje table.

</details>

**6.10.2a. Koja je heuristika?**

<details><summary>Odgovor</summary>

Broj nepokrivenih polja koja više ne može da pokrije nijedna preostala domina: polje nema nepokrivenog
suseda sa kojim bi činilo dominu koja je još među preostalima. Ako takvo polje postoji, tabla se više
ne može popuniti, pa se takvi sledbenici obrađuju poslednji.

</details>

**6.10.3. Zašto je cilj samo „nema preostalih domina”?**

<details><summary>Odgovor</summary>

10 domina pokriva 20 polja, koliko ima tabla. Kad su sve postavljene, tabla je sigurno puna.

</details>

---

## 7. Moguće izmene na odbrani

Asistent često traži da se rešenje malo izmeni na licu mesta. Vežbaj da ih napišeš.

### Lab 3

| Zadatak | Moguća izmena | Ideja |
|---|---|---|
| 1 | broj čvorova ili listova u stablu traženja | brojač pri `get`; list je put bez proširenja |
| 1 | visina stabla za DFS | isti kod sa `LifoQueue`, ali pamti `max(len(path))` |
| 3 | vrati i najkraći put do svakog čvora | dodaj `prev_nodes`, pa put unazad kao na vežbama |
| 4 | graf je usmeren | BFS iz G na obrnutom grafu |
| 5 | vrati same podgrafove ili najveći podgraf | lista skupova koje vraća `obilazak_po_sirini` |
| 8 | garantuj najkraći put | posle susreta završi nivo i uzmi najmanji zbir udaljenosti |
| 9 | putevi dužine *najviše* k / broj puteva umesto čvorova | upisuj krajeve svih puteva / broji puteve |
| 10 | put koji *ne* prolazi kroz zadati čvor | BFS sa skupom zabranjenih čvorova (kao zadatak 16) |
| 12 | najkraći ili najduži put između dva čvora | DFS bez ograničenja dužine, pa `min`/`max` po `len` |
| 15 | Ojlerov ciklus / vrati krajeve puta | `neparnih == 0` / vrati čvorove neparnog stepena |
| 16 | put preko dva čvora M1 i M2 | tri dela, svaki zabranjuje čvorove prethodnih |
| 17 | usmeren graf | uniformna cena iz G po obrnutim granama |
| 18 | najbliži čvorovi (osim S) ili čvorovi na udaljenosti k | filtriraj rečnik udaljenosti |
| opšte | prebroj obrađene čvorove | brojač posle `get`, vrati ga uz rezultat |

### Lab 4

| Zadatak | Moguća izmena | Ideja |
|---|---|---|
| bilo koji | vrati samo broj koraka ili opis poteza | `len(put) - 1`; potez iz razlike susednih stanja |
| bilo koji | promeni algoritam, ali samo među onima sa heuristikom (npr. 8 sa prvo-najboljim, 9 sa prvo-najboljim) | zameni strukturu i uslov izbora; objasni da prvo-najbolji ne garantuje najkraći put |
| 1 | 6 mesta i 6 boja | parametri `boje` i dužina stanja; uslov `count < 4` sad nešto znači |
| 2 | pion se pomera za 1 ili 2 polja | `pomeraj in (-2, -1, 1, 2)`; heuristika ostaje dopustiva ako se podeli sa 2 |
| 2 | tabla N×N | kod već radi sa `len(stanje)` |
| 3 | dokaži da je broj pokušaja najmanji | planinarenje ne bira cifru koje nema dok postoji korisna, pa je broj pokušaja = broj različitih cifara, a manje ne može |
| 6 | dijagonalno kretanje | 8 suseda + Čebišev heuristika |
| 6 | polja različite cene | `g[dest] = g[node] + cena(dest)`; heuristika × najmanja cena |
| 7 | i dijagonale zbira 15 (magični kvadrat) | dodaj dve dijagonale u `validno` |
| 8 | drugi broj lokvanja ili drugačiji skokovi | parametar `broj_lokvanja`, izmena `nova_stanja` |
| 9 | dozvoli prevrtanje figura | dodaj odraz u `orijentacije` |
| 10 | drugi skup domina i druga tabla | kod već prima `tabla` i `najveci`; broj polja mora biti 2 × broj domina |
