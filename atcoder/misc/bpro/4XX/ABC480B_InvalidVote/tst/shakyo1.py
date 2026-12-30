N,M=map(int,input().split())
S=[input() for i in range(N)]
T=[input() for j in range(M)]
ans_lst=[0]*N
for j in range(M):
    if T[j] in S:
        ans_lst[S.index(T[j])]+=1
    else:
        I=[]
        for i in range(N):
            X=zip(S[i],T[j])
            print(f"候補者 {S[i]} 投票用紙 {T[j]}")
            for s,t in X:
                print(f"s={s} t={t}")
            SX=sum(s!=t for s,t in X)
            print(f"S={S[i]} T={T[j]}の場合 {SX}")
            if (len(S[i])==len(T[j])) and (sum(s!=t for s,t in X)==1):
                if (len(S[i])==len(T[j])) and (sum(s!=t for s,t in X)):
                    I.append(i)
        if len(I)==1:
            ans_lst[I[0]]+=1
print(*ans_lst,sep="\n")
