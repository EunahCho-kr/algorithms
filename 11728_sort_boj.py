# 배열 합치기

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(a: list[int]) -> list[int]:
    return sorted(a)


def main() -> None:
    _ = sys_input()
    a = list(map(int, sys_input().split()))
    a.extend(list(map(int, sys_input().split())))

    answer: list[int] = solve(a)
    print(*answer)

if __name__ == "__main__":
    main()