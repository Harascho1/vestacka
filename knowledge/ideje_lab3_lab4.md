# Ideje rešenja – lab vežbe 3 i 4

Kratak opis ideje za svaki zadatak. Detalji i primeri su u komentarima samih rešenja
([`examples/lab3`](../examples/lab3), [`examples/lab4`](../examples/lab4)), a pitanja za odbranu u
[`pitanja_lab3_lab4.md`](pitanja_lab3_lab4.md).

---

## Lab 3

Svako rešenje je izmena `breadth_first_search`, `depth_first_search` ili traženja sa redom sa
prioritetom sa vežbi. Ponavljaju se tri obrasca:

- **Obilazak čvorova** (`visited`, BFS): kad je bitna dostupnost ili najkraća udaljenost. Svaki čvor
  se obradi jednom, a BFS do svakog čvora prvi put stiže najkraćim putem.
- **Obilazak puteva** (red ili stek čuva cele puteve, provera `dest not in path`): kad se radi o
  stablu traženja. Čvor se ne ponavlja unutar puta, ali može u različitim granama.
- **Obilazak iz cilja**: za heuristiku neusmerenog grafa. Udaljenost od C do G je ista kao od G do C,
  pa jedan obilazak iz G daje heuristiku za sve čvorove.

### 1. Visina stabla traženja ([rešenje](../examples/lab3/zadatak01_visina_stabla.py))
BFS nad putevima, bez ciljnog čvora. BFS vadi puteve po rastućoj dužini, pa je poslednji izvađeni
put najduži. Visina je broj čvorova na njemu.

### 2. Broj disjunktnih puteva ([rešenje](../examples/lab3/zadatak02_broj_disjunktnih_puteva.py))
BFS dobija skup zabranjenih čvorova i skup zabranjenih grana. Kad nađe put, njegovi unutrašnji
čvorovi i grane postaju zabranjeni i BFS se poziva ponovo. Grane se zabranjuju zbog direktne grane
start → end, koja nema unutrašnjih čvorova. Broji se koliko puteva je nađeno pre nego što BFS vrati
prazan put. Rešenje je pohlepno i nije uvek optimalno, što tekst dozvoljava.

### 3. Udaljenosti od čvora ([rešenje](../examples/lab3/zadatak03_udaljenosti.py))
BFS bez cilja. Umesto `visited` i `prev_nodes` čuva se rečnik `udaljenost`, a udaljenost sledbenika
je udaljenost obrađenog čvora + 1. Rezultat je `list(udaljenost.items())`.

### 4. Graf sa heuristikom ([rešenje](../examples/lab3/zadatak04_graf_sa_heuristikom.py))
Isto što i zadatak 3, ali BFS kreće iz cilja G. Rezultat je `{čvor: (udaljenost, sledbenici)}`.
Čvor iz koga se ne stiže do G dobija `float("inf")`.

### 5. Broj disjunktnih podgrafova ([rešenje](../examples/lab3/zadatak05_broj_podgrafova.py))
BFS bez cilja vraća skup posećenih čvorova, tj. jednu komponentu. Glavna funkcija ga pokreće iz
svakog čvora koji još nije posećen i broji pokretanja.

### 6. Stablo traženja ([rešenje](../examples/lab3/zadatak06_stablo_trazenja.py))
BFS nad putevima. U redu je par (put, podstablo poslednjeg čvora). Za svakog sledbenika koji nije na
putu u podstablo se dodaje prazan rečnik, a novi par ide u red. Rezultat je ugnežđen rečnik
`{čvor: {dete: {...}}}`.

### 7. Heuristika za dva cilja ([rešenje](../examples/lab3/zadatak07_graf_sa_heuristikom_dva_cilja.py))
Kao zadatak 4, ali su oba cilja na početku u redu sa udaljenošću 0. BFS do svakog čvora prvo stigne
iz bližeg cilja, pa je dovoljan jedan poziv.

### 8. Bidirekciono traženje ([rešenje](../examples/lab3/zadatak08_bidirekciono_trazenje.py))
Dva reda i dva rečnika prethodnika, jedan od starta i jedan od cilja. Smenjuju se i svaki obradi po
jedan čvor. Kad jedna strana otkrije čvor koji je druga već posetila, to je zajednički čvor. Put je
start → zajednički (preko prvog rečnika, obrnut) + zajednički → cilj (preko drugog).

### 9. Broj čvorova na zadatoj dužini ([rešenje](../examples/lab3/zadatak09_broj_cvorova_na_duzini.py))
BFS nad putevima. Put zadate dužine se ne produžava, nego se njegov kraj dodaje u skup. Tako se ne
generiše ništa dublje nego što treba. Skup je potreban jer isti čvor može biti kraj više puteva.
Rezultat je veličina skupa.

### 10. Put kroz zadati čvor ([rešenje](../examples/lab3/zadatak10_put_preko_cvora.py))
Jedan BFS nad putevima. Cilj nije čvor `end`, već put koji se završava u `end` i sadrži `via`. Put
koji stigne u `end` bez `via` se odbacuje, jer bi produžavanje ponovilo `end`. Pošto se ide po
širini, nađeni put je najkraći.

### 11. Grane koje se mogu izbaciti ([rešenje](../examples/lab3/zadatak11_grane_za_izbacivanje.py))
BFS gradi razapinjuće stablo, jer je svaki čvor otkriven preko tačno jedne grane. Sve ostale grane su
višak. Grana `node → dest` je višak ako je `dest` već otkriven, a još nije obrađen. Tako se svaka
grana upiše samo jednom, a grana ka roditelju se preskače.

### 12. Putevi zadate dužine ([rešenje](../examples/lab3/zadatak12_putevi_zadate_duzine.py))
DFS nad putevima (stek). Put koji stigne do `end` se ne produžava, a upisuje se ako ima tačno zadatu
dužinu. Put koji je već te dužine se ne produžava. Traženje se ne prekida kod prvog rešenja, nego
skuplja sve puteve.

### 13. Grane za brisanje ciklusa ([rešenje](../examples/lab3/zadatak13_grane_za_brisanje.py))
Ciklus postoji ako DFS naiđe na granu ka čvoru koji je na trenutnom putu (povratna grana). Kad se sve
povratne grane obrišu, ciklusa nema. Na steku (`queue.LifoQueue`) su grane. Pri ulasku u čvor prvo
se stavlja oznaka kraja `(čvor, None)`, pa grane u obrnutom redu. Oznaka se skida tek kad su obrađene
sve grane čvora, pa skup `na_putu` tačno prati trenutni put. DFS se pokreće iz svakog još neposećenog
čvora.

### 14. Jako povezan graf ([rešenje](../examples/lab3/zadatak14_jako_povezan.py))
Graf je jako povezan ako se iz S stiže do svih čvorova i iz svakog čvora može vratiti u S. Jedan DFS
iz S pamti `redni_broj` (redosled otkrivanja) i `najmanji` (najmanji redni broj dostižan iz
podstabla). Kad se završi čvor v ≠ S i važi `najmanji[v] == redni_broj[v]`, iz v se ne može nazad,
pa je odgovor `False`. Inače se `najmanji[v]` prenosi roditelju. Na kraju svi čvorovi moraju biti
otkriveni.

### 15. Ojlerov put ([rešenje](../examples/lab3/zadatak15_ima_ojlerov_put.py))
Ojlerov put postoji ako su svi čvorovi sa granama u istoj komponenti i ako čvorova neparnog stepena
ima 0 ili 2. Jedan BFS iz prvog čvora sa granama broji neparne stepene dok obrađuje čvorove. Posle
obilaska svi čvorovi sa granama moraju biti posećeni.

### 16. Put S → M → G ([rešenje](../examples/lab3/zadatak16_put_s_m_g.py))
Dva poziva BFS-a sa skupom zabranjenih čvorova: prvo S → M bez G, pa M → G bez čvorova prvog dela.
Rezultat je spoj ta dva dela. Uz samo dva poziva rešenje nije uvek pronađeno, jer drugi deo nekad
postoji samo uz duži prvi deo.

### 17. Težinski graf sa heuristikom ([rešenje](../examples/lab3/zadatak17_tezinski_graf_sa_heuristikom.py))
Traženje sa uniformnom cenom iz G: red sa prioritetom (`queue.PriorityQueue`) uređen po ceni puta g.
Kad se čvor prvi put izvadi iz reda, njegova cena je najmanja moguća i on se više ne obrađuje. Format
rezultata je onaj koji koristi `a_star`.

### 18. Najudaljeniji čvorovi ([rešenje](../examples/lab3/zadatak18_najudaljeniji_cvorovi.py))
BFS udaljenosti kao u zadatku 3. Na kraju se izdvoje čvorovi sa najvećom udaljenošću.

### 19. Ciklus kroz S i M ([rešenje](../examples/lab3/zadatak19_ciklus_preko_cvora.py))
Dva poziva BFS-a sa skupom zabranjenih čvorova: prvo S → M, pa M → S bez unutrašnjih čvorova prvog
dela. Rezultat je spoj ta dva dela. Ograničenje je isto kao u zadatku 16.

### 20. Težinski graf, dva cilja ([rešenje](../examples/lab3/zadatak20_tezinski_graf_sa_heuristikom_dva_cilja.py))
Kao zadatak 17, ali su oba cilja na početku u redu sa prioritetom sa cenom 0.

---

## Lab 4

Graf stanja se ne pravi unapred. Svaki zadatak je opisan sa četiri stvari:

- **stanje**: nepromenljiva vrednost (`tuple`, `str`, `frozenset`), da bi mogla da bude u skupu i
  ključ rečnika,
- **operator** `nova_stanja(stanje)`: vraća sva stanja do kojih vodi jedan potez,
- **cilj** `cilj(stanje)`: proverava da li je stanje rešenje,
- **heuristika** `h_function(stanje)`: procena koliko je stanje daleko od cilja,
- **algoritam** sa vežbi, u kome je `graph[node]` zamenjeno sa `nova_stanja(node)`, a `dest == end`
  sa `cilj(dest)`.

U lab 4 se koriste **samo algoritmi sa heuristikom**, a nikad širina ni dubina (pravilo:
[prostor_stanja.md](pravila/pretraga/prostor_stanja.md#samo-algoritmi-sa-heuristikom)). Izbor:

- A*, kad se traži najmanji broj poteza, a postoji heuristika koja ne precenjuje,
- prvo-najbolji, kad je bilo koje rešenje dobro, a heuristika dobro procenjuje udaljenost od cilja,
- planinarenje, kad treba postaviti sve delove (domine, figure), a heuristika uređuje sledbenike i
  odbacuje stanja iz kojih se ne može do cilja.

### 1. Master mind ([rešenje](../examples/lab4/zadatak01_master_mind.py))
- Stanje: `tuple` od 4 boje.
- Operator: na jednom mestu kuglica se menja drugom bojom, ako te boje ima van table (na tabli je
  manje od 4).
- Cilj: raspored je jednak ciljnom.
- Algoritam: A*. Heuristika je broj mesta sa pogrešnom bojom. Jedna zamena popravlja najviše jedno
  mesto, pa heuristika ne precenjuje.

### 2. Pioni ([rešenje](../examples/lab4/zadatak02_pioni.py))
- Stanje: `tuple` od 8 brojeva, kolona piona u svakom redu.
- Operator: jedan pion se pomera za jedno polje levo ili desno.
- Cilj: sve kolone su različite.
- Algoritam: A* sa `PriorityQueue`, jer stanja ima 8^8. Heuristika: iz kolone sa k piona bar k − 1
  piona mora da ode u praznu kolonu, a svaki prelazi bar rastojanje do najbliže prazne kolone.

### 3. Pogađanje broja ([rešenje](../examples/lab4/zadatak03_pogadjanje_broja.py))
- Stanje: par (otkriveno, pokušaji), npr. `("2__8__8___28", "82")`.
- Operator: bira se cifra koja još nije birana i otkrivaju se njene pozicije. Posle 9 pokušaja nema
  novih stanja.
- Cilj: nema neotkrivenih pozicija.
- Algoritam: planinarenje. Heuristika je broj neotkrivenih pozicija, pa se prvo bira cifra koja
  otkriva najviše. Broj nema svih 10 cifara (tako kaže tekst), pa je dovoljno 9 pokušaja.

### 4. Domine u krug ([rešenje](../examples/lab4/zadatak04_domine_u_krug.py))
- Stanje: par (niz okrenutih domina, `frozenset` preostalih).
- Operator: prva domina je bilo koja. Posle toga se preostala domina stavlja na desni ili levi kraj,
  okrenuta tako da se uklopi.
- Cilj: nema preostalih domina, a levi kraj niza je jednak desnom.
- Algoritam: planinarenje. Heuristika je broj preostalih domina do kojih se od krajeva niza ne može
  doći preko drugih preostalih domina. Polazi se od dva broja na krajevima, pa svaka preostala domina
  sa dostupnim brojem čini dostupnim i svoj drugi broj. Domina koja ostane nedostupna nikad se neće
  nadovezati, pa se takvi sledbenici obrađuju poslednji.

### 5. Kuglice ([rešenje](../examples/lab4/zadatak05_poredjaj_kuglice.py))
- Stanje: string boja, npr. `"ZCPCZPPCZZPC"`.
- Operator: zamena dve susedne kuglice različite boje.
- Cilj: boja se u nizu menja tačno (broj boja − 1) puta, tj. svaka boja je jedna celina.
- Algoritam: prvo-najbolji. Heuristika: za svaku boju, koliko kuglica druge boje stoji između njene
  prve i poslednje kuglice. Zbir je 0 tačno u cilju. Nalazi rešenje sa 27 zamena (najmanje je 23), jer
  prvo-najbolji ne traži najkraći put. A* sa vežbi bi radio više minuta, jer stanja ima 34650, a čvor
  bira prolaskom kroz ceo otvoreni skup. Zadatak ne traži najmanji broj zamena.

### 6. Najkraći put na tabli ([rešenje](../examples/lab4/zadatak06_najkraci_put.py))
- Stanje: polje `(vrsta, kolona)`.
- Operator: pomeranje gore, dole, levo ili desno, ako je polje na tabli i nije zabranjeno.
- Cilj: figura je na ciljnom polju.
- Algoritam: A*. Heuristika je Menhetn rastojanje do cilja, koje ne precenjuje.

### 7. Tabla 3×3 sa zbirom 15 ([rešenje](../examples/lab4/zadatak07_popuni_tablu.py))
- Stanje: `tuple` od 9 brojeva, 0 je prazno polje.
- Operator: u prvo prazno polje upisuje se cifra koje još nema na tabli. Novo stanje mora biti
  validno: popunjena vrsta ili kolona ima zbir 15, a nepopunjena manji od 15. Tako se loše grane
  odsecaju odmah. Uvek se popunjava prvo prazno polje, da se ista tabla ne bi dobijala na više
  načina.
- Cilj: tabla je popunjena i validna.
- Algoritam: prvo-najbolji. Heuristika je zbir onoga što nepopunjenim vrstama i kolonama fali do 15.

### 8. Žabe ([rešenje](../examples/lab4/zadatak08_zabe.py))
- Stanje: par (lokvanj prve žabe, lokvanj druge žabe).
- Operator: prva žaba skače za 1 ili 2 (po modulu 8). Ako doskoči na drugu, druga skače za
  (skok prve + 2).
- Cilj: druga žaba je na ciljnom lokvanju.
- Algoritam: A*. Druga žaba do cilja ima još d lokvanja u smeru kazaljke, a skače najviše 4, pa mora
  da skoči bar ⌈d / 4⌉ puta. Svaki njen skok izaziva jedan skok prve žabe, pa heuristika ⌈d / 4⌉ ne
  precenjuje i broj skokova je najmanji.

### 9. Slagalica 5×5 ([rešenje](../examples/lab4/zadatak09_slagalica.py))
- Stanje: string od 25 znakova, `.` je prazno polje, a slovo je boja figure.
- Operator: figura koja još nije na tabli postavlja se u nekoj rotaciji tako da njeno prvo polje
  pokrije prvo prazno polje table. Rotacija za 90° je `(v, k) → (k, −v)`, uz pomeranje oblika u
  gornji levi ugao. Prvo prazno polje ionako mora neko da pokrije, pa se ne gubi nijedno rešenje.
- Cilj: nema praznih polja.
- Algoritam: planinarenje. Heuristika je broj praznih polja bez ijednog praznog suseda. Figura ima 5
  povezanih polja, pa takvo polje ne može da pokrije i tabla se više ne može popuniti.

### 10. Domine na tabli ([rešenje](../examples/lab4/zadatak10_domine_na_tabli.py))
- Stanje: par (`tuple` pokrivenosti polja, `frozenset` preostalih domina).
- Operator: domina se stavlja preko prvog nepokrivenog polja i njegovog desnog ili donjeg suseda, ako
  je domina sa ta dva broja među preostalima. Levi i gornji sused prvog nepokrivenog polja su već
  pokriveni, pa se ne gubi nijedno rešenje.
- Cilj: nema preostalih domina.
- Algoritam: planinarenje. Heuristika je broj nepokrivenih polja koja više ne može da pokrije nijedna
  preostala domina (nema nepokrivenog suseda sa kojim bi činilo preostalu dominu).
