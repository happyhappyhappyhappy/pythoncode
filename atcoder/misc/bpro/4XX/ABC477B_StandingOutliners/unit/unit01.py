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
    res=[]
    N,D=MI()
    A=LI()
    B=[1]*(N+1)
    B[0]=0
    for j in range(N):
        for k in range(N):
            if j!=k:
                X=abs(A[j]-A[k])
                if X < D:
                    B[j+1]=0
    xdebug(f"{B}")
    for j in range(N+1):
        if B[j]==1:
            res.extend([j])
    return res

def resolve():
    res=solver()
    lenRes=len(res)
    print(f"{lenRes}")
    if lenRes == 0:
        print()
    else :
        for x in res:
            print(x)




class TestClass(unittest.TestCase):
    def test_sample1(self):
        input = """3 3
1 5 7"""
        expected = """1
1"""
        self.judge(input, expected)

    def test_sample2(self):
        input = """3 2
1 1 1"""
        expected = """0"""
        self.judge(input, expected)

    def test_sample3(self):
        input = """8 3
4 77 20 26 9 26 22 40"""
        expected = """4
1 2 5 8"""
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
