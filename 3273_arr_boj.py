# 3273 두수의 합
# 시간초과로 답지 참고해서 다시 풀음

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(num_list: list[int], x: int) -> int:
    count = 0
    candidate = set()

    for i in num_list:
        if i in candidate:
            count += 1
            candidate.remove(i)
        else:
            candidate.add(x - i)

    return count


def main() -> None:
    _ = int(sys_input())
    num_list = list(map(int, sys_input().split()))
    x = int(sys_input())

    answer:int = solve(num_list, x)

    print(answer)

if __name__ == "__main__":
    main()


"""
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(a: list[int], x: int) -> int:
    candidate = set()
    count = 0

    for a_i in a:
        if a_i in candidate:
            count += 1
            candidate.remove(a_i)
        else:
            candidate.add(x - a_i)
    return count


def main() -> None:
    _ = sys_input()
    a = list(map(int, sys_input().split()))
    x = int(sys_input())

    answer: int = solve(a, x)
    print(answer)


if __name__ == "__main__":
    main()
"""



