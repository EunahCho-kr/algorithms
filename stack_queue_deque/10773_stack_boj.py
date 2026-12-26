import sys


def sys_input():
    return sys.stdin.readline().rstrip()


def solve(k: int) -> list[int]:

    stack = []
    for _ in range(k):
        op = int(sys_input())
        if op:
            stack.append(op)
        else:
            stack.pop()

    return stack


def main() -> None:
    k = int(sys_input())
    answer: list[int] = solve(k)
    print(sum(answer))


if __name__ == "__main__":
    main()