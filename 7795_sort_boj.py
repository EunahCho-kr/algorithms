# 7795 먹을 것인가 먹힐 것인가
# 투포인터

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(m: int, a: list[int], b: list[int]) -> int:
    a.sort()
    b.sort()
    b_i = cnt = 0

    for num_a in a: # 여기 주목!
        while b_i < m and num_a > b[b_i]:
            b_i += 1
        cnt += b_i
    return cnt


def main() -> None:
    t = int(sys_input())
    answer = []
    for _ in range(t):
        _, m = map(int, sys_input().split())
        a = list(map(int, sys_input().split()))
        b = list(map(int, sys_input().split()))
        answer.append(solve(m, a, b))

    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()