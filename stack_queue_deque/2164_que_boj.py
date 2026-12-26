# 문제 풀이 시작 : 2:46pm
# 완료 : 2:59pm

from collections import deque


def solve(n: int) -> int:
    stack = deque(i for i in range(n, 0, -1))

    while len(stack) > 1:
        stack.pop()
        stack.appendleft(stack.pop())

    return stack[0]


def main() -> None:
    n = int(input())
    answer:int = solve(n)

    print(answer)


if __name__ == "__main__":
    main()