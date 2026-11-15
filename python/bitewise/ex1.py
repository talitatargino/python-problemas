
def encontra_exclusivo(lista):
    exclusivo = 0
    for elemento in lista:
        exclusivo^= elemento
    return exclusivo
def main():
    x = list(map(int, input().split()))
    print(encontra_exclusivo(x))
main()    