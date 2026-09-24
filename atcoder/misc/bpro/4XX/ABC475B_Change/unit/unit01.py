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
    res=[0]*3
    _=II()
    A=LI()
    for v in A:
        paper=(v // 1000)+1
        xdebug(f"{v}円の物を買うのに必要な千円札は{paper}枚です")
        change=paper*1000-v
        xdebug(f"おつりは{change}円です")
        hundredYen=change//100
        tenYen=(change-hundredYen*100)//10
        oneYen=change-hundredYen*100-tenYen*10
        res[0]+=oneYen
        res[1]+=tenYen
        res[2]+=hundredYen
    return res

def resolve():
    res=solver()
    print(*res)



class TestClass(unittest.TestCase):
    def test_sample1(self):
        input = """3
1296 110 1"""
        expected = """13 18 24"""
        self.judge(input, expected)

    def test_sample2(self):
        input = """12
3141 592 65358 9 79 323 84 6264 3 38327 950 28"""
        expected = """52 59 82"""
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
