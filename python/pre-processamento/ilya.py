string=input()
m=int(input())
iguais=[0]*(len(string))
iguais[0]=1
for i in range(1,len(string)):
    if(string[i]==string[i-1]):
        iguais[i]=iguais[i-1]+1
    else:
        iguais[i]=iguais[i-1]
for _ in range(m):
    a,b=map(int,input().split())
    print(iguais[b-1]-iguais[a-1])
