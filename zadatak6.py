def faktorijel(n):
    proizvod = 1
    for i in range(1,n+1):
        proizvod = proizvod*i
    return proizvod
print("Unesi n:")
n = int(input())
print('f"Proizvod prvih {} brojeva je {}'.format(n,faktorijel(n)))