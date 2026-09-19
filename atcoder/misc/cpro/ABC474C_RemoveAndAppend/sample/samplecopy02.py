N,Q=map(int,input().split())
P=list(map(int,input().split()))
a=[]
for _ in range(Q):
    v=int(input())
    a.extend([v])
used=set()
ans=[]
for k in range(Q-1,-1,-1):
    A=a[k]
    if A not in used:
        ans.append(A)
    used.add(A)
print(used)
for j in range(N-1,-1,-1):
    if P[j] not in used:
        ans.extend([P[j]])
print(ans)
ans.reverse()
print(*ans)
