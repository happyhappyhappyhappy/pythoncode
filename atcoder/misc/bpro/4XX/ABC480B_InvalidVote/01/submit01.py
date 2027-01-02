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
    N,M=MI()
    res=[0]*N
    S=[]
    T=[]
    for _ in range(N):
        x = input()
        S.extend([x])
    for _ in range(M):
        x = input()
        T.extend([x])
    for touhyou in T:
        if touhyou in S:
            x=S.index(touhyou)
            res[x]+=1
        else:
            same=[]
            for rikkouho in S:
                if len(touhyou)==len(rikkouho):
                    z=zip(touhyou,rikkouho)
                    cnt=0
                    for s,t in z:
                        if s!=t:
                            cnt+=1
                    if cnt==1:
                        x=S.index(rikkouho)
                        same.extend([x])
            # xdebug(f"{touhyou}から導ける立候補者は index={same}")
            if len(same)==1:
                res[same[0]]+=1
    return res


if __name__ == "__main__":
    res=solver()
    for r in res:
        print(r)