"""Računske vežbe AT3 – Primer 3: iks-oks (Min-Max i α-β)

Iks-oks sa vežbi (AT3 str. 116–131). Dva igrača, X i O, naizmenično stavljaju
svoj znak na tablu 3x3. Pobeđuje ko prvi popuni vrstu, kolonu ili dijagonalu.

- Stanje je tabla, lista od 3 liste, sa "X", "O" ili None (str. 119).
- nova_stanja daje slobodna polja, (vrsta, kolona), a igraj vraća novu tablu
  sa odigranim potezom i ne menja staru (str. 123).
- kraj vraća 10 kad pobedi X, -10 kad pobedi O, a inače 0. full proverava da
  li je tabla puna (str. 124).
- oceni je heuristika: zbir znakova X u linijama u kojima nema O, minus zbir
  znakova O u linijama u kojima nema X (str. 125).
- minimax (str. 126) i minimax_alpha_beta (str. 127–129) vraćaju par
  (potez, vrednost). Prvi potez se prenosi naniže, pa par sa vrha kaže koji
  potez treba odigrati sada.
- igra (str. 131) igra obe strane minimax-om i štampa tablu posle svakog
  poteza. X je MAX, a O je MIN.

Napomena: na slajdu su X i O objekti klase Symbol (AT3 str. 5) i porede se sa
`is`. Ovde su stringovi "X" i "O" i porede se sa `==`, jer se klase ne pišu, a
`is` se koristi samo sa None (opste.md, zamene.md). Anotacije `pos: tuple` i
`stanje: list[list]` su izostavljene (opste.md).

Pravila: knowledge/pravila/pretraga/min_max.md
"""


def validno(pos):
    return 3 > pos[0] >= 0 and 3 > pos[1] >= 0


# Omogućava proveru da li je na zadatom polju X, O ili None
def polje_ima(pos, igrac, stanje):
    return validno(pos) and stanje[pos[0]][pos[1]] == igrac


def nova_stanja(stanje):
    for i in range(0, 3):
        for j in range(0, 3):
            if polje_ima((i, j), None, stanje):
                yield (i, j)


def igraj(pos, igrac, stanje):
    if polje_ima(pos, None, stanje):
        return [[igrac if pos[0] == i and pos[1] == j else stanje[i][j]
                 for j in range(0, 3)] for i in range(0, 3)]
    return stanje


def kraj(stanje):
    glavna_dijagonala = [stanje[x][x] for x in range(0, 3)]
    sporedna_dijagonala = [stanje[x][2 - x] for x in range(0, 3)]
    transponovano_stanje = [[x[pos] for x in stanje] for pos in range(0, 3)]
    sve = [glavna_dijagonala, sporedna_dijagonala] + stanje + transponovano_stanje
    if any([x.count("X") == 3 for x in sve]):
        return 10
    if any([x.count("O") == 3 for x in sve]):
        return -10
    return 0


def full(stanje):
    return not any(None in x for x in stanje)


def oceni(stanje):
    glavna_dijagonala = [stanje[x][x] for x in range(0, 3)]
    sporedna_dijagonala = [stanje[x][2 - x] for x in range(0, 3)]
    transponovano_stanje = [[x[pos] for x in stanje] for pos in range(0, 3)]
    sve = [glavna_dijagonala, sporedna_dijagonala] + stanje + transponovano_stanje
    if kraj(stanje) != 0 or full(stanje):
        return kraj(stanje)
    return (sum([x.count("X") if x.count("O") == 0 else 0 for x in sve]) -
            sum([x.count("O") if x.count("X") == 0 else 0 for x in sve]))


def max_stanje(lsv):
    return max(lsv, key=lambda x: x[1])


def min_stanje(lsv):
    return min(lsv, key=lambda x: x[1])


def minimax(stanje, dubina, moj_potez, potez=None):
    if abs(kraj(stanje)) == 10 or full(stanje):
        return (potez, kraj(stanje))
    igrac = "X" if moj_potez else "O"
    funkcija_min_max = max_stanje if moj_potez else min_stanje
    lista_poteza = list(nova_stanja(stanje))
    if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
        return (potez, oceni(stanje))
    return funkcija_min_max([minimax(igraj(x, igrac, stanje), dubina - 1,
                                     not moj_potez, x if potez is None else potez)
                             for x in lista_poteza])


def max_value(stanje, dubina, alpha, beta, potez=None):
    if abs(kraj(stanje)) == 10 or full(stanje):
        return (potez, kraj(stanje))
    lista_poteza = list(nova_stanja(stanje))
    if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
        return (potez, oceni(stanje))
    else:
        for s in lista_poteza:
            alpha = max(alpha, min_value(igraj(s, "X", stanje), dubina - 1,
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
            beta = min(beta, max_value(igraj(s, "O", stanje), dubina - 1,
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


def print_repr(symbol):
    return (f'{symbol} '
            if symbol in ["X", "O"]
            else ' ')


def print_table(stanje):
    board = [print_repr(x) for y in stanje for x in y]
    print("""╔═══╦═══╦═══╗
║ {}║ {}║ {}║
╠═══╬═══╬═══╣
║ {}║ {}║ {}║
╠═══╬═══╬═══╣
║ {}║ {}║ {}║
╚═══╩═══╩═══╝""".format(*board))


def igra(tabla, igrac, potez, dubina):
    print_table(tabla)
    while (kraj(tabla) == 0 and not full(tabla)):
        min_max_result = minimax(tabla, dubina, potez)
        min_max_alpha_beta_result = minimax_alpha_beta(tabla, dubina, potez)
        print(f"Min-Max: {min_max_result}")
        print(f"Min-Max α-β: {min_max_alpha_beta_result}")
        naj = min_max_result[0]
        tabla = igraj(naj, igrac, tabla)
        print_table(tabla)
        igrac = "O" if igrac == "X" else "X"
        potez = not potez
    pobednik = ("X" if kraj(tabla) == 10 else
                ("O" if kraj(tabla) == -10 else
                 "Nerešeno"))
    print(f"Pobednik je: {pobednik}")


if __name__ == "__main__":
    tabla = [[None, None, None],
             [None, None, None],
             [None, None, None]]
    xo = input("Uneti igrača (X ili O): ")
    igrac = ("O" if xo == "O" or xo == "o" else "X")
    potez = True if igrac == "X" else False
    d = input("Uneti dubinu (1-9): ")
    dubina = int(d) if (len(d) == 1
                        and d >= "1"
                        and d <= "9") else 9
    igra(tabla, igrac, potez, dubina)
    # očekivano za ulaz X i 9: potezi (0, 0), (1, 1), (0, 1), (0, 2), (2, 0),
    # (1, 0), (1, 2), (2, 1), (2, 2), svaki sa vrednošću 0; Min-Max i α-β
    # uvek daju isti potez, a na kraju "Pobednik je: Nerešeno"
