# 3:03pm ~ 3:22pm

import sys
from collections import deque


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int) -> list[int]:
    result = []
    d_que = deque()

    for _ in range(n):
        cmd = sys_input().split()
        op = cmd[0]

        if op == 'push_front':
            d_que.appendleft(int(cmd[-1]))
        elif op == 'push_back':
            d_que.append(int(cmd[-1]))
        elif op == 'pop_front':
            result.append(d_que.popleft() if d_que else -1)
        elif op == 'pop_back':
            result.append(d_que.pop() if d_que else -1)
        elif op == 'size':
            result.append(len(d_que))
        elif op == 'empty':
            result.append(0 if d_que else 1)
        elif op == 'front':
            result.append(d_que[0] if d_que else -1)
        elif op == 'back':
            result.append(d_que[-1] if d_que else -1)

    return result


def main() -> None:
    n = int(sys_input())
    answer: list[int] = solve(n)

    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()