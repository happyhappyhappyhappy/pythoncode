N,Q=map(int,input().split())
P=list(map(int,input().split()))
a=[]
for i in range(Q):
  a.append(int(input()))
used=set()
ans=[]
for k in range(Q-1,-1,-1):
  A=a[k]
  if not A in used:
    ans.append(A)
  used.add(A)
for i in range(N-1,-1,-1):
  if not P[i] in used:
    ans.append(P[i])
ans.reverse()
print(*ans)