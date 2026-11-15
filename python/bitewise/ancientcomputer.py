def converte(x, y):
    if x == y:
        return 0

    a = max(x, y)
    b = min(x, y)

    if a % b != 0:
        return -1

    fator = a // b

    if fator & (fator - 1):
        return -1

    return conta(fator)


def conta(fator):
    if fator == 1:
        return 0
    if fator >= 8:
        return 1 + conta(fator >> 3)
    if fator >= 4:
        return 1 + conta(fator >> 2)
    return 1 + conta(fator >> 1)


n = int(input())
for _ in range(n):
    a, b = map(int, input().split())
    print(converte(a, b))