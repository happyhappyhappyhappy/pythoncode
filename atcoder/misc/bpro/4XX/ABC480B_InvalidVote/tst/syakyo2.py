N,M=map(int,input().split())
S=[input() for _ in range(N)]
T=[input() for _ in range(M)]
ans_lst=[0]*N
print(S)
print(T)
for j in range(M):
    if T[j] in S:
        X=S.index(T[j])
        ans_lst[X]+=1
        print(f"同一 ans_lst[{X}]に1追加します")
    else:
        I=[]
        for i in range(N):
            if len(S[i]) == len(T[j]):
                X=zip(S[i],T[j])
                if sum(s!=t for s,t in X)==1:
                    I.append(i)
        print(f"Case={T[j]}->I={I}")
        if len(I)==1:
            print(f"I={I},I[0]={I[0]}")
            print(f"1文字異なり:ans_lst[{I[0]}]に1追加します")
            ans_lst[I[0]]+=1
        else:
            print(f"else(対象が {I}だけいる) どちらにも追加しない")

print(*ans_lst,sep="\n")
