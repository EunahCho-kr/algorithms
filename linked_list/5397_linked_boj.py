import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(txt: str) -> list[str]:
    left = []
    right = []

    for i in txt:
        if i == '<':
            if left:
                right.append(left.pop())
        elif i == '>':
            if right:
                left.append(right.pop())
        elif i == '-':
            if left:
                left.pop()
        else:
            left.append(i)

    pw_list = left + list(reversed(right))
    return pw_list


def main() -> None:
    n = int(sys_input())
    for i in range(n):
        txt = sys_input()
        pw_list: list[str] = solve(txt)
        print(*pw_list, sep='')

if __name__ == "__main__":
    main()