def najveci_clan(niz):
    max = niz[0]
    for broj in niz:
        if broj > max:
            max = broj
    return max
print(najveci_clan([2,5,7,6,4]))
print("Zdravo svete")