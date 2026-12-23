"""Računske vežbe AT3 – Primer 2: Min-Max sa α-β odsecanjem nad stablom

α-β odsecanje sa vežbi (AT3 str. 73–76) nad istim stablom kao Min-Max
(primer01_minimax.py). max_value i min_value prenose granice alpha i beta i
prekidaju obilazak potomaka kada alpha >= beta. Na ilustraciji (str. 77–113)
A ima vrednost 3 i najbolji potez je iz A u B, kao kod Min-Max. Obiđe se 14
čvorova umesto 21 (str. 114).

alpha i beta su parovi (stanje, vrednost), jer je potrebno znati i koje stanje
nosi vrednost (str. 76). Početne vrednosti su (A, 0) i (A, 10), jer su sve
procene između 0 i 10. minimax ovde samo poziva max_value ili min_value, po
tome ko je na potezu.

Napomena: stanja su stringovi umesto objekata klase Symbol (str. 5), jer se
klase ne pišu (opste.md).

Pravila: knowledge/pravila/pretraga/min_max.md
"""


def nova_stanja(stanje):
    stablo = {
        "A": ["B", "C", "D"], "B": ["E", "F"], "C": ["G", "H"], "D": ["I", "J"],
        "E": ["K", "L"], "F": ["M", "N"], "G": ["O"], "H": ["P", "Q"],
        "I": ["R", "S"], "J": ["T", "U"]
    }
    return stablo[stanje] if stanje in stablo else None


def proceni_stanje(stanje):
    procena = {
        "K": 2, "L": 3, "M": 5, "N": 9, "O": 0, "P": 7,
        "Q": 4, "R": 2, "S": 1, "T": 5, "U": 6
    }
    return procena[stanje] if stanje in procena else 0


def max_value(stanje, dubina, alpha, beta):
    lista_novih_stanja = nova_stanja(stanje)
    if dubina == 0 or lista_novih_stanja is None:
        return (stanje, proceni_stanje(stanje))
    else:
        for s in lista_novih_stanja:
            alpha = max(alpha,
                        min_value(s, dubina - 1, alpha, beta),
                        key=lambda x: x[1])
            if alpha[1] >= beta[1]:
                return beta
    return alpha


def min_value(stanje, dubina, alpha, beta):
    lista_novih_stanja = nova_stanja(stanje)
    if dubina == 0 or lista_novih_stanja is None:
        return (stanje, proceni_stanje(stanje))
    else:
        for s in lista_novih_stanja:
            beta = min(beta,
                       max_value(s, dubina - 1, alpha, beta),
                       key=lambda x: x[1])
            if beta[1] <= alpha[1]:
                return alpha
    return beta


def minimax(stanje, dubina, moj_potez, alpha=("A", 0), beta=("A", 10)):
    if moj_potez:
        return max_value(stanje, dubina, alpha, beta)
    else:
        return min_value(stanje, dubina, alpha, beta)


if __name__ == "__main__":
    print(minimax("A", 3, True))
    # očekivano: ('L', 3), isto kao Min-Max; obiđeni su A B E K L F M C G O D I R S
    # (14 čvorova), a H, P, Q, J, T, U i N su odsečeni
