def parne_vrednosti(niz):
    rezultat = []
    for broj in niz:
        if broj % 2 == 0:
            rezultat.append(broj)
    return rezultat


print(parne_vrednosti([2, 5, 7, 6, 4]))
print("Zdravo svete")