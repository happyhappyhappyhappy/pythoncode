# ライブラリのインポート
# import heapq,copy
import pprint as pp
import sys

# from collections import deque
# pypy3用
# import pypyjit
# 再帰制御解放
# pypyjit.set_param('max_unroll_recursion=-1')
# sys.setrecursionlimit(10**6)
from logging import DEBUG, StreamHandler, getLogger

# 入力のマクロ
def II(): return int(sys.stdin.readline())
def SI(): return sys.stdin.readline().strip()
def MI(): return map(int, sys.stdin.readline().split())
def LI(): return list(map(int, sys.stdin.readline().split()))
def LLI(rows_number:int): return [LI() for _ in range(rows_number)]

# デバッグ出力の作成
logger = getLogger(__name__)
handler = StreamHandler()
handler.setLevel(DEBUG)
logger.setLevel(DEBUG)
logger.addHandler(handler)
logger.propagate = False

# クラス+メソッドを一関数
xdebug=logger.debug
ppp=pp.pprint
# Const
MAXSIZE = ( 1 << 59 ) -1
MINSIZE = -( 1 << 59) + 1


def solver():
    res = []
    Q=II()
    S=input()
    T=input()
    A=[0]*(len(S))
    for j in range(len(S)-len(T)+1):
        X=S[j:j+len(T)]
        if X == T:
            A[j]=1
    Acc=[0]*(len(S)+1)
    for j in range(len(S)):
        Acc[j+1]=Acc[j]+A[j]
    for _ in range(Q):
        L,R=MI()
        f=L-1
        t=R-len(T)+1
        if R-L+1 < len(T):
            res.extend(["No"])
        elif 0 < Acc[t]-Acc[f]:
            res.extend(["Yes"])
        else:
            res.extend(["No"])
    return res


if __name__ == "__main__":
    res=solver()
    for x in res:
        print(x)
