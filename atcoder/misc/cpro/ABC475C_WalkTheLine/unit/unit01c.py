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
    res=1
    N,S,L=MI()
    S=S-1
    A=LI()
    P=[0]*N
    for j in range(N-1):
        P[j+1]=P[j]+A[j]
    for l in range(S+1):
        for r in range(S,N):
            X=P[S]-P[l]
            Y=P[r]-P[S]
            leftSide=2*X+Y
            rightSide=2*Y+X
            minSide=min(leftSide,rightSide)
            if minSide <= L :
                res=max(res,r-l+1)
                # if res == (r-l+1):
                #     xdebug(f"r={r},S={S},l={l}の時値を変えました")
    return res

def resolve():
    res=solver()
    print(res)



class TestClass(unittest.TestCase):
    def test_sample1(self):
        input = """6 3 10
5 2 4 1 6"""
        expected = """4"""
        self.judge(input, expected)

    def test_sample2(self):
        input = """8 8 17
2 3 4 4 3 5 1"""
        expected = """6"""
        self.judge(input, expected)

    def test_sample3(self):
        input = """2 1 1000000000000000000
10000"""
        expected = """2"""
        self.judge(input, expected)

    def test_sample4(self):
        input = """9 6 28
5 4 9 2 3 6 1 4"""
        expected = """6"""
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
