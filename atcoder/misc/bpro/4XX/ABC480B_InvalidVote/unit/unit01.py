import os
import sys
import pprint as pp
import unittest

from io import StringIO

# ライブラリのインポート
# import heapq,copy

# from collections import deque
# pypy3用
# import pypyjit
# 再帰制御解放
# pypyjit.set_param('max_unroll_recursion=-1')
# sys.setrecursionlimit(10**6)
from logging import DEBUG, StreamHandler, getLogger

# 入力のマクロ
def II(): return int(sys.stdin.readline())
def SI(): return input().rstrip()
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
    S=[]
    T=[]
    res=[0]*N
    for _ in range(N):
        X=input()
        S.extend([X])
    for _ in range(M):
        X=input()
        T.extend([X])
    for j in range(M):
        Touhyou=T[j]
        if Touhyou in S:
            X=S.index(Touhyou)
            res[X]+=1
        else:
            Same=[]
            for k in range(N):
                Kouho=S[k]
                if len(Touhyou)==len(Kouho):
                    Y=zip(Touhyou,Kouho)
                    cnt=0
                    for s,t in Y:
                        if s!=t:
                            cnt+=1
                    if cnt==1:
                        Same.extend([k])
            if len(Same)==1:
                res[Same[0]]+=1
    return res

def resolve():
    res=solver()
    for r in res:
        print(r)



class TestClass(unittest.TestCase):
    def test_sample1(self):
        input = """5 8
takahashi
aoki
sato
kato
kano
aoki
takanashi
sano
atcoder
chokudai
kato
aoki
yato"""
        expected = """1
2
0
1
0"""
        self.judge(input, expected)

    def test_sample2(self):
        input = """2 5
a
b
a
b
c
a
aa"""
        expected = """2
1"""
        self.judge(input, expected)

    def judge(self, input, expected):
        stdout, stdin = sys.stdout, sys.stdin
        sys.stdout, sys.stdin = StringIO(), StringIO(input)
        resolve()
        sys.stdout.seek(0)
        actual = sys.stdout.read()[:-1]
        sys.stdout, sys.stdin = stdout, stdin
        self.assertEqual(expected, actual)

if __name__ == "__main__":
    if "ATCODER" in os.environ:
        resolve()
    else:
        unittest.main(verbosity=2)
