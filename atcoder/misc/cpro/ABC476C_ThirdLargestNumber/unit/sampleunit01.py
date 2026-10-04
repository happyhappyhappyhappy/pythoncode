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
    N=II()
    A=LI()
    S=A[:3]
    S.sort(reverse=True)
    res.extend([S[2]])
    for k in range(3,N):
        S.extend([A[k]])
        S.sort(reverse=True)
        xdebug(f"Before {S}")
        S.pop()
        xdebug(f"After {S}")
        res.extend([S[2]])
    return res

def resolve():
    res=solver()
    for r in res:
        print(r)


class TestClass(unittest.TestCase):
    def test_sample1(self):
        input = """5
1 2 1 2 3"""
        expected = """1
1
2"""
        self.judge(input, expected)

    def test_sample2(self):
        input = """10
1 1 1 3 2 5 4 3 6 5"""
        expected = """1
1
1
2
3
3
4
5"""
        self.judge(input, expected)

    def test_sample3(self):
        input = """10
11 9 1 3 17 19 10 19 17 3"""
        expected = """1
3
9
11
11
17
17
17"""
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
