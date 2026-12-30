N,M=map(int,input().split())
S=[input() for i in range(N)]
T=[input() for j in range(M)]
ans_lst=[0]*N
for j in range(M):
    if T[j] in S:
        X=S.index(T[j])
        print(f"X={X} {S}.index({T[j]})")
        ans_lst[S.index(T[j])]+=1
    else:
        I=[]
        for i in range(N):
            X=zip(S[i],T[j])
            print(X)
            for s,t in X:
                print(f"s={s},t={t}")
            if len(S[i])==len(T[j]) and sum(s!=t for s,t in zip(S[i],T[j]))==1:
                print(f"What is {S[i]}")
                I.append(i)
        if len(I)==1:
            ans_lst[I[0]]+=1
print(*ans_lst,sep="\n")
