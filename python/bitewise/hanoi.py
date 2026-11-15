
def hanoi(n, inicio, fim, auxiliar):
    if n==1:
        print(inicio, fim)
    else:
        hanoi(n-1, inicio, auxiliar, fim)
        print(inicio, fim)
        hanoi(n-2, auxiliar, inicio,fim)
n= int(input())
print(2**n-1)
hanoi(n,1,3,2)        