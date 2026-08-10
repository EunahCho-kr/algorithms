"""
9663. N-Queen
 N × N 체스판에 퀸 N개를 서로 공격하지 못하는 위치에 놓는 경우의 수를 구하는 문제입니다.
 퀸은 체스판 위에서 상하좌우와 대각선으로 공격할 수 있는 기물이고 (행의 끝까지)
 N = 4일 때를 예로 들면 슬라이드 상의 저 2가지 배치가 가능한 배치(상하대각선 다 하나씩만 있음)다.
 오른쪽의 배치는 빨간색으로 칠한 퀸 2개가 서로를 대각선으로 공격할 수 있는 위치에 있기 때문에 불가능한 배치입니다.
 문제의 N 제한이 14 이하로 굉장히 작기 때문에 이 문제는 백트래킹으로 해결할 수 있습니다.

ㅅㅑ갈... 한 열에 하나씩 있음
"""


import sys
from collections import deque


def sys_input() -> None:
    return sys.stdin.readline().rstrip()


def solve(n: int) -> int:
    is_used_col = [False] * n
    is_used_diag1 = [False] * (2 * n - 1)
    is_used_diag2 = [False] * (2 * n - 1)

    def backtrack(row_idx: int) -> int:
        if row_idx == n:
            return 1

        cnt = 0
        for col_idx in range(n):
            diag1 = row_idx + col_idx
            diag2 = row_idx - col_idx + (n-1)
            if is_used_col[col_idx] or is_used_diag1[diag1] or is_used_diag2[diag2]:
                continue
            is_used_col[col_idx] = True
            is_used_diag1[diag1] = True
            is_used_diag2[diag2] = True
            cnt += backtrack(row_idx + 1)
            is_used_col[col_idx] = False
            is_used_diag1[diag1] = False
            is_used_diag2[diag2] = False
        return cnt

    return backtrack(0)


def main() -> None:
    n = int(sys_input())

    answer: int = solve(n)
    print(answer)


if __name__ == "__main__":
    main()