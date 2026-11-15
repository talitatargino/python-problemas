n,m = map(int, input().split())
valores= list(map(int, input().split()))
prefix_sum_indo = [0]*n
prefix_sum_voltando =[0]*n
for i in range(1, n):
    if valores[i]<valores[i-1]:
        prefix_sum_indo[i]= prefix_sum_indo[i-1]+(valores[i-1]-valores[i])
    else:
        prefix_sum_indo[i]=prefix_sum_indo[i-1]
for i in range(n-2,-1,-1):
    if valores[i+1] > valores[i]:
        dano=valores[i+1] - valores[i]
    else:
        dano=0
    prefix_sum_voltando[i] = prefix_sum_voltando[i+1] + dano
for _ in range(m):
    a ,b = map(int,input().split())
    if a<=b:
        print(prefix_sum_indo[b-1]-prefix_sum_indo[a-1])
    else:
        print(prefix_sum_voltando[b-1]-prefix_sum_voltando[a-1])
