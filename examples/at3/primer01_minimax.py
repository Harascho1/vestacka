"""Računske vežbe AT3 – Primer 1: Min-Max nad stablom

Min-Max sa vežbi (AT3 str. 6–11) nad stablom sa ilustracije (str. 12–71).
Stanja su čvorovi stabla, nova_stanja vraća potomke čvora (None za list), a
proceni_stanje vraća vrednost lista. Na potezu je MAX kada je moj_potez True
(računar), a MIN kada je False.

Vrednost je par (stanje, procena). minimax vraća par sa lista koji nosi
vrednost: za A to je (L, 3). Na ilustraciji (str. 71) A ima vrednost 3, a
najbolji potez vodi iz A u B, jer je L u podstablu B (A → B → E → L).

Napomena: na slajdu su stanja objekti klase Symbol (str. 5), da bi se pisalo
A umesto "A". Ovde su stringovi, jer se klase ne pišu (opste.md).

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


def max_stanje(lsv):
    return max(lsv, key=lambda x: x[1])


def min_stanje(lsv):
    return min(lsv, key=lambda x: x[1])


def minimax(stanje, dubina, moj_potez):
    lista_poteza = nova_stanja(stanje)
    min_max_stanje = max_stanje if moj_potez else min_stanje
    if dubina == 0 or lista_poteza is None:
        return (stanje, proceni_stanje(stanje))
    return min_max_stanje([minimax(x, dubina - 1, not moj_potez) for x in lista_poteza])


if __name__ == "__main__":
    print(minimax("A", 3, True))
    # očekivano: ('L', 3)
    print([minimax(x, 2, False) for x in nova_stanja("A")])
    # očekivano: [('L', 3), ('O', 0), ('R', 2)] (vrednosti B3, C0, D2 sa str. 71)
