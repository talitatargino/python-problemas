n,k,q = map(int,input().split())
temp=[0]*(200000+2)
for _ in range(n):
    l, r= map(int, input().split())
    temp[l]+=1
    temp[r+1]-=1
ponteiro=0
for i in range(200000+2):
    ponteiro+=temp[i]
    temp[i]=ponteiro
    if temp[i]>=k:
        temp[i]=1
    else:
        temp[i]=0

soma_prefixos=[0]*(2000000+2)
for i in range(1, 200000+1):
    soma_prefixos[i]+=soma_prefixos[i-1]+temp[i]
for _ in range(q):
    a, b= map(int, input().split())
    admissivel=0
    print(soma_prefixos[b]-soma_prefixos[a-1])