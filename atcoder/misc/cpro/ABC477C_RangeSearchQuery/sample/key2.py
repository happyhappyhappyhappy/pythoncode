Q = int(input())
S = input()
T = input()
m = len(T)
n = len(S)

A = [0] * n
for i in range(n - m + 1):
    if S[i:i+m] == T:
        print(f"Sの{i}文字目から始まる長さ {m}の部分文字列が{T}に等しい")
        A[i] = 1
acc = [0] * (n + 1)
for k in range(n):
    acc[k+1] = acc[k] + A[k]
print(f"acc={acc}")
for _ in range(Q):
    L, R = map(int, input().split())
    Racc=acc[R-m+1]
    Lacc=acc[L-1]
    X=Racc-Lacc
    print(f"({L},{R}),acc[{R-m+1}]({acc[R-m+1]})-acc[{L-1}]({acc[L-1]})={X}")
    if R - L + 1 < m:
        print("No")
    elif acc[R-m+1] - acc[L-1] > 0:
        print("Yes")
    else:
        print("No")
