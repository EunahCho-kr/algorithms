# 1463 1로 만들기

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(x: int) -> int:
    d = [0] * (x + 1)
    for i in range(2, x + 1):
        d[i] = d[i - 1] + 1
        if i % 3 == 0:
            d[i] = min(d[i], d[i // 3] + 1)
        if i % 2 == 0:
            d[i] = min(d[i], d[i // 2] + 1)
    return d[x]


def main() -> None:
    x = int(sys_input())

    answer: int = solve(x)
    print(answer)


if __name__ == "__main__":
    main()