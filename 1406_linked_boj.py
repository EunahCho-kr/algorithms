#1406 editor
# https://github.com/hanXen/basic-algo-lecture-python/tree/main/0x04.%20linked%20list 파이썬 코드 답
# https://www.acmicpc.net/problem/1406 백준 문제
"""
import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(first: list[str], com_list: list[str]) -> list[str]:

    first.append('&')

    for i in com_list:
        if (i in ['L','B']) and (first[0] == '&'):
            continue
        elif (i == 'D') and (first[-1] == '&'):
            continue

        ind = first.index('&')
        if i == 'L':
            first[ind], first[ind - 1] = first[ind - 1], first[ind]
        elif i == 'D':
            first[ind], first[ind + 1] = first[ind + 1], first[ind]
        elif i == 'B':
            del first[ind-1]
        else:
            first.insert(ind, i[-1])

    first.remove('&')

    return first



def main() -> None:
    first = [i for i in sys_input()]
    n = int(sys_input())
    com_list = []
    for i in range(n):
        com_list.append(sys_input())

    result: list[str] = solve(first, com_list)

    print(*result, sep='')


if __name__ == "__main__":
    main()
"""
### 해당 코드는 시간초과

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()

def solve(txt: str, n: int) -> str:
    left_stack = list(txt)
    right_stack = []

    for _ in range(n):
        cmd = sys_input().split()
        op = cmd[0]

        if op == 'L':
            if left_stack:
                right_stack.append(left_stack.pop())
        elif op == 'D':
            if right_stack:
                left_stack.append(right_stack.pop())
        elif op == 'B':
            if left_stack:
                left_stack.pop()
        else:
            left_stack.append(cmd[-1])

    return left_stack + list(reversed(right_stack))


def main() -> None:
    txt = sys_input()
    n = int(sys_input())

    answer: list[str] = solve(txt, n)

    print(*answer, sep='')

if __name__ == "__main__":
    main()

"""
left = list(input().rstrip())
right = []
n = int(input())

for _ in range(n):
    cmd = input().rstrip()
    if cmd == "L":
        if left:
            right.append(left.pop())
    elif cmd == "D":
        if right:
            left.append(right.pop())
    elif cmd == "B":
        if left:
            left.pop()
    else:
        left.append(cmd[-1])

ans = left + right[::-1]
print("".join(ans))
"""
