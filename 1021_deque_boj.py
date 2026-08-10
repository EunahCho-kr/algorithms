# 3:30pm ~ 4:50pm

import sys
from collections import deque

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, m: int, coord: list[int]) -> int:

    rotate = 0
    d_que = deque(range(1, n+1))

    for i in range(m):
        while True:
            if coord[i] == d_que[0]:
                d_que.popleft()
                break

            if d_que.index(coord[i]) <= len(d_que)//2:
                d_que.rotate(-1)
            else:
                d_que.rotate(1)
            rotate += 1

    return rotate


def main() -> None:
    n, m = map(int, sys_input().split())
    coord = list(map(int, sys_input().split()))
    answer: int = solve(n, m, coord)

    print(answer)


if __name__ == "__main__":
    main()