# 11656 접미사 배열

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(s: str) -> list[str]:
    s_list = []
    for i in range(len(s)):
        s_list.append(s[i:])

    s_list.sort()
    return s_list


def main() -> None:
    s = sys_input()
    answer: list[str] = solve(s)
    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()

