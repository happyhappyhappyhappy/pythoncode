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
    N,Q=MI()
    P=LI()
    a=[]
    for _ in range(Q):
        v=int(input())
        a.extend([v])
    used=set()
    res=[]
    for k in range(Q-1,-1,-1):
        A=a[k]
        if A not in used:
            res.append(A)
        used.add(A)
    xdebug(used)
    xdebug(res)
    for j in range(N-1,-1,-1):
        if P[j] not in used:
            xdebug(f"P[{j}]={P[j]}は使われていません追加します")
            res.extend([P[j]])
            xdebug(res)
    xdebug(res)
    res.reverse()
    return res

def resolve():
    res=solver()
    print(*res)



class TestClass(unittest.TestCase):
    def test_sample1(self):
        input = """4 2
2 4 3 1
3
2"""
        expected = """4 1 3 2"""
        self.judge(input, expected)

    def test_sample2(self):
        input = """3 3
1 2 3
1
1
1"""
        expected = """2 3 1"""
        self.judge(input, expected)

    def test_sample3(self):
        input = """2 5
2 1
1
1
2
2
1"""
        expected = """2 1"""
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
