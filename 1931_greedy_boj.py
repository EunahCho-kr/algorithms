# 1931번 회의실배정

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(meetings: list[tuple[int, int]]) -> int:
    meetings.sort(key = lambda x: x[1])

    cnt = 1
    prev_e = meetings[0][1]
    for s, e in meetings[1:]:
        if s >= prev_e:
            cnt += 1
            prev_e = e

    return cnt


def main() -> None:
    n = int(sys_input())
    meetings = [tuple(map(int, sys_input().split())) for _ in range(n)]
    # meetings = [(s, e) for s, e in (map(int, sys_input().split()) for _ in range(n))]
    # 이렇게 변수 받으면 경고 없앨 수 있음

    answer: int = solve(meetings)
    print(answer)


if __name__ == "__main__":
    main()