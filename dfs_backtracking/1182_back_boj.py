"""
1182 : 부분 수열의 합
수열이 주어졌을때 부분 집합의 합이 주어진 S와 일치하는 개수 세기
2^n-1개의 모든 부분수열에 대해 합이 S와 일치하는지를 확인
"""

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n:int, s: int, n_list:list[int]) -> int:
    cnt = 0
    def backtrack(idx: int, total: int) -> None:
        nonlocal cnt # 중첩된 enclosing함수의 변수 값을 변경(cnt += 1)하고 싶으면 nonlocal필요
        if idx == n: # 중첩된 enclosing함수의 변수를 그냥 읽을 순 있음(n,s), 또한 global함수도. 하지만 아예 다른 함수 변수는 못읽음
            if total == s:
                cnt += 1
                return
            return

        backtrack(idx + 1, total) #
        backtrack(idx + 1, total + n_list[idx])

    backtrack(0, 0)
    return cnt if s != 0 else cnt - 1


def main() -> None:
    n, s = map(int, sys_input().split())
    n_list = list(map(int, sys_input().split()))

    answer: int = solve(n, s, n_list)
    print(answer)


if __name__ == "__main__":
    main()