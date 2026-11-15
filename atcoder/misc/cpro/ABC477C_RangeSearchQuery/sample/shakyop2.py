Q=int(input())
S=input()
T=input()
t=len(T)
s=len(S)
A=[0]*s
for j in range(s-t+1):
    X=S[j:j+t]
    print(f"{X} == {T}?")
    if X == T:
        A[j]=1
print(f"A={A}")
acc=[0]*(s+1)
for j in range(s):
    acc[j+1]=acc[j]+A[j]
print(f"acc={acc}")

for _ in range(Q):
    L,R=map(int,input().split())
    if R-L+1 < t:
        print("長さが足りないのでno")
    elif acc[R-t+1]-acc[L-1]>0:
        print("Yes")
        