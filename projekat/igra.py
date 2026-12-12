"""Borba za teritoriju - logika igre.

Stanje igre je recnik sa kljucevima "palette", "board" i "current_player".
Polje table je [boja, vlasnik], a vlasnik je NEUTRALNO, P1 ili P2.
"""
import queue
import random

NEUTRALNO, P1, P2 = 0, 1, 2

# Privremena paleta; kasnije se zamenjuje zvanicnom.
PALETA = (
    "#E96F50", "#F4CA58", "#A7D36A", "#9671C4", "#F39C4A",
    "#42B5C4", "#4E77C4", "#D86AA6", "#8D6E63", "#78909C",
    "#2E7D52", "#1F3A5F", "#9E2A3F", "#B5B82E", "#F7B6A6",
)


def ucitaj_paletu(k):
    return {i: PALETA[i] for i in range(k)}


def napravi_pocetno_stanje(n, k, prvi_igrac):
    if not 2 <= n <= 30:
        raise ValueError("N mora biti od 2 do 30.")
    if not 2 <= k <= 15:
        raise ValueError("K mora biti od 2 do 15.")
    if prvi_igrac not in (P1, P2):
        raise ValueError("Prvi igrač mora biti P1 ili P2.")
    tabla = [[[random.randrange(k), NEUTRALNO] for _ in range(n)] for _ in range(n)]
    tabla[0][0][1] = P1
    tabla[n - 1][n - 1][1] = P2
    return {"palette": ucitaj_paletu(k), "board": tabla, "current_player": prvi_igrac}


def u_granicama(n, poz):
    r, c = poz
    return 0 <= r < n and 0 <= c < n


def susedi(n, poz):
    r, c = poz
    kandidati = ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
    return [p for p in kandidati if u_granicama(n, p)]


def region(stanje, igrac):
    return [(r, c)
            for r, red in enumerate(stanje["board"])
            for c, (_, vlasnik) in enumerate(red)
            if vlasnik == igrac]


def boja_regiona(stanje, igrac):
    polja = region(stanje, igrac)
    if not polja:
        return None
    r, c = polja[0]
    return stanje["board"][r][c][0]


def velicina_regiona(stanje, igrac):
    return len(region(stanje, igrac))


def protivnik(igrac):
    return P2 if igrac == P1 else P1


def dozvoljeni_potezi(stanje, igrac):
    tabla = stanje["board"]
    n = len(tabla)
    boje, dodiruju_se = set(), False
    for poz in region(stanje, igrac):
        for r, c in susedi(n, poz):
            boja, vlasnik = tabla[r][c]
            if vlasnik == NEUTRALNO:
                boje.add(boja)
            elif vlasnik == protivnik(igrac):
                dodiruju_se = True
    if dodiruju_se:
        boje.add(boja_regiona(stanje, protivnik(igrac)))
    return sorted(boje)


def kraj_igre(stanje):
    """Vraca (kraj, pobednik); pobednik je None ako je nereseno ili nije kraj."""
    velicina1 = velicina_regiona(stanje, P1)
    velicina2 = velicina_regiona(stanje, P2)
    if velicina1 == 0:
        return True, P2
    if velicina2 == 0:
        return True, P1
    if dozvoljeni_potezi(stanje, stanje["current_player"]):
        return False, None
    if velicina1 == velicina2:
        return True, None
    return True, P1 if velicina1 > velicina2 else P2


def validan_potez(stanje, igrac, boja):
    return boja in dozvoljeni_potezi(stanje, igrac)


def dodiruju_se(stanje):
    """Da li neko polje regiona P1 ima susedno polje koje pripada P2."""
    tabla = stanje["board"]
    n = len(tabla)
    return any(tabla[r][c][1] == P2
               for poz in region(stanje, P1)
               for r, c in susedi(n, poz))


def odigraj_potez(stanje, boja):
    """Operator promene stanja: vraca novo stanje posle poteza igraca na potezu."""
    igrac = stanje["current_player"]
    if not validan_potez(stanje, igrac, boja):
        raise ValueError("Potez nije dozvoljen.")
    tabla = stanje["board"]
    n = len(tabla)
    polja = region(stanje, igrac)
    # Protivnik se preuzima samo ako se regioni dodiruju pre poteza.
    if dodiruju_se(stanje) and boja == boja_regiona(stanje, protivnik(igrac)):
        polja = polja + region(stanje, protivnik(igrac))
    # Obilazak po sirini od svih polja regiona, kroz neutralna polja izabrane boje.
    queue_nodes = queue.Queue(n * n)
    visited = set()
    for node in polja:
        visited.add(node)
        queue_nodes.put(node)
    while not queue_nodes.empty():
        node = queue_nodes.get()
        for dest in susedi(n, node):
            r, c = dest
            if dest not in visited and tabla[r][c] == [boja, NEUTRALNO]:
                visited.add(dest)
                queue_nodes.put(dest)
    nova_tabla = [[[boja, igrac] if (r, c) in visited else list(polje)
                   for c, polje in enumerate(red)]
                  for r, red in enumerate(tabla)]
    return {"palette": stanje["palette"], "board": nova_tabla,
            "current_player": protivnik(igrac)}


def sledeca_stanja(stanje):
    """Vraca listu parova (boja, novo stanje), po jedan za svaku dozvoljenu boju."""
    return [(boja, odigraj_potez(stanje, boja))
            for boja in dozvoljeni_potezi(stanje, stanje["current_player"])]
