def provera_deljivosti(k,n):
    rezultat = True
    for i in range(1,n+1):
        if k%i!=0:
            rezultat = False
            break
    return rezultat
print("Unesi broj k:")
k = int(input())
print("Unesi broj n:")
n = int(input())
if (provera_deljivosti(k,n)):
    print("Broj {} je deljiv sa svim brojevima od 1 do {}".format(k,n))
else:
    print("Broj {} nije deljiv sa svim brojevima od 1 do {}".format(k,n))