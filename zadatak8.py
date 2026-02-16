def broj_suglasnika(tekst):
    broj_suglasnika = 0
    for i in range(len(tekst)):
        ascii_value = ord(tekst[i])
        if (ascii_value >= 102 and ascii_value <= 104) or (ascii_value >= 106 and ascii_value <= 108) or (ascii_value >= 112 and ascii_value <= 116) or (ascii_value >= 120 and ascii_value <= 132):
            broj_suglasnika += 1
    return broj_suglasnika
tekst = input()
print(broj_suglasnika(tekst))