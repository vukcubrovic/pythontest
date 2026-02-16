def suma_parnih(niz):
    suma = 0
    for broj in niz:
        if broj % 2 == 0:
            suma += broj
    return suma