# 구간 합 구하기 4
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def cusum(n: int, nums: list[int]) -> list[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i-1] + nums[i - 1]
    return dp


def solve(dp: list[int], i: int, j: int) -> int:
    return dp[j] - dp[i - 1]


def main() -> None:
    n, m = map(int, sys_input().split())
    nums = list(map(int, sys_input().split()))

    dp = cusum(n, nums)
    answer = []
    for _ in range(m):
        i, j = map(int, sys_input().split())
        answer.append(solve(dp, i, j))

    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()
