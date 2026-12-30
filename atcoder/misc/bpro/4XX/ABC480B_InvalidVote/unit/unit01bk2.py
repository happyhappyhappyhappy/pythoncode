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
        xdebug(f"LOG1:投票{Touhyou}を検索")
        if Touhyou in S:
            X=S.index(Touhyou)
            xdebug(" LOG2:同一の物が存在したので追加")
            res[X]+=1
            same_cnt=0
        else:
            for k in range(N):
                Kouho=S[k]
                xdebug(f" LOG3:投票{Touhyou}と候補{Kouho}同一の物で確認")
                if len(Touhyou)==len(Kouho):
                    cnt=0
                    for n in range(len(Touhyou)):
                        if Touhyou[n]!=Kouho[n]:
                            cnt+=1
                    xdebug(f"  LOG3.1投票用紙 {Touhyou} と 立候補{Kouho}の異なりは{cnt}")
                    if cnt==1:
                        same_cnt+=1
                if same_cnt==1:
                    xdebug("  LOG4:この時は1つ違いが1つだけあるのでこれを利用")
                    res[k]+=1
                else:
                    xdebug(f"  LOG5:この時は一文字違いが{same_cnt}個なので終わり")
    return res

def resolve():
    res=solver()
    for x in res:
        print(x)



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
