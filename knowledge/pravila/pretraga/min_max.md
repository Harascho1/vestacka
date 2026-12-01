# Min-Max i α-β odsecanje (AT3)

Za projekat, faza III. Kod sa vežbi je iks-oks (AT3 str. 122–131). Piše se **red po red**, a
menjaju se samo funkcije problema (`nova_stanja`, `igraj`, `kraj`, `oceni`).

Kod koji se pokreće: [Min-Max nad stablom](../../../examples/vezbe/at3/primer01_minimax.py),
[α-β nad stablom](../../../examples/vezbe/at3/primer02_alfa_beta.py) (AT3 str. 4–114) i
[iks-oks](../../../examples/vezbe/at3/primer03_iks_oks.py) (str. 116–131).

## Min-Max (AT3 str. 126)

```python
def max_stanje(lsv):
    return max(lsv, key=lambda x: x[1])


def min_stanje(lsv):
    return min(lsv, key=lambda x: x[1])


def minimax(stanje, dubina, moj_potez, potez=None):
    if abs(kraj(stanje)) == 10 or full(stanje):
        return (potez, kraj(stanje))
    igrac = X if moj_potez else O
    funkcija_min_max = max_stanje if moj_potez else min_stanje
    lista_poteza = list(nova_stanja(stanje))
    if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
        return (potez, oceni(stanje))
    return funkcija_min_max([minimax(igraj(x, igrac, stanje), dubina - 1,
                                     not moj_potez, x if potez is None else potez)
                             for x in lista_poteza])
```

## α-β (AT3 str. 127–129)

```python
def max_value(stanje, dubina, alpha, beta, potez=None):
    if abs(kraj(stanje)) == 10 or full(stanje):
        return (potez, kraj(stanje))
    lista_poteza = list(nova_stanja(stanje))
    if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
        return (potez, oceni(stanje))
    else:
        for s in lista_poteza:
            alpha = max(alpha, min_value(igraj(s, X, stanje), dubina - 1,
                                         alpha, beta, s if potez is None else potez),
                        key=lambda x: x[1])
            if alpha[1] >= beta[1]:
                return beta
    return alpha


def min_value(stanje, dubina, alpha, beta, potez=None):
    if abs(kraj(stanje)) == 10 or full(stanje):
        return (potez, kraj(stanje))
    lista_poteza = list(nova_stanja(stanje))
    if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
        return (potez, oceni(stanje))
    else:
        for s in lista_poteza:
            beta = min(beta, max_value(igraj(s, O, stanje), dubina - 1,
                                       alpha, beta, s if potez is None else potez),
                       key=lambda x: x[1])
            if beta[1] <= alpha[1]:
                return alpha
    return beta


def minimax_alpha_beta(stanje, dubina, moj_potez, alpha=(None, -10), beta=(None, 10)):
    if moj_potez:
        return max_value(stanje, dubina, alpha, beta)
    else:
        return min_value(stanje, dubina, alpha, beta)
```

## Pravila

- **Vrednost je par `(potez, vrednost)`**, a ne samo broj. `alpha` i `beta` su takođe parovi, jer
  je potrebno znati i koji potez nosi vrednost (AT3 str. 76).
- Najbolji par se bira sa `max(lsv, key=lambda x: x[1])` i `min(lsv, key=lambda x: x[1])`, a u
  α-β sa `max(alpha, ..., key=lambda x: x[1])`. Ne piše se petlja koja traži maksimum.
- **Prvi potez se prenosi naniže** sa `x if potez is None else potez` (u α-β `s if ...`). Tako
  rezultat sa vrha nosi potez koji treba odigrati sada.
- Početne `alpha` i `beta` su parovi sa granicama ocene: `alpha=(None, -10)`, `beta=(None, 10)`.
  Granice se menjaju tako da obuhvate najmanju i najveću ocenu u projektu.
- `minimax_alpha_beta` je samo „proxy”: po igraču poziva `max_value` ili `min_value` (AT3 str. 76).
- Kraj igre se proverava **pre** dubine: `abs(kraj(stanje)) == 10 or full(stanje)`, pa
  `dubina == 0`.
- Na potezu je MAX kad je `moj_potez` `True` (računar), a MIN kad je `False` (AT3 str. 11).
- Rekurzija je ovde dozvoljena, jer dubinu ograničava argument `dubina` (`[F5]`).
- Funkcije problema imaju imena sa vežbi ([imena.md](../imena.md#funkcije-problema-lab-4-i-projekat)):
  `nova_stanja`, `igraj`, `kraj`, `full`, `oceni`, `validno`, `print_table`, `igra`.
- `igraj` vraća **novo** stanje i ne menja staro (AT3 str. 123, `[F2]`).
- Ispis i unos su samo u `print_table` i `igra` (AT3 str. 130–131), a ne u algoritmu.
