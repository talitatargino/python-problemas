n=int(input())
p=int(input())
k=int(input())
criancas=[]
for i in range(1,n+1):
    if i!=p:
        criancas.append(i)
cont=0
num=0
while True:
    for elementos in criancas:
        cont+=1
        num=elementos
    if cont==k:
        print(num)