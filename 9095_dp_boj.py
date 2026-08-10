# 9095 1, 2, 3 더하기

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int) -> int:
    d = [0] * (n + 1)
    d[1] = 1
    d[2] = 2
    d[3] = 4

    for i in range(4, n + 1):
        d[i] = d[i - 1] + d[i - 2] + d[i - 3]

    return d[n]


def main() -> None:
    t = int(sys_input())
    answer = []
    for _ in range(t):
        n = int(sys_input())
        answer.append(solve(n))

    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()