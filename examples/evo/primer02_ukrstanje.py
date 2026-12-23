"""Predavanje EVO – Primer 2: rekombinacija (ukrštanje)

Primeri rekombinacije sa predavanja „Evolucioni pristupi: genetski
algoritmi”: maska ukrštanja određuje od kog roditelja potomak uzima koji gen
(str. 38). Jedna tačka prelaska: maska počinje sa n jedinica (str. 39–41).
Dve tačke prelaska: maska počinje sa n0 nula, pa n1 jedinica (str. 42–43).
Uniformno: maska je slučajna (str. 44–45). Pregled za binarno kodiranje je na
str. 46, permutaciono kodiranje na str. 47, a kodiranje vrednostima na str.
48. Pravila: knowledge/pravila/genetski.md.

Predavanje nema kod, pa je kod naš. U maski 1 znači gen iz prvog roditelja, a
0 gen iz drugog. Prvi potomak uzima gene po maski, a drugi obrnuto.
Permutaciono kodiranje: potomak zadržava gene prvog roditelja gde je u maski 1,
a ostala mesta popunjava genima drugog roditelja kojih još nema, redom kojim
su u drugom roditelju (str. 47).

Napomena: na str. 43 prvi potomak ima krajeve prvog roditelja, a sredinu
drugog, tj. jedinica u maski tamo znači gen iz drugog roditelja. Ovde 1 uvek
znači gen iz prvog roditelja, pa su potomci isti, ali obrnutim redom.
Napomena: str. 46 ne daje drugog potomka (P2: ??) za dve tačke i za
uniformno ukrštanje. Kod ga računa. Tačke prelaska su posle 5. i 11. gena,
kao crte na slajdu. Maska uniformnog ukrštanja nije data, pa se dobija iz P1:
1 gde P1 ima gen prvog roditelja. Drugi potomak na svakom mestu ima gen
drugog roditelja.
Napomena: na str. 48 potomak počinje genima R2, a nastavlja genima R1, pa je
maska 00111.
"""


def hromozom_iz_teksta(tekst):
    return [int(c) for c in tekst]


def hromozom_u_tekst(hromozom):
    return "".join(str(g) for g in hromozom)


def maska_jedna_tacka(duzina, n):
    return [1] * n + [0] * (duzina - n)


def maska_dve_tacke(duzina, n0, n1):
    return [0] * n0 + [1] * n1 + [0] * (duzina - n0 - n1)


def maska_iz_potomka(roditelj1, potomak):
    return [1 if g == p else 0 for g, p in zip(roditelj1, potomak)]


def ukrstanje_maskom(roditelj1, roditelj2, maska):
    potomak1 = [g1 if m == 1 else g2 for g1, g2, m in zip(roditelj1, roditelj2, maska)]
    potomak2 = [g2 if m == 1 else g1 for g1, g2, m in zip(roditelj1, roditelj2, maska)]
    return potomak1, potomak2


def dopuna(roditelj1, roditelj2, maska):
    zadrzani = [g for g, m in zip(roditelj1, maska) if m == 1]
    ostali = iter([g for g in roditelj2 if g not in zadrzani])
    return [g if m == 1 else next(ostali) for g, m in zip(roditelj1, maska)]


def ukrstanje_permutacija(roditelj1, roditelj2, maska):
    return dopuna(roditelj1, roditelj2, maska), dopuna(roditelj2, roditelj1, maska)


def ukrstanje_u_tekst(naslov, roditelj1, roditelj2, maska, potomci, u_tekst):
    redovi = list()
    redovi.append(naslov)
    redovi.append(f"  R1:    {u_tekst(roditelj1)}")
    redovi.append(f"  R2:    {u_tekst(roditelj2)}")
    redovi.append(f"  maska: {hromozom_u_tekst(maska)}")
    redovi.append(f"  P1:    {u_tekst(potomci[0])}")
    redovi.append(f"  P2:    {u_tekst(potomci[1])}")
    return "\n".join(redovi)


def vrednosti_u_tekst(hromozom):
    return " ".join(f"{g:5.1f}" for g in hromozom)


def permutacija_u_tekst(hromozom):
    return " ".join(str(g) for g in hromozom)


if __name__ == "__main__":
    r1 = hromozom_iz_teksta("11101001000")
    r2 = hromozom_iz_teksta("00001010101")
    maska = maska_jedna_tacka(len(r1), 5)
    print(ukrstanje_u_tekst("Jedna tačka prelaska, n = 5 (str. 41)", r1, r2, maska,
                            ukrstanje_maskom(r1, r2, maska), hromozom_u_tekst))
    maska = maska_dve_tacke(len(r1), 2, 5)
    print(ukrstanje_u_tekst("Dve tačke prelaska, n0 = 2 i n1 = 5 (str. 43)", r1, r2, maska,
                            ukrstanje_maskom(r1, r2, maska), hromozom_u_tekst))
    maska = hromozom_iz_teksta("10011010011")
    print(ukrstanje_u_tekst("Uniformno ukrštanje (str. 45)", r1, r2, maska,
                            ukrstanje_maskom(r1, r2, maska), hromozom_u_tekst))

    r1 = hromozom_iz_teksta("0100100110111011")
    r2 = hromozom_iz_teksta("1110010011010101")
    maska = maska_jedna_tacka(len(r1), 11)
    print(ukrstanje_u_tekst("Pregled: jedna tačka prelaska (str. 46)", r1, r2, maska,
                            ukrstanje_maskom(r1, r2, maska), hromozom_u_tekst))
    maska = maska_dve_tacke(len(r1), 5, 6)
    print(ukrstanje_u_tekst("Pregled: dve tačke prelaska (str. 46)", r1, r2, maska,
                            ukrstanje_maskom(r1, r2, maska), hromozom_u_tekst))
    maska = maska_iz_potomka(r1, hromozom_iz_teksta("0110000010010111"))
    print(ukrstanje_u_tekst("Pregled: uniformno ukrštanje (str. 46)", r1, r2, maska,
                            ukrstanje_maskom(r1, r2, maska), hromozom_u_tekst))

    r1 = hromozom_iz_teksta("168237954")
    r2 = hromozom_iz_teksta("258413796")
    maska = maska_jedna_tacka(len(r1), 5)
    print(ukrstanje_u_tekst("Permutaciono kodiranje, jedna tačka prelaska (str. 47)",
                            r1, r2, maska, ukrstanje_permutacija(r1, r2, maska),
                            permutacija_u_tekst))

    r1 = [1.2, -0.2, 9.8, 5.2, -2.5]
    r2 = [-3.6, -1.5, -0.8, 7.2, -4.9]
    maska = hromozom_iz_teksta("00111")
    print(ukrstanje_u_tekst("Kodiranje vrednostima, jedna tačka prelaska (str. 48)",
                            r1, r2, maska, ukrstanje_maskom(r1, r2, maska),
                            vrednosti_u_tekst))
