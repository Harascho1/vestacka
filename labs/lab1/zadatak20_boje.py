"""Lab vežba 1 – Zadatak 20: boje

RGB heksadekadni zapis boje deli po kanalima i vraća rečnik sa dekadnim
vrednostima. int("broj", 16) prevodi iz baze 16 u bazu 10.
"""


def boje(hex_boja):
    h = hex_boja.lstrip("#")
    return {
        "Red": int(h[0:2], 16),
        "Green": int(h[2:4], 16),
        "Blue": int(h[4:6], 16),
    }


if __name__ == "__main__":
    print(boje("#FA1AA0"))
    # očekivano: {'Red': 250, 'Green': 26, 'Blue': 160}
