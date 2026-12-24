# Imena funkcija i promenljivih

## Opšta pravila

- **Ime iz koda sa vežbi se ne menja.** Kad se piše deo algoritma koji postoji na vežbama, imena
  su ista kao na slajdu, i kad bi neko drugo ime bilo jasnije.
- Imena iz AT1 i AT2 su na engleskom (`node`, `dest`, `visited`) i takva ostaju. Ne prevode se
  (`cvor`, `posecen`).
- **Novo ime** (nova funkcija, novi argument, nova promenljiva) je opisno, na srpskom, u
  `snake_case`, kao u AT3: `lista_poteza`, `glavna_dijagonala`, `transponovano_stanje`.
- **Izuzetak: `event`.** Argument funkcije ili metode koju tkinter poziva na događaj (preko
  `bind`) uvek se zove `event`, na engleskom: `def _klik_paleta(self, event):`. Ne piše se
  `dogadjaj`, `e` ni `evt`. Tako ga zove dokumentacija tkinter-a. Izuzetak važi samo za ovo
  ime, a ostala nova imena u GUI-ju su i dalje na srpskom (odluka, Luka).
- Imena su **bez dijakritika**: `igrac`, `udaljenost`, `obradjeni`, a ne `igrač` (AT3 str. 123).
- Novo ime ne sme da bude engleska varijanta imena koje vežbe već imaju (vidi tabele ispod).

## Lab 1

| Šta | Pravilo | Izvor |
|---|---|---|
| ime funkcije | tačno ime iz teksta zadatka, a ne iz primera (zadatak 7: tekst kaže `saberi`, primer `operacija`) | LAB1 `[L1]` |
| argument koji je lista | `lista` | PY1 str. 40 |
| dve liste, rečnik | `prva`, `druga`; `recnik` | odluka (lab 1, zadaci 6, 12, 14, 16) |
| parametri `lambda` izraza | `x`, `y` | PY2 str. 19–60 |
| akumulator u `reduce` | `acc` ili `x` | PY2 str. 4 (`acc`), str. 45 (`x`) |
| promenljiva comprehension-a | jedno slovo (`x`, a za par `x, y`); za ugnježdenu listu `item for sublist in lista for item in sublist` | PY2 str. 57–60 |

## Kostur pretrage (AT1)

| Ime | Uloga | Ne piše se |
|---|---|---|
| `graph` | graf, argument | `g`, `graf` (osim u A*), `adj` |
| `start` | početni čvor | `source`, `s`, `pocetak` |
| `end` | ciljni čvor | `goal`, `target`, `cilj` |
| `node` | čvor koji se obrađuje | `current`, `cur`, `u`, `cvor` |
| `dest` | sledbenik čvora `node` | `neighbor`, `succ`, `child`, `v` |
| `visited` | skup posećenih čvorova | `seen`, `explored`, `poseceni` |
| `prev_nodes` | rečnik prethodnika | `parent`, `came_from`, `prethodni` |
| `prev` | prethodnik pri građenju puta | `p`, `cur` |
| `path` | put, lista čvorova | `put`, `result`, `route` |
| `found_dest` | zastavica da je cilj nađen | `found`, `done`, `nadjen` |
| `queue_nodes` | `queue.Queue` čvorova (širina) | `q`, `frontier`, `red` |
| `stack_nodes` | `queue.LifoQueue` čvorova (dubina, planinarenje) | `stack`, `s`, `stek` |
| `priority_queue` | `queue.PriorityQueue` (prvo-najbolji) | `pq`, `heap` |
| `destinations` | lista parova `(h, čvor)` u planinarenju | `succs`, `children` |
| `element` | jedan par `(h, čvor)` pre `append` | `pair`, `item` |
| `dest_heur` | par `(h, čvor)` u petlji planinarenja | `d`, `h_dest` |

Imena koja nisu na vežbama, a rešenja ih koriste (odluka):

| Ime | Uloga |
|---|---|
| `queue_paths`, `stack_paths` | red ili stek puteva, kad je u redu put umesto čvora |
| `cilj` | funkcija koja proverava ciljno stanje (lab 4); vežbe nemaju ime za nju, a `[L4]` traži posebnu funkciju |

## A* (AT2)

| Ime | Uloga | Ne piše se |
|---|---|---|
| `a_star` | ime funkcije (može se promeniti u ime iz zadatka) | `astar`, `a_star_search` |
| `graf` | graf sa heuristikom i cenama | `graph` |
| `found_end` | zastavica (u A* nije `found_dest`) | `found_dest` |
| `open_set`, `closed_set` | otvoreni i zatvoreni skup | `open_list`, `frontier`, `closed` |
| `g` | rečnik cene od starta | `g_score`, `cost_so_far`, `cena` |
| `next_node` | kandidat u petlji izbora čvora | `n`, `candidate` |
| `m`, `cost` | sledbenik i cena grane (A* nad grafom, str. 10) | `neighbor`, `weight` |
| `destination` | sledbenik (A* nad stanjima, str. 32) | `dest`, `child` |
| `h_function` | funkcija heuristike | `h`, `heuristic`, `heuristika` |
| `tabla` | tabla problema | `board`, `grid` |

## Funkcije problema (lab 4 i projekat)

| Ime | Uloga | Izvor | Ne piše se |
|---|---|---|---|
| `nova_stanja(stanje, ...)` | operator promene stanja | AT3 str. 7, 123 | `successors`, `expand`, `neighbors` |
| `get_destination(node, tabla)` | operator, varijanta iz problema konja | AT2 str. 34 | `get_moves` |
| `validno(pos)`, `valid_move(node, tabla)` | provera ispravnosti | AT3 str. 122, AT2 str. 34 | `is_valid`, `ok` |
| `cilj(stanje, ...)` | provera ciljnog stanja | odluka (gore) | `is_goal`, `goal_test` |
| `h_function(node)` | heuristika za A* | AT2 str. 35 | `heuristic` |
| `igraj(pos, igrac, stanje)` | odigravanje poteza, vraća novo stanje | AT3 str. 123 | `make_move`, `apply` |
| `kraj(stanje)` | ocena kraja igre | AT3 str. 124 | `game_over`, `winner` |
| `full(stanje)` | da li je tabla puna | AT3 str. 124 | `is_full` |
| `proceni_stanje(stanje)`, `oceni(stanje)` | heuristika za Min-Max | AT3 str. 8, 125 | `evaluate`, `score` |
| `polje_ima(pos, igrac, stanje)` | šta je na polju | AT3 str. 122 | `get_cell` |
| `print_table(stanje)`, `igra(...)` | prikaz i tok igre | AT3 str. 130–131 | `draw`, `main_loop` |

Promenljive: `stanje` (ne `state`), `tabla` (ne `board`), `igrac` (ne `player`), `potez` (ne
`move`), `dubina` (ne `depth`), `pos` za polje `(vrsta, kolona)`.

## Min-Max (AT3)

| Ime | Uloga |
|---|---|
| `minimax(stanje, dubina, moj_potez, potez=None)` | Min-Max bez odsecanja (str. 126) |
| `max_value`, `min_value` | α-β funkcije (str. 127–128) |
| `minimax_alpha_beta` | proxy za α-β (str. 129) |
| `max_stanje(lsv)`, `min_stanje(lsv)` | izbor najboljeg para (str. 9–10, 126) |
| `lsv` | lista parova `(potez, vrednost)` |
| `lista_poteza` | lista mogućih poteza |
| `moj_potez` | `True` kad je na potezu računar (MAX) |
| `funkcija_min_max` | `max_stanje` ili `min_stanje`, po igraču (str. 126) |
| `alpha`, `beta` | parovi `(potez, vrednost)`, a ne brojevi |
| `s` | potez u petlji α-β funkcija |

## Neuronske mreže (NM)

Imena sa slajdova NM se ne menjaju, a spisak je u
[neuronske_mreze.md](neuronske_mreze.md#šta-se-preuzima-sa-vežbi).

## Genetski algoritmi (GA)

Imena sa slajdova GA str. 12–20 se ne menjaju ([genetski.md](genetski.md)).

| Ime | Uloga | Ne piše se |
|---|---|---|
| `hromozom`, `h` | jedna jedinka, lista gena | `individual`, `chromosome` |
| `jedinka` | jedinka u petlji ruleta | `ind` |
| `populacija` | lista hromozoma | `pop`, `population` |
| `fitnesi`, `f` | lista dobrota populacije i dobrota u petlji | `dobrote`, `scores` |
| `fitnes(hromozom, ...)` | funkcija dobrote | `dobrota`, `fitness` |
| `roditelj1`, `roditelj2`, `r1`, `r2` | roditelji | `parent1`, `otac`, `majka` |
| `potomak1`, `potomak2`, `p1`, `p2` | potomci | `child`, `dete` |
| `tacka` | tačka prelaska | `point`, `cut` |
| `nova` | nova generacija | `next_gen`, `nova_populacija` |
| `poredak` | indeksi sortirani po dobroti | `order`, `indeksi` |
| `ukupno`, `r`, `zbir` | rulet: zbir dobrota, slučajna tačka, tekući zbir | `total`, `suma` |
| `najbolje_resenje`, `najbolji_fitnes` | najbolje rešenje do sada | `best` |
| `velicina_populacije`, `broj_generacija`, `verovatnoca_ukrstanja`, `verovatnoca_mutacije`, `broj_elitnih`, `seed` | parametri, imena konstanti sa slajda malim slovima | `n`, `pc`, `pm` |

Imena koja nisu na slajdu, a rešenja ih koriste (odluka):

| Ime | Uloga |
|---|---|
| `rangiranje(fitnesi)`, `rangovi` | rangovi 1..n za izbor rangiranjem |
| `ukrstanje_dve_tacke`, `ukrstanje_tri_tacke`, `prva`, `druga`, `treca` | rekombinacija sa više tačaka i njene tačke |
| `dopuna` | permutaciona rekombinacija sa više tačaka |
| `broj_zamenjenih`, `preziveli`, `fitnesi_prezivelih` | metod stabilnog stanja |
| `geni` | svi geni permutacije, npr. brojevi gradova |
| `istorija`, `istorija_u_tekst` | najbolja i prosečna dobrota po generaciji i njen ispis |
| `ukrstanje_maskom`, `maska` | rekombinacija maskom u primerima sa slajdova |
