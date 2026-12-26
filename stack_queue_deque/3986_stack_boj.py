# 1:00 ~ 1:15
import sys


def sys_input():
    return sys.stdin.readline().rstrip()


def solve(seq: str) -> int:

    stack = []
    for letter in seq:
        if (not stack) or (stack[-1] != letter):
            stack.append(letter)
        elif stack[-1] == letter:
            stack.pop()

    return 0 if stack else 1



def main() -> None:
    t = int(sys_input())
    count = 0
    for i in range(t):
        seq = sys_input()
        count += solve(seq)

    print(count)


if __name__ == "__main__":
    main()