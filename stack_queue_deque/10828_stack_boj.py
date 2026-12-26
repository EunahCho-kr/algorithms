"""
내 풀이, 답은 맞았으나
    값을 받는 방식 (op로 문자열을 따로 받음. 조건 걸때 ==로 바로 처리 가능)
    예외처리 대신 if문 사용하는 방법
은 정식 풀이 참고하기 (가장 아래)
"""
import sys


def sys_input():
    return sys.stdin.readline().rstrip()


def solve(n: int) -> list[str]:

    stack = []
    result = []
    for _ in range(n):
        cmd = list(sys_input().split())

        if 'push' in cmd:
            stack.append(int(cmd[-1]))

        elif 'pop' in cmd:
            try:
                result.append(stack.pop())
            except IndexError:
                result.append(-1)

        elif 'size' in cmd:
            result.append(len(stack))

        elif 'empty' in cmd:
            if stack:
                result.append(0)
            else:
                result.append(1)

        else:
            try:
                result.append(stack[-1])
            except IndexError:
                result.append(-1)

    return result


def main() -> None:
    n = int(sys_input())
    answer: list[str] = solve(n)
    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()



"""
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int) -> list[int | str]:
    output = []
    stack = []

    for _ in range(n):
        cmd = sys_input().split()
        op = cmd[0]

        if op == "push":
            stack.append(cmd[1])

        elif op == "pop":
            output.append(stack.pop() if stack else -1)

        elif op == "size":
            output.append(len(stack))

        elif op == "empty":
            output.append(0 if stack else 1)

        elif op == "top":
            output.append(stack[-1] if stack else -1)

        else:
            raise ValueError()

    return output


def main() -> None:
    n = int(sys_input())

    answer: list[int | str] = solve(n)
    print(*answer, sep='\n')


if __name__ == "__main__":
    main()
"""

