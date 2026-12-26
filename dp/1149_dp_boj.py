# RGB거리
# 0-based (맨 아래 답지 풀이는 1-based)
import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(rgb:list[int], n: int) -> int:
    dp = [[0] * 3 for _ in range(n)]
    dp[0][0], dp[0][1], dp[0][2] = rgb[0][0], rgb[0][1], rgb[0][2]
    """
    for color in range(3):
        dp[0][color] = rgb[0][color]
    """
    for i in range(1, n):
        dp[i][0] = min(dp[i - 1][1], dp[i - 1][2]) + rgb[i][0]
        dp[i][1] = min(dp[i - 1][0], dp[i - 1][2]) + rgb[i][1]
        dp[i][2] = min(dp[i - 1][0], dp[i - 1][1]) + rgb[i][2]
    """
    for i in range(1, n):
        for color in range(3):
            dp[i][color] = min(dp[i - 1][j] for j in range(3) if j != color)) + rgb[i][color] 
    """
    return min(dp[-1])


def main() -> None:
    n = int(sys_input())
    rgb = []
    for _ in range(n):
        rgb.append(list(map(int, sys_input().split())))

    answer: int = solve(rgb, n)
    print(answer)


if __name__ == "__main__":
    main()

"""
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, cost: list[list[int]]) -> int:
    cost = [[0, 0, 0]] + cost
    if n == 1:
        return min(cost[1])

    dp = [[0, 0, 0] for _ in range(n + 1)]
    for color in range(3):
        dp[1][color] = cost[1][color]

    for i in range(2, n + 1):
        for color in range(3):
            dp[i][color] = min(dp[i - 1][j] + cost[i][color] for j in range(3) if color != j)

    return min(dp[n][j] for j in range(3))


def main() -> None:
    n = int(sys_input())
    cost = [list(map(int, sys_input().split())) for _ in range(n)]

    answer: int = solve(n, cost)
    print(answer)


if __name__ == "__main__":
    main()
"""