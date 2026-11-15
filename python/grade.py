def olha_vizinhos(valores, i, j):
    conta = 0
    if i>0 and valores[i-1][j]=='#':
        conta+=1
    if i>0 and j>0 and valores[i-1][j-1]=="#":
        conta+=1
    if i>0 and j< len(valores[0])-1 and valores[i-1][j+1]=='#':
        conta+=1
    if i<len(valores)-1 and valores[i+1][j]=='#': 
        conta+=1
    if i<len(valores)-1 and j<len(valores[0])-1 and valores[i+1][j+1]=="#":
        conta+=1
    if i<len(valores)-1 and j>0 and valores[i+1][j-1]=="#":
            conta+=1
    if j<len(valores[0])-1 and valores[i][j+1]=="#":
         conta+=1
    if j>0 and valores[i][j-1]=="#":
         conta+=1
    return conta
h,w= map(int, input().split())
valores= []
for i in range(h):
    valores.append(input())

for i in range (h):
    saida =""
    for j in range(w):
        if(valores[i][j]=="#"):
            saida+="#"
        else:
         saida+=str(olha_vizinhos(valores, i,j))
    print(saida)
