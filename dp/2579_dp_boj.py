# 계단 오르기

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()

""" dp_2차원
def solve(n: int, stairs: list[int]) -> int:
    dp = [[0] * 2 for _ in range(n + 1)]
    dp[1][0] = dp[1][1] = stairs[1]
    dp[2][0] = stairs[2]
    dp[2][1] = stairs[1] + stairs[2]

    for i in range(3, n + 1):
        dp[i][0] = max(dp[i - 2][0] + stairs[i], dp[i - 2][1] + stairs[i])
        dp[i][1] = dp[i - 1][0] + stairs[i]

    return max(dp[n][0], dp[n][1])
"""

# dp_1차원
def solve(n: int, stairs: list[int]) -> int:
    dp = [0] * (n + 1)
    dp[1] = stairs[1]
    dp[2] = stairs[1] + stairs[2]
    for i in range(3, n + 1):
        dp[i] = max(dp[i-2], dp[i-3] + stairs[i-1]) + stairs[i]
    return dp[n]


def main() -> None:
    n = int(sys_input())
    stairs = [0]
    for _ in range(n):
        stairs.append(int(sys_input()))

    answer: int = solve(n, stairs)
    print(answer)


if __name__ == "__main__":
    main()