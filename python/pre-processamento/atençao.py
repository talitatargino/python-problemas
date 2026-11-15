n=int(input())
string=input()
w=[0]*(n+1)
e=[0]*(n+1)
conta_e=0
ans=n
conta_w=0
for i in range(n):
    if string[i]=='W':
        conta_w+=1
    else:
        conta_e+=1
    w[i]=conta_w
    e[i]=conta_e
for i in range(n):
    if i>0:
        antes=w[i-1]
    else:
        antes=0
    if i!=n-1:
        depois=e[n-1]-e[i]
    else:
        depois=0
    ans=min(antes+depois,ans)
print(ans)
