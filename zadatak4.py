def najmanji_clan(niz):
    min = niz[0]
    for broj in niz:
        if broj < min:
            min = broj
    return min
print(najmanji_clan([2,5,7,6,-4]))
def najmanji_clan2(niz):
    min = niz[0]
    for i in range(len(niz)):
        if niz[i] < min:
            min = niz[i]
    return min
print(najmanji_clan2([2,5,7,6,-4]))