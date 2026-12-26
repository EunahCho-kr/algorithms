# 문제 풀이 시작 : 2:08pm
# 완료 : 2:32pm

import sys
from collections import deque


def sys_input() -> str:
    return sys.stdin.readline().rstrip()

def solve(n: int) -> list[int]:
    result = []
    que = deque()

    for _ in range(n):
        cmd = sys_input().split()
        op = cmd[0]

        if op == 'push':
            que.append(int(cmd[-1]))

        elif op == 'pop':
            result.append(que.popleft() if que else -1)

        elif op == 'size':
            result.append(len(que))

        elif op == 'empty':
            result.append(0 if que else 1)

        elif op == 'front':
            result.append(que[0] if que else -1)

        elif op == 'back':
            result.append(que[-1] if que else -1)

        else:
            raise ValueError() # 다른 값을 넣었을 경우 대비

    return result


def main() -> None:
    n = int(sys_input())
    answer:list[int] = solve(n)

    print(*answer, sep="\n")


if __name__ == "__main__":
    main()