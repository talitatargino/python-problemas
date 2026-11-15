t=int(input())
for _ in range(t):
    n,q=map(int,input().split())
    valores=list(map(int,input().split()))
    soma_valores=[0]*(n+1)
    for i in range(1,n+1):
        soma_valores[i]=soma_valores[i-1]+valores[i-1]
    for _ in range(q):
        l,r,k=map(int,input().split())
        soma_total=soma_valores[-1]
        soma_total-=(soma_valores[r]-soma_valores[l-1])
        soma_total+=(k*(r-l+1))
        if(soma_total%2==0):
            print('NO')
        else:
            print('YES')