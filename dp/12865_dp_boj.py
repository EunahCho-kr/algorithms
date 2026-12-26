# 평범한 배낭
"""
처음 접근법
dp[i] = 1 ~ i번째 물품 중, k무게 내에서 최대 가치
-> k무게에 맞는 범위 내에서 가장 큰 가치를 갖는 물품을 탐색해야함
-> dp[i]는 최대가치를 나타내는데, dp[i+1]에서 bag[i]값만 쓰고 싶으면 쓸 방법이 없음

옳은 접근법
dp[i][j] = 1 ~ i번째 물품 중, j무게 내에서 최대 가치
    -> dp[n][k] 출력
-> k무게에서 최대 가치를 탐색하고 싶다면,
(k 무게 - i번째 물품 무게)까지 최대 가치 + i번째 물품 최대 가치 VS i-1번째 물품까지, k무게 이내 최대 가치
"""
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, k: int, bag: list[tuple[int, int]]) -> int:
    bag = [(0,0)] + bag
    bag.sort()

    dp = [[0] * (k + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        obj_w, obj_v = bag[i]
        for j in range(1, k + 1):
            if obj_w <= j:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - obj_w] + obj_v)
            else:
                dp[i][j] = dp[i - 1][j]

    return dp[n][k]


def main() -> None:
    n, k = map(int, sys_input().split())
    bag = [(w, v) for w, v in (map(int, sys_input().split()) for _ in range(n))]
    answer: int = solve(n, k, bag)
    print(answer)


if __name__ == "__main__":
    main()