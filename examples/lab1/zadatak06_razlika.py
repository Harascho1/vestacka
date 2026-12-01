"""Lab vežba 1 – Zadatak 6: razlika

Vraća listu svih elemenata prve liste koji se ne nalaze u drugoj listi
(elementi mogu biti bilo kog tipa).
"""


def razlika(prva, druga):
    return [x for x in prva if x not in druga]


# def razlikaORM(prva, druga):

if __name__ == "__main__":
    print(razlika([1, 4, 6, "2", "6"], [4, 5, "2"]))
    # očekivano: [1, 6, '6']
