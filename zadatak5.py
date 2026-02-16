def zbir_prirodnih_brojeva(n):
    zbir = 0
    for i in range(n+1):
        zbir += i
    return zbir
print("Unesi prirodan broj n:")
n = int(input())
print('f" Zbir prvih {} brojeva je {}' .format(n,zbir_prirodnih_brojeva(n)))