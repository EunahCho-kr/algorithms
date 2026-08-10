# 아래쪽 코드 보기 (효율적으로 짜는법~)

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, r: int, c: int) -> int:
    if n == 1:
        if (r, c) == (0, 0):
            return 0
        elif (r, c) == (0, 1):
            return 1
        elif (r, c) == (1, 0):
            return 2
        elif (r, c) == (1, 1):
            return 3
# return 2*r+c 로 단축할 수 있음

    half = 2**(n-1)
    if half <= r and half <= c:
        return solve(n-1, r-half, c-half) + 3*half*half
    elif half <= r:
        return solve(n-1, r-half, c) + 2*half*half
    elif half <= c:
        return solve(n-1, r, c-half) + half*half
    else:
        return solve(n-1, r, c)


def main() -> None:
    n, r, c = map(int, sys_input().split())
    answer:int = solve(n, r, c)
    print(answer)


if __name__ == "__main__":
    main()


"""
정답코드

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, r: int, c: int) -> int:
    if n == 1:
        return 2 * r + c
    half = 1 << (n-1)
    val = solve(n-1, r % half, c % half)

    offset = (2 * (r // half) + (c // half))
    return offset * half * half  + val


def main() -> None:
    n, r, c = map(int, sys_input().split())

    answer: int = solve(n, r, c)
    print(answer)


if __name__ == "__main__":
    main()
"""