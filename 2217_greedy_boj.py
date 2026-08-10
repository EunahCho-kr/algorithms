# 로프

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, ropes: list[int]) -> int:
    ropes.sort()

    max_w = 0
    for i in range(n):
        max_w = max(max_w, ropes[i] * (n - i))

    return max_w

"""
가독성 좋은 버전
for i in range(1, n + 1):
    max_weight = max(max_weight, ropes[n - i] * i)

i = "사용하는 로프 개수"
ropes[n - i] = "그 중 가장 약한 로프"
"""

def main() -> None:
    n = int(sys_input())
    ropes = [int(sys_input()) for _ in range(n)]

    answer: int = solve(n, ropes)
    print(answer)


if __name__ == "__main__":
    main()