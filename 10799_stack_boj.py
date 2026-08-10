# 1:16 ~ 2:33 : 1차 -> 정답은 맞았으나 시간이 제한이 조금 더 박했으면 탈락임

# O(N)인 풀이 ㄱ
import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(seq: str) -> int:

    open_bracket = 0
    cnt = 0
    for i in seq:
        if i == "(":
            open_bracket += 1
        else:
            open_bracket -= 1
            if prev_i == "(":
                cnt += open_bracket
            else:
                cnt += 1
        prev_i = i

    return cnt

def main() -> None:
    seq = sys_input()
    print(solve(seq))


if __name__ == "__main__":
    main()

"""
정답이긴 한데 O(N^2)

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(seq: int) -> int:
    pipe = []
    prev_i = ''
    count = 0
    for i in seq:
        if i == '(':
            pipe.append(0)
        elif i == ')':
            if prev_i == '(':
                pipe.pop()
                pipe = [i+1 for i in pipe]
            else:
                count += pipe.pop() + 1
        prev_i = i

    return count


def main() -> None:
    seq = sys_input()
    answer:int = solve(seq)

    print(answer)


if __name__ == "__main__":
    main()
"""