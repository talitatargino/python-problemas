n,k,q = map(int,input().split())
temp=[0]*200000
for _ in range(n):
    l, r= map(int, input().split())
    for i in range(l, r+1):
        temp[i]+=1
for _ in range(q):
    a, b= map(int, input().split())
    admissivel=0
    for i in range(a,b+1):
        if temp[i]>=k:
            admissivel+=1
    print(admissivel)