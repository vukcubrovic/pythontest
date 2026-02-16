def suma_parnih(niz):
    suma = 0
    for broj in niz:
        if broj % 2 == 0:
            suma += broj
    return suma
niz1=[2, 4, 6, 10]
print(suma_parnih(niz1))