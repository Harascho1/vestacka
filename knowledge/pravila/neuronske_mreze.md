# Neuronske mreže (lab 7)

Tekst lab 7 traži da se „u PyTorch okviru implementiraju potrebne klase”, podaci iz CSV fajla
predobrade i podele na trening, validacioni i test skup, i obuči više modela `[L7]`. Rešenja u
`labs/lab7/` su izmena koda sa računskih vežbi NM `[N1]` `[N2]`, koji je u
[examples/neuronske_mreze/](../../examples/neuronske_mreze/). Spisak rešenja i rezultati:
[pregled_resenja.md](../pregled_resenja.md).

## Šta se preuzima sa vežbi

Imena sa slajda se ne menjaju.

| Ime | Uloga | Izvor |
|---|---|---|
| `HeartDataset`, `StudentDataset` | skup podataka, kao `CarDataset`; ima `x` i `y` | NM str. 43 |
| `Model1` | dva skrivena sloja (64 i 32) sa ReLU | NM str. 45 |
| `Model2`, `Model3`, `Model4` | redom dodaju dropout, inicijalizaciju težina i normalizaciju paketa | `primer 1/models.py` |
| `train`, `train_one_epoch`, `evaluate`, `test` | obučavanje i provera | NM str. 48–55 |
| `loader`, `loss_fn`, `optimizer`, `prediction`, `logits`, `best_model`, `best_val_loss` | promenljive | NM str. 48–71 |

## Odstupanja od ostalih pravila

- **Klase i metode.** Pišu se samo klase izvedene iz `Dataset` i `nn.Module`, sa metodama
  `__init__`, `__len__`, `__getitem__`, `forward` i `_init_weights`. Drugih klasa nema. Izvor:
  `[L7]`, `[N1]`.
- **`print` u funkciji `train`.** Tekst traži ispis greške posle svake epohe, a slajd ispisuje u
  `train`. Ostale funkcije nemaju `print`. Izvor: `[L7]`, NM str. 49.
- **Model se menja.** `train` menja težine prosleđenog modela, jer tako radi `optimizer.step()`.
  Vraća kopiju iz najbolje epohe (`copy.deepcopy`). Izvor: `[N1]`.

Bez anotacija tipova i bez konstanti modula, kao i drugde: `NUM_FEATURES`, `HIDDEN_1` i `HIDDEN_2`
sa slajda su argumenti `num_features`, `hidden_1` i `hidden_2` `[F1]`.

## Predobrada

- **Tekstualne kolone** postaju brojevi 0, 1, 2, ... (`kodiraj`, rečnik po koloni). Vrednosti koje
  imaju redosled (`Poor`, `Fair`, `Good`) dobijaju brojeve tim redom. Izvor: NM str. 40; redosled
  je odluka, da veći broj znači više.
- **Podela** je 0,7 : 0,15 : 0,15, posle mešanja (`podeli`). Izvor: NM str. 40.
- **Normalizacija** na [0, 1] radi se za svaki skup nezavisno (`normalizuj`). Izvor: NM str. 40.
  Mana: ako maksimum kolone nije isti u sva tri skupa, isti podatak dobija različitu vrednost. U
  zadatku 2 to povećava grešku na nekim podelama; sa min i max iz trening skupa greška je manja i
  stabilnija.
- **Vrednost koja nije izmerena** (nula u `RestingBP` i `Cholesterol`) menja se medijanom skupa
  (`popuni_nule`). Izvor: odluka, jer pritisak i holesterol ne mogu da budu 0.
- **`None` u `student.csv`** je kategorija, pa se čita sa `keep_default_na=False`. Izvor: odluka,
  jer bi pandas od nje napravio `NaN`.

## Obučavanje i ocena

- **Greška epohe** je prosek po svim redovima: `total_loss += loss.item() * len(x)`, pa deljenje
  sa `len(loader.dataset)`. Ne piše se `total_loss = loss.item()` iz primera 1, jer je to greška
  samo poslednjeg paketa. Izvor: NM str. 69–71.
- **Funkcija greške:** `nn.CrossEntropyLoss` za klasifikaciju (dva izlaza), `nn.MSELoss` za
  regresiju (jedan izlaz). Izvor: NM str. 32, 48 i 67.
- **Najbolja epoha** se bira na validacionom skupu, a test skup se koristi jednom, za sačuvani
  model `[L7]`.
- `torch.manual_seed(43)` se zove pre svakog modela, pa rezultat ne zavisi od redosleda modela
  (odluka; vrednost 43 je sa slajda 47).
- Sačuvani modeli (`labs/lab7/*.pt`) nisu u gitu, jer ih pokretanje ponovo napravi (odluka).

## Biblioteke

`copy`, `pandas`, `torch`, `torch.nn` i `torch.utils.data`, uvezene kao na slajdu (NM str. 41).
Samo za lab 7.
